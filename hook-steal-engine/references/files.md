# Files and media

Use UTF-8 JSON. Keep the intake and media under the same private project folder. Use a fresh folder for a new audience, a demo or a different classifier. Set `WORK` to the absolute folder path. Run the commands in [the skill](../SKILL.md) from the installed skill directory. Only the optional URL commands below contact Instagram.

## Intake

The example is **fictional**. Remove `demo` for real work. Demo pages suppress source links. Replace the post, author, numbers and text with actual observations. Omit unavailable fields or use `null`. Set `topics` from the user's brief or project sources. Set `watchlist` to the handles that should be reviewed. It defaults to the feed authors on the first build and the saved list thereafter. `limit` overrides the default of 25 new candidates per creator, including previously seen IDs in that window.

```json
{
  "demo": true,
  "mode": "agent",
  "topics": ["running a repair studio", "tool selection"],
  "watchlist": ["example_bench"],
  "posts": [{
    "url": "https://www.instagram.com/reel/DemoBench01/",
    "author": "example_bench", "type": "reel", "date": "2026-05-06T13:30:00Z",
    "likes": 148, "comments": 12, "followers": 860,
    "caption": "The clamp looked fine until we put a straightedge on it.",
    "insight": "A small gap reveals the fault.",
    "narrative": "Show the gap, test the jaw, repeat after adjustment."
  }],
  "saves": []
}
```

- Required per row are a canonical HTTPS Instagram post, reel or TV permalink, an author handle, a date (ISO 8601, UTC if unspecified), and a `reel`, `carousel` or `photo` type. Feed rows can include extra history. Stories are ignored. The first record for an ID wins within each source. Preserve the newest observation. Include `caption`, `insight` and `narrative` when available.
- You may put Instagram Post Scraper dataset rows directly in `posts`. The parser accepts `ownerUsername`, `timestamp`, `likesCount`, `commentsCount` and `Image`, `Video` or `Sidecar`. It also accepts `username`, `permalink`, `timestamp`, `like_count`, `comments_count` and `media_type` of `IMAGE`, `VIDEO` or `CAROUSEL_ALBUM`. Confirm the media type and map it explicitly if different. The parser ignores external media URLs. Download authorized media separately and add local paths.
- Keep `saves` in newest **save** order, independent of publication dates. Resolve bare saved links first. Two unique STEAL or WATCH results from an author in saves put them in `promoted` for the next run. A feed and save overlap counts once. For a save-only author, put any representative baseline history in `posts` and specify `watchlist` explicitly, using `[]` if appropriate.

## Review file

Run `prepare` first. Use the exact case-sensitive `id` from each pending row. Return one decision per ID. The five labels and `why` are required for every verdict. Only STEAL needs the additional card fields from `name` through `shoot`. See [review guidance](review.md). A STEAL requires an observed like or comment count. Resolve missing counters before finalizing an otherwise valuable card. Never invent them. Use `null` when no classification API cost receipt is available. Use 0 only if known.

```json
{
  "mode": "agent",
  "api_cost_usd": 0,
  "reviews": [{
    "id": "DemoBench01", "reusable": true, "pattern": "teardown",
    "fit": 4, "proof_strength": 4, "verdict": "STEAL",
    "why": "A visible test makes a hidden defect obvious.",
    "name": "Put the fault in plain sight",
    "family": "Reveal the defect with one test",
    "proof": "The straightedge exposes a gap the eye misses, then checks the repair.",
    "template": "Think [object] is fine? Try [test].",
    "examples": [
      "Think that worktop is flat? Roll a bearing across it.",
      "Think the drawer is square? Compare the two diagonals.",
      "Think your new bit is centered? Watch the tip turn against a fixed mark."
    ],
    "shoot": "Open on a sliver of light under the ruler. Adjust the jaw and repeat in the same framing."
  }]
}
```

## Attach local media

Paths are relative to the intake file and must stay in its folder tree. Use a dedicated input folder. Inspect the downloaded files and the rendered strip before delivery. Do not attach credential files, expiring URLs, or private material the user did not authorize. The local review and page builder use the Python standard library. Images additionally need Pillow. Reel decoding needs FFmpeg and ffprobe on PATH. Only public URL resolution needs yt-dlp.

- **Photo.** Set `"cover": "media/photo.jpg"`. Supply JPEG, PNG or WebP.
- **Carousel.** Resolve each child of a save to its own media reference. With a public watchlist post, `python3 scripts/strips.py carousel-order "$URL"` can return ordered child IDs. These may be numeric IDs. Reconcile them with the actual slides, total count and separately checked cover. For video children use a representative still in that slot. After verification supply `"slides": ["media/01.jpg","media/02.jpg"], "slide_count": 2, "cover": "media/cover.jpg", "order_verified": true`. The builder requires a complete set, distinct files and identical normalized first and cover images. If encodings differ, check both by eye before using the same verified cover asset for both positions. An incomplete or uncertain sequence gets a reason instead of a guessed strip.
- **Reel.** Supply `"video": "media/reel.mp4"`. The builder extracts the opening frame, 1, 2 and 3 seconds and 20%, 40%, 60% and 80% of the duration, sorted and deduplicated. To inspect frames separately run `python3 scripts/strips.py frames "$VIDEO" --out "$WORK/inspection"` with a local video or an authorized public reel URL and a new directory. For a successful URL download use the retained local video for `video`. Stop on private, unavailable or login-gated media.

## Persistence

- `pending.json` is a temporary review list. A successful build clears it. A failed validation leaves the previous decisions intact. Fix the input and reuse any valid review receipts.
- `state.json` holds seen IDs, the WATCH log, author baselines, promoted handles, cards with embedded thumbnails, blocked families, edits and classifier provenance. Keep it private. `last-run.json` records coverage, all newly classified IDs in `new_ids`, displayed additions in `new_cards` and classification cost. The script recomputes baselines from the feed supplied on each run, so resend the full recent window.
- `hook-shelf.html` works offline. The user can copy a verdict block or download a JSON backup. `STAR` and `SHOOT` select cards, `UNSTAR` and `UNSHOOT` clear them, `KILL` blocks the whole family, and `FILL` replaces one card's typed blanks. Preserve the `SHELF` header and revision. Import once per batch. Reopen the updated page after import. Reject stale or mismatched edits without discarding the newer state.
- `shoot-queue.json` contains the filled draft, remaining blanks, filming note and source for every queued card after import. To recover the page and queue from saved state run `python3 scripts/shelf.py render --out "$WORK"`. Run one writer per folder.

If the user asks you directly to edit the shelf, use the current `shelf` and `revision` from state, the card's exact ID and its slot names without brackets. For example, this fictional block pins the card, queues it and fills two blanks. Include any previous blank values the user wants to keep.

```text
SHELF e15cafebabe01234 0
STAR DemoBench01
SHOOT DemoBench01
FILL DemoBench01 {"object":"the drawer","test":"measuring both diagonals"}
```
