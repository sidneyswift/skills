"""Run with python3 -m unittest discover -s edit-video/evals -v."""

import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

from PIL import Image

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "review.py"


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", *args], check=True)


def rows(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


class ReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(tmp.name)
        cls.clip = cls.root / "two shots.mkv"
        # The file clock starts five seconds late. The tone begins 300 ms after picture.
        ffmpeg("-f", "lavfi", "-i", "color=black:s=160x90:r=10:d=1",
               "-f", "lavfi", "-i", "color=white:s=160x90:r=10:d=1",
               "-itsoffset", "0.3", "-f", "lavfi", "-i",
               "sine=frequency=1000:sample_rate=48000:duration=0.8",
               "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
               "-map", "[v]", "-map", "2:a", "-c:v", "ffv1", "-c:a", "pcm_s16le",
               "-output_ts_offset", "5", cls.clip)
        cls.vfr = cls.root / "portrait.mkv"
        ffmpeg("-f", "lavfi", "-i", "testsrc2=s=100x200:r=10:d=1",
               "-vf", "select='eq(n,0)+eq(n,1)+eq(n,6)+eq(n,7)+eq(n,9)'",
               "-fps_mode", "vfr", "-c:v", "ffv1", cls.vfr)

    def review(self, source, folder, *args, fail=False):
        dest = self.root / folder
        digest = hashlib.sha256(source.read_bytes()).digest()
        result = subprocess.run([sys.executable, SCRIPT, source, "--out", dest, *args],
                                text=True, capture_output=True)
        self.assertEqual(hashlib.sha256(source.read_bytes()).digest(), digest)
        self.assertEqual(result.returncode != 0, fail, result.stderr)
        return dest

    def test_detect_and_inspect_both_sides(self):
        dest = self.review(self.clip, "detect", "--detect", "0.2", "--step", "0.000001")
        shots = rows(dest / "shots.csv")
        self.assertEqual([s["start_kind"] for s in shots], ["range", "candidate"])
        self.assertEqual(shots[0]["out_exclusive_s"], shots[1]["in_s"])
        self.assertEqual(shots[1]["in_s"], "1.000000")
        self.assertEqual(shots[1]["out_exclusive_s"], "2.000000")
        frames = rows(dest / "frames.csv")
        self.assertEqual(len(frames), 20)
        self.assertTrue(all(row["overview"] == "1" for row in frames))
        with Image.open(dest / "cuts-001.jpg") as image:
            # Every column in row one is the outgoing dark shot. Row two is white.
            w, h = image.width // 6, image.height // 2
            for k in range(6):
                self.assertLess(max(image.getpixel((k * w + w // 2, h // 2))), 10)
                self.assertGreater(min(image.getpixel((k * w + w // 2, h + h // 2))), 245)

    def test_vfr_and_silent_clip(self):
        dest = self.review(self.vfr, "variable", "--cut", "0.69", "--audio")
        frames = rows(dest / "frames.csv")
        self.assertEqual([float(row["pts_s"]) for row in frames], [0, 0.1, 0.6, 0.7, 0.9])
        shots = rows(dest / "shots.csv")
        self.assertEqual(shots[0]["mid_frame_s"], "0.100000")
        self.assertEqual(shots[1]["start_kind"], "manual")
        self.assertEqual(shots[1]["in_s"], "0.700000")
        self.assertFalse((dest / "listen.wav").exists())
        self.assertEqual(json.loads((dest / "review.json").read_text())["audio"], "no audio stream")
        with Image.open(dest / "grid-001.jpg") as image:
            image.verify()

    def test_range_and_audio_offset(self):
        dest = self.review(self.clip, "range", "--start", "0.15", "--end", "1.4",
                           "--cut", "1", "--detect", "0.2", "--audio")
        shots = rows(dest / "shots.csv")
        self.assertEqual([s["start_kind"] for s in shots], ["range", "manual"])
        self.assertEqual(shots[0]["in_s"], "0.200000")
        self.assertEqual(shots[1]["last_frame_s"], "1.300000")
        with wave.open(str(dest / "listen.wav")) as audio:
            self.assertEqual(audio.getframerate(), 48000)
            self.assertFalse(any(audio.readframes(7200)))
            self.assertTrue(any(audio.readframes(480)))

    def test_picture_outlasts_audio(self):
        dest = self.review(self.clip, "late", "--audio", "--start", "1.3", "--end", "1.9")
        self.assertFalse((dest / "listen.wav").exists())
        self.assertEqual(len(rows(dest / "frames.csv")), 6)
        report = json.loads((dest / "review.json").read_text())
        self.assertEqual(report["audio"], "no audio samples in range")

    def test_protect_notes_and_reject_bad_ranges(self):
        dest = self.review(self.clip, "notes")
        notes = dest / "shots.csv"
        notes.write_text("previous edit")
        self.review(self.clip, "notes", fail=True)
        self.assertEqual(notes.read_text(), "previous edit")
        for options in [("--step", "0"), ("--cut", "0"), ("--start", "4"),
                        ("--end", "0"), ("--cut", "1", "--cut", "1.01")]:
            with self.subTest(options=options):
                self.assertFalse(self.review(self.clip, "invalid", *options, fail=True).exists())


if __name__ == "__main__":
    unittest.main()
