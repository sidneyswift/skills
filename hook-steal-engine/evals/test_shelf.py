"""Behavioral tests. Run python3 -B -m unittest discover -s evals from the skill folder."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / "scripts"))

from engine import normalize, prepare
from shelf import initial
from strips import embedded_strip, times


def post(key, author="demo", **extra):
    return {
        "author": author,
        "url": f"https://www.instagram.com/p/{key}/?tracking=strip-me",
        "date": "2026-04-20",
        "type": "photo",
        "likes": 120,
        "comments": 12,
        **extra,
    }


def review(key, verdict="STEAL", **extra):
    return {
        "id": key,
        "verdict": verdict,
        "reusable": True,
        "pattern": "teardown",
        "fit": 3,
        "proof_strength": 4,
        "why": "The before and after are audible.",
        "name": "Find the double",
        "family": "Isolate the cause",
        "proof": "The extra voice disappears when the second take is muted.",
        "template": "Solo [part]. Can you hear [part] now?",
        "examples": ["Solo the vocal.", "Listen for the snare.", "Compare both room mics."],
        "shoot": "Show the mute button and play both versions.",
        **extra,
    }


class ShelfFixture(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.out = self.root / "private shelf"

    def run_cli(self, *args, success=True):
        command = [sys.executable, "-B", str(SKILL / "scripts/shelf.py"), *args, "--out", self.out]
        result = subprocess.run(
            command, capture_output=True, text=True, cwd=self.root, timeout=25, check=False
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout if success else result.stderr

    def load(self, name="state.json"):
        return json.loads((self.out / name).read_text())

    def write(self, name, obj):
        (self.root / name).write_text(json.dumps(obj))
        return name

    def batch(self, rows, results=None, *, success=True, config=None, **extra):
        intake = {"topics": ["Recording"], "posts": rows, **(config or {})}
        cmd = ["build", self.write("intake.json", intake)]
        if results is not None:
            payload = {"mode": "agent", "api_cost_usd": 0, "reviews": results, **extra}
            cmd += ["--reviews", self.write("decisions.json", payload)]
        return self.run_cli(*cmd, success=success)

    def page(self):
        html = (self.out / "hook-shelf.html").read_text()
        return json.loads(html.split('id="payload">', 1)[1].split("</script>", 1)[0])

    def edits(self, lines, backup=False, success=True):
        state = self.load()
        lines = [f"SHELF {state['shelf']} {state['revision']}", *lines]
        (self.root / "edit").write_text(json.dumps({"lines": lines}) if backup else "\n".join(lines))
        return self.run_cli("apply", "edit", success=success)


class Shelf(ShelfFixture):
    def test_latest_window_history_and_zero_counters(self):
        latest = date(2026, 5, 1)
        rows = [
            post(f"p{i}", date=str(latest - timedelta(days=i)), likes=i, comments=0) for i in range(60)
        ]
        rows.extend([{"type": "story"}, post("a", "other", likes=None, comments=1)])
        data = {"topics": ["music"], "posts": rows[::-1], "watchlist": ["@Demo", "other", "absent"]}
        self.run_cli("prepare", self.write("input", data))
        self.assertFalse((self.out / "state.json").exists())
        info = self.load("pending.json")
        self.assertEqual(info["coverage"], {"demo": 25, "other": 1, "absent": 0})
        samples = {r["id"]: r["metrics"] for r in info["posts"]}
        self.assertIn("p24", samples)
        self.assertNotIn("p25", samples)
        self.assertEqual(samples["p0"]["likes"], {"count": 0, "n": 50, "median": 25.5, "multiple": 0})
        self.assertEqual(samples["p0"]["comments"]["median"], 0)
        self.assertIsNone(samples["p0"]["comments"]["multiple"])
        self.assertIsNone(samples["a"]["likes"]["multiple"])

    def test_exports_and_duplicate_permalink(self):
        raw = {
            "ownerUsername": "@Demo",
            "type": "Sidecar",
            "timestamp": "2026-03-06",
            "likesCount": -1,
            "commentsCount": 40,
            "url": "https://instagram.com/p/Demo_1/",
        }
        graph = {
            "username": "demo",
            "media_type": "VIDEO",
            "timestamp": raw["timestamp"],
            "like_count": 3,
            "comments_count": 0,
            "permalink": "https://instagram.com/reel/z1/",
        }
        self.assertIsNone(normalize(raw)["likes"])
        self.assertEqual(normalize(graph)["type"], "reel")
        self.batch([raw, graph, post("Demo_1")], [review("Demo_1"), review("z1", "WATCH")])
        self.assertEqual(len(self.load()["seen"]), 2)
        c = self.page()["cards"][0]
        self.assertEqual(c["type"], "carousel")
        self.assertEqual(c["url"], "https://www.instagram.com/p/Demo_1/")
        self.assertEqual(self.load()["watch"]["z1"]["url"], "https://www.instagram.com/reel/z1/")
        self.assertNotIn("watch", self.page())

    def test_replay_and_updated_metrics(self):
        rows = [post("a"), post("b"), post("c")]
        results = [review("a"), review("b", "SKIP"), review("c", "WATCH")]
        self.assertIn("120 likes", self.batch(rows, results))
        self.assertEqual(self.load("last-run.json")["new_ids"], ["a", "b", "c"])
        self.assertEqual(self.batch([post("a", likes=360), *rows[1:]]), "")
        self.assertEqual(self.page()["cards"][0]["metrics"]["likes"]["multiple"], 3)
        self.assertEqual(self.batch(rows, results, api_cost_usd=3.5), "")
        self.assertEqual(self.load("last-run.json")["api_cost_usd"], 0)
        self.assertEqual(self.load("last-run.json")["new_ids"], [])

    def test_saves_promote_distinct_authors_for_next_pull(self):
        saves = [post("a", "new"), post("b", "new"), post("c", "other"), post("c", "other")]
        results = [review("a"), review("b", "WATCH"), review("c")]
        self.batch([], results, config={"saves": saves, "watchlist": []})
        self.assertEqual(self.load()["promoted"], ["new"])
        self.assertIsNone(self.page()["cards"][0]["metrics"]["likes"]["median"])
        self.batch([post("d", "new"), post("f", "other")], [review("d")])
        self.assertIn("d", self.load()["seen"])
        self.assertNotIn("f", self.load()["seen"])
        data = {"topics": ["test"], "saves": [post(f"save{i}") for i in range(110)]}
        self.assertEqual(len(prepare(data, initial())[1]["posts"]), 100)

    def test_family_pinning_draft_queue_remove_and_block(self):
        rows = [post("a", "first"), post("b", "second"), post("c", "third"), post("d", "third")]
        self.batch(
            rows, [review("a"), review("b"), review("c"), review("d", family="   Isolate THE cause")]
        )
        self.assertEqual({c["creators"] for c in self.page()["cards"]}, {3})
        self.edits(["STAR a", "SHOOT a", 'FILL a {"part":"the 🎸"}'])
        self.assertEqual(
            self.load("shoot-queue.json")[0]["draft"], "Solo the 🎸. Can you hear the 🎸 now?"
        )
        self.assertTrue(self.page()["cards"][0]["marks"]["star"])
        self.assertIn("revision", self.run_cli("apply", "edit", success=False))
        self.edits(["UNSTAR a", "UNSHOOT a", "FILL a {}"], backup=True)
        self.assertFalse(self.load()["marks"]["a"]["star"])
        self.assertEqual(self.load("shoot-queue.json"), [])
        self.edits(["SHOOT b", "KILL a"])
        self.assertEqual(self.page()["cards"], [])
        self.assertEqual(self.load("shoot-queue.json"), [])
        self.assertEqual(self.batch([post("e", "first")], [review("e")]), "")
        self.assertEqual(self.load()["cards"], {})
        self.assertIn("e", self.load()["seen"])

    def test_no_partial_commit_on_invalid_batch_or_edits(self):
        self.batch([post("a")], [review("a")])
        old = self.load()
        invalid = [
            [],
            [review("b", fit=8)],
            [review("b", examples=["one"] * 3)],
            [review("b", template="no blanks")],
            [review("b"), review("b")],
        ]
        for reviews in invalid:
            self.batch([post("b")], reviews, success=False)
        self.batch([post("b", likes=None, comments=None)], [review("b")], success=False)
        self.edits(["STAR a", "KILL nonexistent"], success=False)
        self.edits(['FILL a {"unrecognized":"oops"}'], success=False)
        self.assertEqual(self.load(), old)

    def test_connected_metadata_gate_and_receipts(self):
        # Only local schema validation. No service calls or genuine provider results.
        profiles = [post("a"), post("b")]
        config = {"mode": "jev"}
        decisions = [review("a", receipt="mock-1"), review("b", receipt="mock-2")]
        self.batch(profiles, decisions, config=config, mode="jev", gate="stale", success=False)
        self.batch(profiles, decisions, config=config, mode="jev", gate="passed", success=False)
        meta = {"config": config, "mode": "jev", "gate": "passed", "eval_ref": "mock-domain-1"}
        self.batch(profiles, [decisions[0], review("b", receipt="mock-1")], success=False, **meta)
        self.assertFalse((self.out / "state.json").exists())
        msg = self.batch(profiles, decisions, api_cost_usd=0.012, **meta)
        self.assertIn("0.012", msg)
        self.batch([post("c")], [review("c", receipt="mock-2")], success=False, **meta)
        self.batch(profiles, config={"mode": "agent"}, success=False)

    def test_markup_boundary_and_valid_source_links(self):
        hostile = '</script><script>alert("test")</script>'
        self.batch([post("a", caption="not for the page")], [review("a", name=hostile)])
        source = (self.out / "hook-shelf.html").read_text()
        self.assertNotIn(hostile, source)
        self.assertNotIn("not for the page", source)
        self.assertEqual(self.page()["cards"][0]["name"], hostile)
        for bad in (
            "javascript:alert(1)",
            "https://instagram.com.example.org/p/test/",
            "https://instagram.com@localhost/p/test/",
        ):
            self.batch([post("a", url=bad)], success=False)

    def test_carousel_cover_count_order_and_path(self):
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("Pillow not installed")
        for color in ("green", "orange"):
            Image.new("RGB", (96, 120), color).save(self.root / (color + ".png"))
        item = {
            "type": "carousel",
            "slides": ["green.png", "orange.png"],
            "cover": "green.png",
            "order_verified": True,
            "slide_count": 2,
        }
        strip = embedded_strip(item, self.root)
        self.assertEqual([f["label"] for f in strip["strip"]], ["01", "02"])
        for change in (
            {"order_verified": False},
            {"slide_count": 3},
            {"cover": "orange.png"},
            {"cover": "../other.png"},
            {"slides": ["green.png"] * 2},
        ):
            strip = embedded_strip({**item, **change}, self.root)
            self.assertTrue(strip["issue"])
            self.assertFalse(strip["strip"])

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg not installed")
    def test_real_reel_frame_order(self):
        self.assertEqual(times(5), [0, 1, 2, 3, 4])
        self.assertEqual(times(0.5), [0, 0.1, 0.2, 0.3, 0.4])
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-f",
                "lavfi",
                "-i",
                "color=blue:size=90x160:duration=6:rate=10",
                "-c:v",
                "mpeg4",
                "demo.mp4",
            ],
            cwd=self.root,
            check=True,
            timeout=15,
        )
        result = embedded_strip({"type": "reel", "video": "demo.mp4"}, self.root)
        self.assertEqual(
            [f["label"] for f in result["strip"]],
            ["0s", "1s", "1.2s", "2s", "2.4s", "3s", "3.6s", "4.8s"],
            result["issue"],
        )


if __name__ == "__main__":
    unittest.main()
