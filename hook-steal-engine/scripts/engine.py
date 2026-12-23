"""Deterministic intake, scoring and deduplication. Editorial decisions come from the reviewer."""

import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from statistics import median

from strips import embedded_strip, instagram_url

SLOTS = re.compile(r"\[([^\[\]\n]+)\]")
KINDS = ("builder", "framework", "checklist", "teardown", "none")
METRICS = ("likes", "comments")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(value, field):
    require(isinstance(value, str) and value.strip(), f"Expected text for {field}.")
    return value.strip()


def handle(value):
    name = text(value, "author").removeprefix("@").lower()
    require(re.fullmatch(r"[a-z0-9_.]{1,30}", name), f"Invalid handle: {name}")
    return name


def strings(values, field):
    require(isinstance(values, list), f"{field} must be an array.")
    return [text(v, field) for v in values]


def export_fields(row):
    """Map supported export field names without following CDN links or guessing missing counts."""
    mapped = dict(row)
    kind = row.get("media_type", row.get("type"))
    mapped["type"] = {
        "Sidecar": "carousel",
        "CAROUSEL_ALBUM": "carousel",
        "Image": "photo",
        "IMAGE": "photo",
        "Video": "reel",
        "VIDEO": "reel",
    }.get(kind, kind)
    aliases = {
        "author": ("ownerUsername", "username"),
        "date": ("timestamp",),
        "url": ("permalink",),
        "likes": ("likesCount", "like_count"),
        "comments": ("commentsCount", "comments_count"),
    }
    for field, names in aliases.items():
        for name in names:
            if field not in mapped and name in row:
                mapped[field] = row[name] if row[name] != -1 else None
    return mapped


def normalize(raw):
    """All intake sources pass through this function before deduplication."""
    require(isinstance(raw, dict), "Expected an object for each post.")
    if raw.get("type") == "story":
        return None
    raw = export_fields(raw)
    key, url = instagram_url(text(raw.get("url"), "url"))
    kind = raw.get("type")
    require(kind in ("reel", "carousel", "photo"), f"{key}: expected reel, carousel or photo.")
    date = datetime.fromisoformat(text(raw.get("date"), "date").replace("Z", "+00:00"))
    if date.tzinfo is None:
        date = date.replace(tzinfo=timezone.utc)
    post = {
        "id": key,
        "author": handle(raw.get("author")),
        "type": kind,
        "url": url,
        "date": date.astimezone(timezone.utc).isoformat(),
    }
    for field in (*METRICS, "followers"):
        n = raw.get(field)
        require(
            n is None or (type(n) is int and 0 <= n <= 2**53 - 1),
            f"{key}: {field} must be a nonnegative integer or null.",
        )
        post[field] = n
    for field in (
        "caption",
        "insight",
        "narrative",
        "video",
        "cover",
        "slides",
        "slide_count",
        "order_verified",
    ):
        if raw.get(field) is not None:
            post[field] = raw[field]
    return post


def dedupe(rows):
    unique = {}
    for row in rows:
        post = normalize(row)
        if post is None:
            continue
        key = post["id"]
        if key in unique:
            require(unique[key]["author"] == post["author"], f"{key}: conflicting authors.")
        else:
            unique[key] = post
    return unique


def baseline(posts):
    # A zero for one counter is a real observation when the other counter is positive.
    positive = [p for p in posts if any(p[k] for k in METRICS)][:50]
    result = {}
    for k in METRICS:
        values = [p[k] for p in positive if p[k] is not None]
        result[k] = {"n": len(values), "median": median(values) if values else None}
    return result


def scores(post, baselines):
    result = {}
    for field in METRICS:
        base = baselines.get(post["author"], {}).get(field, {"n": 0, "median": None})
        count = post[field]
        multiple = count / base["median"] if count is not None and base["median"] else None
        result[field] = dict(base, count=count, multiple=multiple)
    return result


