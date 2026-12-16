#!/usr/bin/env python3
"""Check a local video export and optionally sample frames for visual review."""

import argparse
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


def run(executable, args):
    binary = shutil.which(executable)
    if binary is None:
        raise ValueError(f"{executable} was not found on PATH")
    completed = subprocess.run(
        [binary, *args], stdin=subprocess.DEVNULL, capture_output=True,
        text=True, errors="replace", check=False
    )
    if completed.returncode:
        raise ValueError(completed.stderr.strip() or f"{executable} failed")
    return completed.stdout


def positive_seconds(value):
    result = float(value)
    if not math.isfinite(result) or result < 0:
        raise argparse.ArgumentTypeError("expected a finite, non-negative time")
    return result


def frame_size(value):
    parts = re.fullmatch(r"([1-9][0-9]*)[xX]([1-9][0-9]*)", value)
    if not parts:
        raise argparse.ArgumentTypeError("expected WIDTHxHEIGHT")
    return tuple(map(int, parts.groups()))


def read_duration(*values):
    for value in values:
        try:
            seconds = float(value)
        except (TypeError, ValueError):
            continue
        if math.isfinite(seconds) and seconds > 0:
            return seconds
    raise ValueError("Could not determine the video duration")


def probe(path):
    metadata = json.loads(run("ffprobe", [
        "-v", "error", "-protocol_whitelist", "file",
        "-show_format", "-show_streams", "-of", "json", str(path)
    ]))
    streams = metadata.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    if video is None:
        raise ValueError("No moving-picture stream found")
    audio = [s for s in streams if s.get("codec_type") == "audio"]
    width, height = video["width"], video["height"]
    rotation = next(
        (x["rotation"] for x in video.get("side_data_list", []) if "rotation" in x),
        video.get("tags", {}).get("rotate", 0),
    )
    if abs(float(rotation)) % 180 == 90:
        display_size = height, width
    else:
        display_size = width, height
    duration = read_duration(metadata.get("format", {}).get("duration"), video.get("duration"))
    return video, audio, display_size, duration, rotation


def contact_sheet(path, output, video, size, duration, requested_times):
    if output.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
        raise ValueError("The contact sheet must be a PNG or JPEG")
    if output.exists():
        raise ValueError(f"Contact sheet already exists: {output}")
    picture_length = read_duration(video.get("duration"), duration)
    times = requested_times or [picture_length * f for f in (.04, .17, .34, .51, .68, .85, .96)]
    if len(times) > 24 or any(t >= picture_length for t in times):
        raise ValueError("Choose at most 24 sample times, within the picture stream")

    tile_width = 216
    tile_height = max(120, min(384, 2 * round(tile_width * size[1] / size[0] / 2)))
    scale_filter = (
        f"scale={tile_width}:{tile_height}:force_original_aspect_ratio=decrease,"
        f"pad={tile_width}:{tile_height}:(ow-iw)/2:(oh-ih)/2:color=0x181818,setsar=1"
    )
    cols = min(4, len(times))
    rows = math.ceil(len(times) / cols)
    with tempfile.TemporaryDirectory(prefix="concat-review-") as temp:
        directory = Path(temp)
        for i, seconds in enumerate(times):
            target = directory / f"frame{i:02d}.png"
            run("ffmpeg", [
                "-v", "error", "-protocol_whitelist", "file",
                "-ss", f"{seconds:.6f}", "-i", str(path),
                "-map", f"0:{video['index']}", "-an", "-vf", scale_filter,
                "-frames:v", "1", "-update", "1", str(target)
            ])
            if not target.is_file():
                raise ValueError(f"No frame decoded at {seconds:.3f}s; sample an earlier time")
        staged = directory / ("sheet" + output.suffix)
        run("ffmpeg", [
            "-v", "error", "-protocol_whitelist", "file",
            "-framerate", "1", "-i", str(directory / "frame%02d.png"),
            "-vf", f"tile={cols}x{rows}:padding=5:margin=5:color=0x181818",
            "-frames:v", "1", "-update", "1", str(staged)
        ])
        with staged.open("rb") as source, output.open("xb") as destination:
            shutil.copyfileobj(source, destination)
    print(f"Contact sheet: {output}")
    print("Sample times, in reading order: " + ", ".join(f"{t:.3f}s" for t in times))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path, help="local video file")
    parser.add_argument("--size", type=frame_size, help="expected upright WIDTHxHEIGHT")
    parser.add_argument("--duration", type=positive_seconds, help="expected duration in seconds")
    parser.add_argument("--tolerance", type=positive_seconds, default=.08,
                        help="allowed duration difference, in seconds (default .08)")
    parser.add_argument("--audio", choices=("any", "required", "forbidden"), default="any")
    parser.add_argument("--decode", action="store_true", help="decode all expected media streams")
    parser.add_argument("--sheet", type=Path, help="optional new PNG or JPEG review sheet")
    parser.add_argument("--at", type=positive_seconds, nargs="+",
                        help="seconds to sample in the sheet")
    args = parser.parse_args()
    if args.at is not None and args.sheet is None:
        parser.error("--at requires --sheet")

    try:
        path = args.video.resolve()
        if not path.is_file():
            raise ValueError(f"No video file at {path}")
        video, audio, display, duration, rotation = probe(path)
        print(f"Video: {video.get('codec_name', '?')} | "
              f"coded {video['width']}x{video['height']} | "
              f"display {display[0]}x{display[1]} | rotation {rotation}° | "
              f"fps {video.get('avg_frame_rate', '?')} | {duration:.3f}s")
        print("Audio: " + (", ".join(f"{s.get('codec_name', '?')} "
                                    f"({s.get('channels', '?')} channels)" for s in audio)
                            or "none"))
        problems = []
        if args.size is not None and display != args.size:
            problems.append(f"expected display size {args.size[0]}x{args.size[1]}")
        if args.duration is not None and abs(duration - args.duration) > args.tolerance:
            problems.append(f"expected duration {args.duration:g}s ± {args.tolerance:g}s")
        if args.audio == "required" and not audio:
            problems.append("expected audio but no audio stream is present")
        if args.audio == "forbidden" and audio:
            problems.append("expected a silent export but audio is present")
        if problems:
            raise ValueError("; ".join(problems))

        if args.decode:
            run("ffmpeg", [
                "-v", "error", "-xerror", "-protocol_whitelist", "file", "-i", str(path),
                "-map", f"0:{video['index']}", "-map", "0:a?", "-sn", "-dn", "-f", "null", "-"
            ])
            print("Decode: OK")
        if args.sheet:
            contact_sheet(path, args.sheet.absolute(), video, display, duration, args.at)
        print("Media checks passed. Review the picture and sound separately.")
        return 0
    except (OSError, ValueError, KeyError) as error:
        print(f"Review failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
