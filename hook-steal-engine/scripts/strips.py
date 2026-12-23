#!/usr/bin/env python3
"""Prepare local media for the hook shelf. Network access requires an explicit URL command.

Adapted from Single Grain's hook-steal-engine (MIT, see ../LICENSE).
"""

import argparse
import base64
import io
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlsplit


class Unavailable(ValueError):
    """An unusable reference should never be passed off as a verified strip."""


def instagram_url(url):
    """Preserve the case-sensitive shortcode and discard query or tracking parameters."""
    parts = urlsplit(url)
    match = re.fullmatch(r"/(p|reel|tv)/([A-Za-z0-9_-]{1,80})/?", parts.path)
    if (
        parts.scheme != "https"
        or parts.netloc.lower() not in ("instagram.com", "www.instagram.com", "m.instagram.com")
        or not match
    ):
        raise ValueError("Expected an HTTPS Instagram post or reel permalink.")
    kind, code = match.groups()
    return code, f"https://www.instagram.com/{kind}/{code}/"


def times(duration):
    if not math.isfinite(duration) or duration <= 0:
        raise Unavailable("The clip has no usable duration.")
    # Keep the opening dense. Sort fractions for short reels, collapse overlapping times.
    stamps = sorted({0.0, 1.0, 2.0, 3.0, *(round(duration * i / 5, 3) for i in range(1, 5))})
    return [t for t in stamps if t < duration]


def run_media(command):
    try:
        return subprocess.run(command, check=True, capture_output=True, timeout=45).stdout
    except FileNotFoundError as exc:
        raise Unavailable("Install FFmpeg and ffprobe to preview this reel.") from exc
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        raise Unavailable("The reel could not be decoded. Check the local video.") from exc


def frames(video):
    source = str(Path(video).resolve(strict=True))
    if Path(source).suffix.lower() not in (".mp4", ".mov", ".m4v", ".webm", ".mkv"):
        raise Unavailable("Use a local MP4, MOV, M4V, WebM or MKV file.")
    options = ["-v", "error", "-protocol_whitelist", "file", "-format_whitelist", "mov,matroska,webm"]
    raw = run_media(
        ["ffprobe", *options, "-show_entries", "format=duration", "-of", "default=nk=1:nw=1", source]
    )
    try:
        duration = float(raw)
    except ValueError as exc:
        raise Unavailable("The reel duration is unknown.") from exc
    result = []
    for t in times(duration):
        jpg = run_media(
            [
                "ffmpeg",
                "-nostdin",
                *options,
                "-ss",
                str(t),
                "-i",
                source,
                "-map",
                "0:v:0",
                "-frames:v",
                "1",
                "-an",
                "-vf",
                "scale=360:560:force_original_aspect_ratio=decrease:force_divisible_by=2",
                "-q:v",
                "4",
                "-f",
                "image2pipe",
                "-vcodec",
                "mjpeg",
                "pipe:1",
            ]
        )
        if not jpg.startswith(b"\xff\xd8") or not jpg.endswith(b"\xff\xd9"):
            raise Unavailable("A reel frame was missing. Check the clip before using it.")
        result.append((f"{t:g}s", jpg))
    return duration, result


def local_file(root, relative):
    if not isinstance(relative, str) or not relative:
        raise Unavailable("No local media supplied.")
    if Path(relative).is_absolute():
        raise Unavailable("Keep media under the intake folder and use relative paths.")
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise Unavailable("A media file is missing from the intake folder.")
    return path


def thumbnail(path):
    try:
        from PIL import Image, ImageOps
    except ImportError as exc:
        raise Unavailable("Install Pillow to preview images.") from exc
    try:
        with Image.open(path, formats=["JPEG", "PNG", "WEBP"]) as source:
            if source.width * source.height > 40_000_000:
                raise Unavailable("Resize this image before building the strip.")
            image = ImageOps.exif_transpose(source).convert("RGB")
            image.thumbnail((420, 560))
            dest = io.BytesIO()
            image.save(dest, "JPEG", quality=84, optimize=True)
            return dest.getvalue()
    except (OSError, Image.DecompressionBombError) as exc:
        raise Unavailable("Could not read an image. Use JPEG, PNG or WebP.") from exc