def prepare(data, state):
    require(isinstance(data, dict), "Intake must be a JSON object.")
    topics = strings(data.get("topics", state.get("topics")), "topics")
    require(topics, "Supply at least one topic to write examples for.")
    mode = data.get("mode", state.get("mode", "agent"))
    require(mode in ("agent", "jev"), "Choose agent or jev review mode.")
    require(mode == state.get("mode", mode), "Use the shelf's original review mode.")
    demo = data.get("demo", state.get("demo", False))
    require(
        type(demo) is bool and demo == state.get("demo", demo),
        "Keep demonstration and live shelves separate.",
    )
    count = data.get("limit", 25)
    require(type(count) is int and count > 0, "limit must be a positive integer.")
    rows, saves = data.get("posts", []), data.get("saves", [])
    require(isinstance(rows, list) and isinstance(saves, list), "posts and saves must be arrays.")
    feeds = defaultdict(list)
    all_posts = dedupe(rows)
    for p in all_posts.values():
        feeds[p["author"]].append(p)
    explicit = data.get("watchlist", state.get("watchlist", list(feeds)))
    watch = list(dict.fromkeys(handle(x) for x in strings(explicit, "watchlist")))
    watch_limits = set(watch) | set(state["promoted"])
    candidates = {}
    for author, posts in feeds.items():
        posts.sort(key=lambda p: p["date"], reverse=True)
        state["baselines"][author] = baseline(posts)
        if author in watch_limits:
            candidates.update((p["id"], p) for p in posts[:count])
    # Saves arrive newest saved first. A saved post is not a representative creator sample.
    for key, p in dedupe(saves[:100]).items():
        if key in all_posts:
            feed = all_posts[key]
            require(p["author"] == feed["author"], f"{key}: conflicting authors.")
            p = {**p, **{k: v for k, v in feed.items() if v is not None}}
        candidates[key] = dict(p, saved=True)
    seen = state["seen"]
    for key, p in candidates.items():
        if key in seen:
            require(seen[key]["author"] == p["author"], f"{key}: author changed. Check the permalink.")
    state.update(
        topics=topics,
        mode=mode,
        watchlist=watch,
        demo=demo,
        title=text(data.get("title", state.get("title", "Hook shelf")), "title"),
    )
    state["coverage"] = {a: min(len(feeds[a]), count) for a in sorted(watch_limits)}
    pending = [
        {**p, "metrics": scores(p, state["baselines"])}
        for key, p in candidates.items()
        if key not in seen
    ]
    return candidates, {
        "mode": mode,
        "topics": topics,
        "coverage": state["coverage"],
        "blocked_families": state["blocked"],
        "families": sorted({c["family"] for c in state["cards"].values()}),
        "posts": pending,
    }


def review_index(payload, pending, seen):
    require(isinstance(payload, dict), "Reviews must be an object with a reviews array.")
    rows = payload.get("reviews", [])
    require(isinstance(rows, list), "reviews must be an array.")
    expected = {p["id"] for p in pending["posts"]}
    mode = pending["mode"]
    if expected and mode == "jev":
        require(
            payload.get("gate") == "passed" and text(payload.get("eval_ref"), "eval_ref"),
            "Jev eval has not passed. Check the classifier domain before continuing.",
        )
    if rows:
        require(payload.get("mode") == mode, "Review mode must match the intake.")
    index = {}
    receipts = {entry["receipt"] for entry in seen.values() if "receipt" in entry}
    for r in rows:
        require(isinstance(r, dict), "Each review must be an object.")
        key = text(r.get("id"), "id")
        if key in seen:
            continue
        require(key in expected, f"{key}: no matching pending post.")
        require(key not in index, f"Duplicate review for {key}.")
        if mode == "jev":
            receipt = text(r.get("receipt"), "receipt")
            require(receipt not in receipts, "Use a separate Jev receipt for each post.")
            receipts.add(receipt)
        require(r.get("verdict") in ("STEAL", "WATCH", "SKIP"), f"{key}: invalid verdict.")
        require(
            type(r.get("reusable")) is bool and r.get("pattern") in KINDS,
            f"{key}: missing reusable flag or invalid pattern.",
        )
        for field in ("fit", "proof_strength"):
            require(type(r.get(field)) is int and 0 <= r[field] <= 4, f"{key}: {field} must be 0–4.")
        text(r.get("why"), f"{key} why")
        index[key] = r
    missing = sorted(expected - index.keys())
    require(not missing, "Missing reviews for " + ", ".join(missing))
    return index


