# R1: neon-frame smile design (reel, 22.9 s, 9:16)
Source: instagram.com/reels/DezkdaptS1C · creator: a dentist's account, name not recorded.

## What it does (sampled at ~2 s steps)
| t (s) | On screen |
|---|---|
| 0-3 | Patient with a gap between the front teeth, close mouth shot inside a phone-shaped rounded frame with a green neon edge glow |
| 3-6 | Side view of the arch, then a shade/crown holder next to the mouth (lab crowns shown beside the real teeth) |
| 6.7-10.5 | Blue neon outlines trace the new tooth shapes on top of the white teeth, outline draws along the contour |
| 12.4 | Blue "scan" look with a BEFORE label, a compare moment |
| 14-18 | Hard flip between After / Before / After close-ups (cuts land on the music) |
| 20-22 | Before and after portraits side by side; the dentist's name is written letter by letter with a glow, then settles |
Background of the whole reel: a dark textured wall plus a blurred editing-timeline panel under the frame, as decoration.

## Seems to use
Video editor with masks and glow (After Effects style): rounded-rect mask with an animated stroke/glow, trim-path line draws, blue glow outlines, text animator with a per-letter reveal.

## Rebuild with our stack
- Rounded frame with glow: Pillow/OpenCV layer, `glow()` helper in `scripts/render.py` (Gaussian blur sum, screen blend).
- Outline that draws: mask edge + `tooth_lines()` then reveal top-to-bottom (style S1 in `../../dental-styles/STYLES.md`).
- Name reveal: draw one letter per N frames with an ease-out and a glow pass.
- Flip on the beat: put each flip on a beat boundary of the beat grid.

## Used / candidate
Used: blue outline colour for "after", flip on the beat for the compare. Candidate: neon frame + letter-by-letter clinic name on the end card.
Do not copy: the creator's frame design, name animation or portraits.