def embedded_strip(post, root):
    """Embed a complete verified strip or one short explanation, never a partial guess."""
    try:
        if post["type"] == "reel":
            _, images = frames(local_file(root, post.get("video")))
        elif post["type"] == "carousel":
            slides = post.get("slides")
            if post.get("order_verified") is not True:
                raise Unavailable("Slide order has not been verified.")
            if not isinstance(slides, list) or len(slides) < 2 or len(slides) != post.get("slide_count"):
                raise Unavailable("The full set of slides is missing.")
            files = [local_file(root, name) for name in slides]
            if len(set(files)) != len(files):
                raise Unavailable("Repeated slide file. Verify the full order.")
            first = thumbnail(files[0])
            if first != thumbnail(local_file(root, post.get("cover"))):
                raise Unavailable("Slide 1 does not match the verified cover.")
            images = [
                (f"{n:02d}", first if n == 1 else thumbnail(path)) for n, path in enumerate(files, 1)
            ]
        else:
            images = [("01", thumbnail(local_file(root, post.get("cover"))))]
        return {
            "strip": [
                {"label": label, "jpg": base64.b64encode(data).decode("ascii")} for label, data in images
            ],
            "issue": "",
        }
    except Unavailable as exc:
        return {"strip": [], "issue": str(exc)}
    except (OSError, RuntimeError, ValueError):
        return {"strip": [], "issue": "The media could not be verified."}


def online(url, directory=None):
    """Optional public-post helper. Never use browser cookies, a proxy or login tricks."""
    _, canonical = instagram_url(url)
    try:
        from yt_dlp import YoutubeDL
    except ImportError as exc:
        raise Unavailable("Install yt-dlp to read public post URLs.") from exc
    options = {
        "quiet": True,
        "no_warnings": True,
        "retries": 1,
        "socket_timeout": 15,
        "ignore_no_formats_error": directory is None,
    }
    if directory:
        options.update(outtmpl=str(directory / "reel.%(ext)s"), noplaylist=True)
    try:
        with YoutubeDL(options) as client:
            data = client.extract_info(canonical, download=directory is not None)
            if directory:
                return Path(client.prepare_filename(data))
            entries = list(data.get("entries") or [])
            ids = [entry.get("id") if entry else None for entry in entries]
    except Exception as exc:
        raise Unavailable("Public media unavailable. Use an authorized export.") from exc
    if len(ids) < 2 or not all(ids) or len(set(ids)) != len(ids):
        raise Unavailable("A complete ordered child list was not available.")
    return {"count": len(ids), "child_ids_in_order": ids}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("carousel-order").add_argument("url")
    frame_cmd = commands.add_parser("frames")
    frame_cmd.add_argument("source", help="Local video file or public Instagram reel permalink")
    frame_cmd.add_argument("--out", required=True, type=Path, help="New or empty directory")
    args = parser.parse_args()
    if args.command == "carousel-order":
        print(json.dumps(online(args.url), indent=2))
        return
    if args.out.exists() and any(args.out.iterdir()):
        raise ValueError("Choose an empty output folder.")
    args.out.mkdir(parents=True, exist_ok=True)
    video = args.source
    if video.startswith("https://"):
        with tempfile.TemporaryDirectory() as temp:
            path = online(video, Path(temp))
            video = args.out / ("reel" + path.suffix)
            import shutil

            shutil.copyfile(path, video)
    duration, images = frames(video)
    manifest = {"duration_s": duration, "frames": []}
    for n, (label, jpg) in enumerate(images, 1):
        name = f"frame_{n:02d}_{label}.jpg"
        (args.out / name).write_bytes(jpg)
        manifest["frames"].append({"file": name, "label": label})
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(f"Error: {exc}")
