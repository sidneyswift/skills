#!/usr/bin/env python3
"""Prepare posts, build an offline hook shelf and import feedback. No network calls."""

import argparse
import json
import math
import secrets
import sys
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

from engine import SLOTS, apply_batch, display_cards, prepare, require


def encode(data):
    return json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":"))


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save(path, content):
    with tempfile.NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf-8", delete=False) as f:
        f.write(content)
    Path(f.name).replace(path)


def initial():
    return {
        "version": 1,
        "shelf": secrets.token_hex(8),
        "revision": 0,
        "cards": {},
        "watch": {},
        "seen": {},
        "baselines": {},
        "marks": {},
        "blocked": [],
        "promoted": [],
    }


@contextmanager
def locked(folder):
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    lock = folder / ".shelf.lock"
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        raise ValueError(f"Shelf busy. Check for another run before clearing {lock}.") from None
    try:
        yield
    finally:
        lock.unlink(missing_ok=True)


def feedback(raw):
    """Text and JSON transport the same commands. Leave punctuation inside blanks intact."""
    raw = raw.strip()
    if raw.startswith("{"):
        obj = json.loads(raw)
        require(isinstance(obj.get("lines"), list), "Invalid feedback backup.")
        require(all(isinstance(line, str) for line in obj["lines"]), "Expected feedback lines.")
        return obj["lines"]
    return [line.strip() for line in raw.split("\n") if line.strip()]


def merge(state, lines):
    require(
        lines and lines[0] == f"SHELF {state['shelf']} {state['revision']}",
        "Feedback belongs to another shelf or revision. Open the current page.",
    )
    require(len(lines) > 1, "No edits to import.")
    keys = {
        "STAR": ("star", True),
        "UNSTAR": ("star", False),
        "SHOOT": ("shoot", True),
        "UNSHOOT": ("shoot", False),
    }
    blocked = set(state["blocked"])
    for line in lines[1:]:
        parts = line.split(" ", 2)
        require(len(parts) >= 2 and parts[1] in state["cards"], "Unknown card in feedback.")
        action, key = parts[:2]
        card = state["cards"][key]
        marks = state["marks"].setdefault(key, {})
        if action in keys and len(parts) == 2:
            prop, value = keys[action]
            marks[prop] = value
        elif action == "KILL" and len(parts) == 2:
            blocked.add(card["family_key"])
        elif action == "FILL" and len(parts) == 3:
            values = json.loads(parts[2])
            require(
                isinstance(values, dict)
                and all(k in card["slots"] and isinstance(v, str) for k, v in values.items()),
                "Unrecognized blank or value.",
            )
            marks["values"] = values
        else:
            raise ValueError("Invalid feedback line.")
    for key in list(state["cards"]):
        if state["cards"][key]["family_key"] in blocked:
            del state["cards"][key]
            state["marks"].pop(key, None)
    state["blocked"] = sorted(blocked)
    state["revision"] += 1


def queue(cards):
    for c in cards:
        if c["marks"].get("shoot"):
            values = c["marks"].get("values", {})
            draft = SLOTS.sub(lambda m, data=values: data.get(m[1], "").strip() or m[0], c["template"])
            yield {
                "id": c["id"],
                "name": c["name"],
                "draft": draft,
                "shoot": c["shoot"],
                "source": c["url"],
                "author": c["author"],
            }


def render(state, folder):
    cards = display_cards(state)
    page = {k: state[k] for k in ("shelf", "revision", "title", "demo", "updated", "mode")}
    page.update(cards=cards)
    template = (Path(__file__).resolve().parents[1] / "assets/shelf.html").read_text(encoding="utf-8")
    require(template.count("__PAYLOAD__") == 1, "Check the shelf template.")
    # JSON is inside a non-executing script tag. Never let source text close the tag.
    html = template.replace("__PAYLOAD__", encode(page).replace("<", r"\u003c"))
    shots = list(queue(cards))
    save(folder / "hook-shelf.html", html)
    save(folder / "shoot-queue.json", json.dumps(shots, indent=2, ensure_ascii=False) + "\n")
    return len(shots)


def report(state, result):
    lines = []
    for key in result["new_cards"]:
        c = state["cards"][key]
        metric = "likes" if c["likes"] is not None else "comments"
        lines.append(f"{c['name']} · @{c['author']} · {c[metric]:,} {metric}")
    if lines:
        cost = result["api_cost_usd"]
        value = f"USD {cost:g}" if cost is not None else "unreported"
        lines.append(f"Classification API cost only · {value}")
        print("\n".join(lines))


def run(args):
    folder = args.out.resolve()
    with locked(folder):
        state_file = folder / "state.json"
        if state_file.is_file():
            state = load(state_file)
            require(state.get("version") == 1, "Unsupported state format.")
        else:
            require(args.command in ("prepare", "build"), "Build this shelf first.")
            state = initial()
        if args.command == "prepare" or args.command == "build":
            source = args.intake.resolve()
            candidates, pending = prepare(load(source), state)
            if args.command == "prepare":
                save(folder / "pending.json", json.dumps(pending, indent=2, ensure_ascii=False) + "\n")
                print(f"{len(pending['posts'])} new posts · {folder / 'pending.json'}")
                return
            payload = load(args.reviews) if args.reviews else {}
            result = apply_batch(state, candidates, pending, payload, source.parent)
            # Never count the same receipts twice on a replay.
            cost = payload.get("api_cost_usd") if pending["posts"] else 0
            require(
                cost is None or (type(cost) in (int, float) and math.isfinite(cost) and cost >= 0),
                "api_cost_usd must be a nonnegative amount or null.",
            )
            state["updated"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
            result.update(api_cost_usd=cost, updated=state["updated"], mode=state["mode"])
        elif args.command == "apply":
            merge(state, feedback(args.feedback.read_text(encoding="utf-8-sig")))
        queued = render(state, folder)
        if args.command != "render":
            save(state_file, encode(state) + "\n")
        if args.command == "build":
            save(folder / "last-run.json", json.dumps(result, indent=2, ensure_ascii=False) + "\n")
            (folder / "pending.json").unlink(missing_ok=True)
            report(state, result)
        else:
            print(f"{len(state['cards'])} cards · {queued} queued · {folder / 'hook-shelf.html'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name, help_text in [
        ("prepare", "Normalize intake and list unreviewed posts without changing state."),
        ("build", "Commit a reviewed batch and refresh the page."),
        ("apply", "Merge a copied verdict block or backup and update the shoot queue."),
        ("render", "Rebuild the page and queue from existing state."),
    ]:
        cmd = commands.add_parser(name, help=help_text)
        cmd.add_argument("--out", required=True, type=Path, help="This project's private shelf folder")
        if name in ("prepare", "build"):
            cmd.add_argument("intake", type=Path)
        if name == "build":
            cmd.add_argument("--reviews", type=Path, help="Required when pending posts exist")
        if name == "apply":
            cmd.add_argument("feedback", type=Path)
    run(parser.parse_args())


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, TypeError, KeyError) as exc:
        sys.exit(f"Error: {exc}")
