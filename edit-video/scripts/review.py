#!/usr/bin/env python3
"""Make local picture sheets and an editable shot log. Requires FFmpeg and Pillow."""

import argparse
import csv
import json
import math
import subprocess
import tempfile
from bisect import bisect_left, bisect_right
from collections import defaultdict
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H, LABEL = 256, 176, 26
US = 1_000_000


def seconds(t):
    return f"{t / US:.6f}" if t is not None else ""


def time_arg(value):
    t = float(value)
    if not math.isfinite(t) or t < 0:
        raise argparse.ArgumentTypeError("expected nonnegative seconds")
    return round(t * US)


def inputs(args):
    cmd = ["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-n",
           "-copyts", "-start_at_zero"]
    if args.start:
        cmd += ["-ss", seconds(args.start)]
    return cmd + ["-i", str(args.source.resolve())]


def video(args):
    # Both passes retain the same decoded pictures, including variable frame durations.
    trim = f"trim=start={seconds(args.start)}"
    if args.end is not None:
        trim += f":end={seconds(args.end)}"
    scale = (f"scale='max(2,round(min({W},{H}*dar)/2)*2)':"
             f"'max(2,round(min({H},{W}/dar)/2)*2)'")
    filters = f"settb=AVTB,{trim},{scale},setsar=1,format=yuv420p,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2"
    return inputs(args) + ["-map", "0:V:0", "-fps_mode", "passthrough",
                           "-enc_time_base:v", "1:1000000", "-vf"], filters


def scan(args, scratch):
    cmd, filters = video(args)
    filters += ",select='gte(scene,0)',metadata=mode=print:key=lavfi.scene_score:file=scores.txt"
    # FrameCRC supplies both PTS and duration in the requested microsecond time base.
    data = subprocess.check_output(cmd + [filters, "-c:v", "wrapped_avframe",
                                         "-f", "framecrc", "-"], cwd=scratch, text=True)
    rows = [line.split(",") for line in data.splitlines() if line and not line.startswith("#")]
    if not rows:
        raise ValueError("no video frames in range")
    times = [int(row[2]) for row in rows]
    scores = [float(line.split("=")[1]) for line in (scratch / "scores.txt").read_text().splitlines()
              if line.startswith("lavfi.scene_score=")]
    if "#tb 0: 1/1000000" not in data or len(times) != len(scores):
        raise ValueError("cannot match FFmpeg frame times and scores")
    if any(a >= b for a, b in zip(times, times[1:])):
        raise ValueError("ambiguous presentation timestamps, inspect the original timeline")
    duration = int(rows[-1][3])
    end = times[-1] + duration if duration > 0 else None
    if end is not None and args.end is not None:
        end = min(end, args.end)
    return times, scores, end


def nearest(times, target):
    i = bisect_left(times, target)
    if i and (i == len(times) or target - times[i - 1] < times[i] - target):
        return i - 1
    return i


def boundaries(args, times, scores, end):
    cuts = {0: "range"}
    if args.detect is not None:
        cuts.update({i: "candidate" for i, s in enumerate(scores) if i and s >= args.detect})
    for t in args.cut:
        i = nearest(times, t)
        beyond = t >= end if end is not None else t > times[-1]
        if not i or beyond or cuts.get(i) == "manual":
            raise ValueError(f"cut {seconds(t)} needs a distinct incoming frame and a preceding frame")
        cuts[i] = "manual"
    return sorted(cuts), cuts