def family_key(value):
    return " ".join(value.casefold().split())


def make_card(p, r):
    key = p["id"]
    require(r["reusable"] and r["pattern"] != "none", f"{key}: STEAL needs a reusable pattern.")
    require(any(p[k] is not None for k in METRICS), f"{key}: STEAL needs an observed counter.")
    fields = {k: text(r.get(k), f"{key} {k}") for k in ("name", "family", "template", "proof", "shoot")}
    fields["family_key"] = family_key(fields["family"])
    template = fields["template"]
    slots = list(dict.fromkeys(SLOTS.findall(template)))
    require(
        slots
        and not re.search(r"[\[\]]", SLOTS.sub("", template))
        and all(s == s.strip() and s for s in slots),
        f"{key}: use named [blanks] in template.",
    )
    examples = strings(r.get("examples"), "examples")
    require(
        len(examples) == 3
        and len({family_key(e) for e in examples}) == 3
        and not any(SLOTS.search(e) for e in examples),
        f"{key}: write 3 different filled examples.",
    )
    return {
        **{k: p[k] for k in ("id", "author", "url", "date", "type")},
        **fields,
        "pattern": r["pattern"],
        "slots": slots,
        "examples": examples,
    }


def apply_batch(state, candidates, pending, payload, root):
    index = review_index(payload, pending, state["seen"])
    # Validate every card before doing any media work or changing the durable seen set.
    created = {k: make_card(candidates[k], r) for k, r in index.items() if r["verdict"] == "STEAL"}
    visible = []
    for key, post in candidates.items():
        if key in index:
            review = index[key]
            verdict = review["verdict"]
            entry = {"author": post["author"], "verdict": verdict}
            if state["mode"] == "jev":
                entry.update(receipt=review["receipt"], eval_ref=payload["eval_ref"])
            state["seen"][key] = entry
            if verdict == "WATCH":
                state["watch"][key] = {"url": post["url"], "why": review["why"]}
            if verdict == "STEAL" and created[key]["family_key"] not in state["blocked"]:
                state["cards"][key] = created[key]
                visible.append(key)
        if post.get("saved"):
            state["seen"][key]["saved"] = True
        if key in state["cards"]:
            card = state["cards"][key]
            card.update({k: post[k] for k in (*METRICS, "followers")})
            if not card.get("strip"):
                card.update(embedded_strip(post, root))
    hits = Counter(
        v["author"]
        for v in state["seen"].values()
        if v.get("saved") and v["verdict"] in ("STEAL", "WATCH")
    )
    state["promoted"] = sorted(a for a, n in hits.items() if n >= 2 and a not in state["watchlist"])
    return {
        "classified": dict(Counter(r["verdict"] for r in index.values())),
        "new_ids": list(index),
        "new_cards": visible,
        "coverage": state["coverage"],
        "promoted": state["promoted"],
    }


def display_cards(state):
    creators = defaultdict(set)
    for c in state["cards"].values():
        creators[c["family_key"]].add(c["author"])
    return [
        {
            **card,
            "creators": len(creators[card["family_key"]]),
            "metrics": scores(card, state["baselines"]),
            "marks": state["marks"].get(key, {}),
        }
        for key, card in state["cards"].items()
    ]
