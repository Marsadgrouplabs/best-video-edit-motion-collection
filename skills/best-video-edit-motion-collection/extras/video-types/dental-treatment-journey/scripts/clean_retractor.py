"""Replace the frosted right retractor with a clean plate, keeping hands and tools on top.

usage:
  python clean_retractor.py clip <clip.mp4> <plate.png> <out.mp4> [--ref ref.png] [--debug dir]
  python clean_retractor.py still <image.png> <plate.png> <out.png>
The plate is a clean (clear retractor, no hands) version of the reference frame
(default: the clip's first frame) with the same framing.
"""
import argparse
import subprocess
from pathlib import Path

import cv2
import numpy as np

E = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))


def frostlike(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    return (hsv[..., 1] < 50) & (hsv[..., 2] > 165)


def retractor_region(ref, plate):
    h, w = ref.shape[:2]
    d0 = cv2.GaussianBlur(np.abs(plate.astype(np.int16) - ref).max(axis=2).astype(np.uint8), (0, 0), 3)
    near_frost = cv2.dilate(frostlike(ref).astype(np.uint8), E(round(w * .035) | 1))
    region = ((d0 > 18) & near_frost.astype(bool)).astype(np.uint8)
    region[:, : int(w * 0.52)] = 0
    region = cv2.morphologyEx(region, cv2.MORPH_CLOSE, E(round(w * .043) | 1))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(region)
    keep = np.zeros_like(region)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] > 0.004 * w * h:
            keep[lab == i] = 1
    return cv2.dilate(keep, E(round(w * .02) | 1))


def run_still(args):
    img, plate = cv2.imread(args.input), cv2.imread(args.plate)
    plate = cv2.resize(plate, img.shape[1::-1], interpolation=cv2.INTER_AREA)
    region = retractor_region(img, plate)
    a = cv2.GaussianBlur(region.astype(np.float32), (0, 0), img.shape[1] / 120)[..., None]
    cv2.imwrite(args.out, np.uint8(img * (1 - a) + plate * a))


def run_clip(args):
    cap = cv2.VideoCapture(args.input)
    fps = cap.get(cv2.CAP_PROP_FPS)
    ok, first = cap.read()
    h, w = first.shape[:2]
    plate = cv2.resize(cv2.imread(args.plate), (w, h), interpolation=cv2.INTER_AREA)
    ref = cv2.resize(cv2.imread(args.ref), (w, h)) if args.ref else first
    region = retractor_region(ref, plate)
    region_soft = cv2.GaussianBlur(region.astype(np.float32), (0, 0), 6)
    ring_idx = (cv2.dilate(region, E(41)) - region).astype(bool)
    ref_f, plate_f = ref.astype(np.float32), plate.astype(np.float32)
    debug = Path(args.debug) if args.debug else None
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}",
           "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "14",
           "-pix_fmt", "yuv420p", args.out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    frame, idx = first, 0
    while ok:
        f = frame.astype(np.float32)
        # brightness/colour drift of the clip, measured on a ring around the retractor
        offset = (f[ring_idx] - ref_f[ring_idx]).mean(axis=0) if ring_idx.any() else 0
        plate_now = np.clip(plate_f + offset, 0, 255)
        # foreground = blue gloves + non-frost things that differ from the clean plate and touch a glove
        diff = cv2.GaussianBlur(np.abs(f - plate_now).max(axis=2), (0, 0), 2)
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        glove = ((hsv[..., 0] > 95) & (hsv[..., 0] < 130) & (hsv[..., 1] > 70)).astype(np.uint8)
        g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY).astype(np.float32)
        std = np.sqrt(np.maximum(cv2.blur(g * g, (9, 9)) - cv2.blur(g, (9, 9)) ** 2, 0))
        smooth = cv2.erode((std < 5).astype(np.uint8), E(3)).astype(bool)
        # frost is speckled: a tool is smooth (metal, white scanner) and differs from the plate
        tool = ((diff > 35) & (smooth | (~frostlike(frame) & (std < 34)))).astype(np.uint8)
        tool = cv2.morphologyEx(tool, cv2.MORPH_OPEN, E(5))
        glove_d = cv2.dilate(glove, E(21))
        n2, lab2, st2, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(tool, cv2.MORPH_CLOSE, E(9)))
        held = np.zeros_like(tool)
        for i in range(1, n2):
            blob = lab2 == i
            if st2[i, cv2.CC_STAT_AREA] > 400 and glove_d[blob].any():
                held[blob] = 1
        fg = cv2.morphologyEx(held | glove, cv2.MORPH_CLOSE, E(5))
        filled = fg.copy()
        cnts, _ = cv2.findContours(fg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for c in cnts:
            cv2.drawContours(filled, [c], -1, 1 if cv2.contourArea(c) > 300 else 0, -1)
        fg = cv2.dilate(filled, E(7))
        fg_soft = cv2.GaussianBlur(fg.astype(np.float32), (0, 0), 2.5)
        a = (region_soft * (1 - fg_soft))[..., None]
        result = np.uint8(np.clip(f * (1 - a) + plate_now * a, 0, 255))
        proc.stdin.write(result.tobytes())
        if debug is not None and idx % 24 == 0:
            debug.mkdir(exist_ok=True)
            vis = result.copy()
            m = fg.astype(bool) & region.astype(bool)
            vis[m] = (vis[m] * .5 + np.array([0, 0, 255]) * .5).astype(np.uint8)
            cv2.imwrite(str(debug / f"f{idx:03d}.jpg"), np.hstack([frame, result, vis]))
        ok, frame = cap.read()
        idx += 1
    proc.stdin.close()
    proc.wait()
    print("done", args.input, idx, "frames")


p = argparse.ArgumentParser()
p.add_argument("mode", choices=["clip", "still"])
p.add_argument("input")
p.add_argument("plate")
p.add_argument("out")
p.add_argument("--ref")
p.add_argument("--debug")
a = p.parse_args()
run_clip(a) if a.mode == "clip" else run_still(a)