def plan(args, times, scores, end, out):
    starts, kinds = boundaries(args, times, scores, end)
    pages = defaultdict(list)
    grid = []
    next_sample = args.start
    with (out / "frames.csv").open("w", newline="") as f:
        log = csv.writer(f)
        log.writerow(["index", "pts_s", "scene_score", "boundary", "overview"])
        for i, t in enumerate(times):
            sample = t >= next_sample or i == len(times) - 1
            if sample:
                grid.append(i)
                next_sample = args.start + ((t - args.start) // args.step + 1) * args.step
            log.writerow([i, seconds(t), scores[i], kinds.get(i, ""), int(sample)])
    for offset in range(0, len(grid), 25):
        page = grid[offset:offset + 25]
        for j in range(0, len(page), 5):
            pages[f"grid-{offset // 25 + 1:03}"].append(("", page[j:j + 5]))

    with (out / "shots.csv").open("w", newline="") as f:
        log = csv.writer(f)
        notes = ["picture_motion_focus", "speech_text", "music", "ambience_fx",
                 "bridge", "inference", "alternate", "result"]
        log.writerow(["shot", "start_kind", "in_s", "mid_frame_s", "last_frame_s",
                      "out_exclusive_s", *notes])
        for j, first in enumerate(starts):
            stop = starts[j + 1] if j + 1 < len(starts) else len(times)
            last = stop - 1
            limit = times[stop] if stop < len(times) else end
            target = (times[first] + (limit if limit is not None else times[last])) // 2
            mid = bisect_right(times, target, first, stop) - 1
            log.writerow([j + 1, kinds[first], seconds(times[first]), seconds(times[mid]),
                          seconds(times[last]), seconds(limit), *([""] * len(notes))])
            tag = f"{j + 1} {kinds[first]}"
            pages[f"shots-{j // 5 + 1:03}"].append((tag, [first, mid, last]))
            if j:
                before = list(range(max(0, first - 6), first))
                pair = pages[f"cuts-{(j - 1) // 3 + 1:03}"]
                pair.append((f"{j} out", [None] * (6 - len(before)) + before))
                pair.append((tag, list(range(first, min(len(times), first + 6)))))
    return pages, kinds


def render_pages(args, times, pages, out):
    # Keep only the pages currently being drawn. A long shot can span many grids.
    cells = defaultdict(list)
    remaining, sizes, open_pages = {}, {}, {}
    for name, rows in pages.items():
        sizes[name] = (max(len(items) for _, items in rows) * W, len(rows) * (H + LABEL))
        remaining[name] = 0
        for y, (tag, items) in enumerate(rows):
            for x, index in enumerate(items):
                if index is not None:
                    cells[index].append((name, x * W, y * (H + LABEL), tag))
                    remaining[name] += 1
    font = ImageFont.load_default(size=15)
    cmd, filters = video(args)
    cmd += [filters, "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as decoder:
        try:
            for i, t in enumerate(times):
                pixels = decoder.stdout.read(W * H * 3)
                if len(pixels) != W * H * 3:
                    raise ValueError(f"missing decoded frame at {seconds(t)}")
                if i not in cells:
                    continue
                picture = Image.frombytes("RGB", (W, H), pixels)
                for name, x, y, tag in cells[i]:
                    if name not in open_pages:
                        open_pages[name] = Image.new("RGB", sizes[name], "#17202c")
                    page = open_pages[name]
                    page.paste(picture, (x, y))
                    draw = ImageDraw.Draw(page)
                    draw.text((x + 7, y + H + 4), seconds(t) + "s", font=font, fill="white")
                    draw.text((x + 128, y + H + 4), tag, font=font, fill="#88dace")
                    remaining[name] -= 1
                    if not remaining[name]:
                        open_pages.pop(name).save(out / (name + ".jpg"), quality=92)
            if decoder.stdout.read(1) or open_pages:
                raise ValueError("video changed between passes")
        except BaseException:
            decoder.kill()
            raise
        if decoder.wait():
            raise ValueError("picture decode failed")


def extract_audio(args, out):
    info = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "a:0",
                                    "-show_entries", "stream=index", "-of", "csv=p=0",
                                    str(args.source.resolve())], text=True)
    if not info.strip():
        return "no audio stream"
    start = seconds(args.start)
    trim = f"atrim=start={start}"
    if args.end is not None:
        trim += f":end={seconds(args.end)}"
    # Preserve any delay before the sound starts. WAV time zero is the range start.
    filters = f"{trim},asetpts=PTS-{start}/TB,aresample=async=1:first_pts=0"
    wav = out / "listen.wav"
    subprocess.run(inputs(args) + ["-map", "0:a:0", "-af", filters,
                                   "-c:a", "pcm_s16le", str(wav)], check=True)
    first = subprocess.check_output(["ffprobe", "-v", "error", "-read_intervals", "%+#1",
                                     "-show_entries", "packet=pts", "-of", "csv=p=0",
                                     str(wav)], text=True)
    if not first.strip():
        wav.unlink()
        return "no audio samples in range"
    return "listen.wav (first audio stream)"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="local video")
    parser.add_argument("--out", type=Path, required=True, help="new directory")
    parser.add_argument("--start", type=time_arg, default=0, help="inclusive seconds")
    parser.add_argument("--end", type=time_arg, help="exclusive seconds")
    parser.add_argument("--step", type=time_arg, default=250_000, help="grid interval in seconds (0.25)")
    parser.add_argument("--detect", type=float, metavar="SCORE", help="suggest cuts at scene score 0 < SCORE <= 1")
    parser.add_argument("--cut", action="append", type=time_arg, default=[],
                        help="incoming frame time in seconds, repeat for each cut")
    parser.add_argument("--audio", action="store_true", help="include a listening copy of track one")
    args = parser.parse_args()
    if not args.source.is_file():
        parser.error("supply a local video file")
    if not args.step or (args.end is not None and args.end <= args.start):
        parser.error("use a positive interval and end after start")
    if args.detect is not None and not 0 < args.detect <= 1:
        parser.error("use a detection threshold above 0 and at most 1")
    if args.out.exists():
        parser.error("use a fresh output directory to protect existing work")

    try:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=args.out.parent) as folder:
            scratch = Path(folder)
            times, scores, end = scan(args, scratch)
            out = scratch / "review"
            out.mkdir()
            pages, kinds = plan(args, times, scores, end, out)
            render_pages(args, times, pages, out)
            audio = extract_audio(args, out) if args.audio else "not requested"
            report = dict(source=args.source.name, start_s=args.start / US,
                          end_s=args.end / US if args.end is not None else None,
                          frames=len(times), manual=list(kinds.values()).count("manual"),
                          candidates=list(kinds.values()).count("candidate"),
                          threshold=args.detect, step_s=args.step / US, audio=audio)
            (out / "review.json").write_text(json.dumps(report, indent=2) + "\n")
            args.out.mkdir()
            for item in out.iterdir():
                item.rename(args.out / item.name)
            print(f"{args.out}  {json.dumps(report)}")
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
