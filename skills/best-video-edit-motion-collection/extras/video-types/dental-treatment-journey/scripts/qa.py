"""Build a one-frame-per-second contact sheet and report media measurements."""
from __future__ import annotations

import json
import argparse
import math
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
sys.path.insert(0, str(OUT / "deps"))

import cv2
from PIL import Image, ImageDraw, ImageFont


def check_video(video: Path) -> None:
    if not video.exists():
        raise FileNotFoundError(video)
    info = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration:stream=codec_type,width,height,r_frame_rate", "-of", "json", str(video)
    ], text=True))
    duration = float(info["format"]["duration"])
    vstream = next(s for s in info["streams"] if s["codec_type"] == "video")
    cap = cv2.VideoCapture(str(video))
    if not cap.isOpened():
        raise RuntimeError("Could not decode output for contact sheet")
    tile_w, tile_h, cols = 150, round(150 * vstream["height"] / vstream["width"]), 6
    n = math.ceil(duration)
    rows = math.ceil(n / cols)
    sheet = Image.new("RGB", (cols * tile_w, rows * (tile_h + 24)), "#101820")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 16)
    for sec in range(n):
        cap.set(cv2.CAP_PROP_POS_MSEC, sec * 1000)
        ok, frame = cap.read()
        if not ok:
            break
        thumb = cv2.resize(frame, (tile_w, tile_h), interpolation=cv2.INTER_AREA)
        x, y = (sec % cols) * tile_w, (sec // cols) * (tile_h + 24)
        sheet.paste(Image.fromarray(cv2.cvtColor(thumb, cv2.COLOR_BGR2RGB)), (x, y))
        draw.text((x + 5, y + tile_h + 2), f"{sec:02d}s", font=font, fill="white")
    cap.release()
    suffix = "A" if "_A_" in video.name else "B" if "_B_" in video.name else video.stem
    target = OUT / f"contact_sheet_{suffix}.jpg"
    sheet.save(target, quality=88)
    check = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-vn", "-af",
        "loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "NUL"
    ], capture_output=True, text=True, check=True)
    match = re.search(r'\{\s*"input_i".*?\}', check.stderr, re.S)
    if not match:
        raise RuntimeError("Could not measure integrated loudness")
    loudness = json.loads(match.group())
    print(f"Output: {video}")
    print(f"Duration: {duration:.3f} s")
    print(f"Resolution: {vstream['width']}x{vstream['height']}")
    print(f"FPS: {vstream['r_frame_rate']}")
    print(f"Integrated loudness: {loudness['input_i']} LUFS")
    print(f"True peak: {loudness['input_tp']} dBTP")
    print(f"Contact sheet: {target}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", type=Path)
    args = parser.parse_args()
    videos = [args.video] if args.video else sorted(OUT.glob("*_9x16.mp4"))
    for video in videos:
        check_video(video)


if __name__ == "__main__":
    main()
