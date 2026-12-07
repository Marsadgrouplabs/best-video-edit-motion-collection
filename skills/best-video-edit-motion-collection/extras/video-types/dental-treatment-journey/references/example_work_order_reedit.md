<!-- Example only: a real work order given to Codex for this type. Client data replaced with placeholders. Use it as a model for orders. -->

# Work order C: re-edit the crowns reel in two versions (beat-synced, new captions, morph transitions, CTA)

## Goal (the client's words, summarised)
Dental clinic crown-treatment reel, 9:16. The client asked for:
1. Do not open on healthy teeth with a wipe line revealing decay. Open directly on the decayed teeth, with the dentist starting work immediately. The overall mood is too slow: make it faster.
2. The outro has a CTA: clinic phone, address and website.
3. Two versions: **A** opens on the face shot with the damaged teeth (clip C1); **B** opens directly on the work (clip R1) and shows the 3 real patient photos at the end, as square frames (before → prepared → after), just before the outro.
4. Smooth motion transitions into the 3D computer screen (R4) and into the milling machine (R5), as if the shape transforms (no hard cut), each with fitting sound effects.
5. Captions: today the chip text spills above its teal box. Replace the caption style with a new, cleaner one where all text sits fully inside its box.
6. Calmer "transformation" music (already chosen, see below). Cut the edit on the music's beat.

## Current state
- Renderer: `edit/render.py` (472 lines: OpenCV + PIL, raw frames piped to ffmpeg, 2-pass loudnorm). Reads `edit/timeline.json` and `edit/theme.json`. Segment types: clip, photo, design, compare_wipe, end_card. Keep its working helpers (fill, zoom, screen, glow, tooth_lines, compare_wipe, make_audio, loudnorm_filter) and its output format (1080x1920, 30 fps, libx264 crf 17 yuv420p, AAC 192k, +faststart, -14 LUFS, true peak ≤ -1 dBTP).
- Known bug: in `make_overlay`, the chip text is drawn with `anchor="mt"` plus a bbox offset, so it is not vertically centred and rises above the teal box.
- Clips (8 s each, 9:16; ignore their audio): `clips/C1v2_b.mp4` (face smile with decayed teeth → retractor), `clips/v2/R1_b.mp4`, `R2_b.mp4` (decay removed tooth by tooth), `R3_a.mp4` (3D intraoral scan), `R4_b.mp4` (crowns designed on a computer screen), `R5_a.mp4` (milling machine; start 0.5 s in), `R6_a.mp4`, `R7_a.mp4` (crowns seated one by one), `clips/C6_b.mp4` (confident smile).
- Stills: `frames/F1_before_retractor.png`, `frames/F6_after_retractor.png` (the compare_wipe pair). Real photos (landscape mouth close-ups): `fixed/S1_before_fixed.png`, `fixed/S2_cleaned_fixed_v2.png`, `fixed/S3_after_fixed.png`.
- Music (new, CC-BY 3.0): `edit/assets/music_candidates/03_Inspiring_Soft_Background_22fa0d8e.mp3`, 62.1 s, **85.05 BPM**, first beat at **0.36 s** in the file. Credit: "Inspiring Soft Background" by Soundrider/Dope (Jamendo, CC BY 3.0).
- SFX in `edit/assets/`: `tick-minimal.wav`, `pop-minimal.wav`, `chime-soft.wav`, `whoosh-soft.wav` (1.88 s, peak at 0.71 s), `digital-shimmer.wav` (1.13 s, peak 0.94 s), `scan-beep.wav` (0.36 s), `mill-whir.wav` (2.11 s drill-like whir).
- Brand: teal #2BA39A, teal_dark #077770, teal_light #3BAEA3; fonts Segoe UI Bold / Segoe UI (paths in theme.json); logo `edit/assets/logo_white.png`.

## Steps
1. **CLI**: `python edit/render.py --timeline edit/timeline_A.json [--preview]`. Output name comes from the timeline's `"output"` field, written in `edit/out/`. `--preview` = 540x960 (scale every pixel value by width/1080, as today).
2. **Beat grid**: the timeline has `"bpm": 85.05`, `"music": "<path>"`, `"music_offset": 0.36` (start reading the music file at 0.36 s so a beat lands at t = 0 of the video). Each segment gives `"beats"` instead of `"dur"`. Beat length P = 60/85.05 s. Segment k must become fully visible, with its transition finished, exactly at frame `round(sum(beats of segments before k) * P * 30)`. Its transition runs in the frames just before that point and overlaps the end of the previous segment. Total length = sum(beats) * P. Music: fade in 0.3 s, fade out over the last 1.5 s. No looping needed.
3. **Clip speed**: `"speed": "fit"` means speed = (clip length − in) / segment duration, so the whole clip plays inside the segment. A number keeps its old meaning.
4. **Transitions** (field `"trans"` on the incoming segment):
   - default `"dissolve"`: 6 frames.
   - `"zoom"` (the morph): over 12 frames, push the outgoing frame from scale 1.0 to 1.6 about `zoom_center` (default (540, 980)) with a radial motion blur (average of 4 slightly different scales), while the incoming frame goes from scale 1.6 to 1.0 about the same point, also blurred, cross-faded on an eased curve, with a soft brightness lift of +12% at the midpoint. It must read as one continuous push through the teeth into the screen or machine, never a cut. Put `whoosh-soft.wav` so that its peak (0.71 s) lands on the midpoint of the transition, at gain 0.5.
   - `"flash"`: the existing 4-frame white flash.
5. **New caption style** (replaces chip + title + subtitle):
   - One rounded card (radius 28, max width 920 px, centred), fill RGBA(6, 32, 30, 0.78), with a 1 px white border at 12% opacity and a soft drop shadow (blur 24, 35% black).
   - Inside, padding 34 px left/right and 28 px top/bottom: a teal (#3BAEA3) vertical accent bar, 8 px wide, rounded, on the left, full inner height. Text column to its right, left-aligned: small label (the old chip, e.g. "STEP 3") in Segoe UI Bold 30 px, letter-spaced +2 px, colour #3BAEA3; under it the title in Segoe UI Bold 58 px, white; under it the subtitle in Segoe UI 34 px, white at 85%. Line gaps 10 px.
   - Measure every line with `font.getbbox` and place text with anchor "ls" (baseline) or by subtracting bbox[1], so ascenders and descenders stay inside the card. The card height comes from the measured text. **No glyph pixel may fall outside the card.** Add a self-test that renders each caption to an RGBA image and asserts all text pixels sit inside the card rectangle minus 8 px.
   - Position: the card's bottom edge at y = 1480 (inside the Instagram safe zone), x centred. Animation: on segment start, slide up 24 px plus fade in over 9 frames (ease-out cubic); when the caption changes or ends, fade out over 6 frames. When consecutive segments share the same caption, keep it on screen with no re-animation.
   - Keep the small white logo top-right (110 px, 85%) on all segments except the end card.
6. **Triptych segment** (`"type": "triptych"`, used only in version B): dark teal background (radial gradient #077770 → #03302D). Heading "Real patient photos" (white, bold, 54 px, y 330). Three square frames stacked vertically, each 400x400 px, centred, gap 36 px, starting at y 440. Each is a square crop of the photo, centred on the mouth (use the bounding box of the tooth mask from `tooth_lines`; fall back to the image centre), with an 8 px white border, radius 20, a soft shadow, and a label pill under or on its bottom edge: "Before", "Prepared", "After". The frames appear one per beat (beat 0, 1, 2 of the segment): scale 0.92 → 1.0 + fade over 8 frames, with `pop-minimal.wav` at gain 0.45 on each. A slow 1.00 → 1.03 zoom on the whole group over the segment.
7. **End card with CTA** (replaces the old end card): teal_dark background with a subtle radial teal_light glow. White logo 300 px at y 380. "Book your visit today" white bold 62 px at y 800. Under it, 3 rounded rows (width 860, height 104, fill white at 10%, radius 26), each with a simple white line icon drawn with PIL (phone handset, map pin, globe) and text in white 40 px:
   - "(000) 000-0000"
   - "Street address, City, ST 00000" (36 px, wrap to two lines if needed and grow the row to fit)
   - "example.com"
   The rows slide in one per beat, with `pop-minimal.wav` at 0.4 on each. `chime-soft.wav` at the end card start. Fade the whole video to black over the last 9 frames.
8. **SFX** (keep a light hand, max 15 events in total): `tick-minimal.wav` at 0.35 each time a new caption appears; whooshes from the zoom transitions; `scan-beep.wav` at 0.5 at 1.2 s into the R3 segment; `digital-shimmer.wav` at 0.45 timed so its peak lands at the end of the transition into R4; `mill-whir.wav` at 0.22 starting 0.3 s into R5, fading out over 0.5 s at the end of R5; `chime-soft.wav` on the end card. Then two-pass loudnorm to -14 LUFS, true peak -1.0.
9. **Remove** the old opening compare_wipe and the mid-video real-photo inserts (S1, S2, S3 photo segments). The old `design` and `photo` code may stay but is unused.
10. **Create** `edit/timeline_A.json` and `edit/timeline_B.json` (P = 0.7055 s):

    Version A, output `Clinic_Crowns_Journey_A_9x16.mp4`:
    | seg | beats | trans | caption (label / title / subtitle) |
    |---|---|---|---|
    | C1 `clips/C1v2_b.mp4`, speed fit | 4 | – | BEFORE / Decayed front teeth / Real patient case |
    | R1 fit | 4 | dissolve | STEP 1 / Remove the decay / Tooth by tooth |
    | R2 fit | 4 | dissolve | (same as R1) |
    | R3 fit | 4 | dissolve | STEP 2 / 3D scan / No messy impressions |
    | R4 fit | 6 | zoom | STEP 3 / Design the crowns / Shaped digitally to fit her smile |
    | R5 in 0.5, fit | 4 | zoom | STEP 4 / Mill the crowns / Precision-made ceramic |
    | R6 fit | 4 | zoom (zoom_center (540, 980)) | STEP 5 / Fit the crowns / Each one seated by hand |
    | R7 fit | 4 | dissolve | (same as R6) |
    | compare_wipe F1/F6 with BEFORE/AFTER labels | 4 | flash | none |
    | C6 `clips/C6_b.mp4`, fit | 6 | dissolve | RESULT / A confident smile again / (none) |
    | end_card CTA | 6 | dissolve | – |

    Version B, output `Clinic_Crowns_Journey_B_9x16.mp4`: the same rows **without the C1 row**, with R1's caption changed to "STEP 1 / Remove the decay / Real patient, tooth by tooth", and a triptych row (6 beats, dissolve, no caption) inserted between C6 and the end card. R1 must start on its first frame at t = 0 (no fade in from black).
11. Copy the music credit into `edit/out/CREDITS.md`.
12. Update `edit/qa.py` to accept `--video <path>` (default: both outputs) and, for each, print duration, resolution, fps, integrated LUFS and true peak, then write `edit/out/contact_sheet_<A|B>.jpg`.

## Allowed files
- `edit/render.py`, `edit/qa.py`, `edit/timeline_A.json`, `edit/timeline_B.json`, anything new in `edit/out/`.
Everything else is forbidden. Do not modify `clips/`, `frames/`, `fixed/`, `edit/assets/`, `edit/theme.json` or `edit/timeline.json`.

## Forbidden
No git push. No deleting outside the worktree. Do not read or print secrets or .env files. Do not install global tools or pip packages (numpy, opencv-python, pillow and ffmpeg are available; librosa is NOT installed). Do not change anything not listed above.

## Self-check (run before reporting)
- `python edit/render.py --timeline edit/timeline_A.json --preview && python edit/render.py --timeline edit/timeline_B.json --preview && python edit/qa.py`
- Then render both at full size: `python edit/render.py --timeline edit/timeline_A.json && python edit/render.py --timeline edit/timeline_B.json && python edit/qa.py`
- The caption self-test must pass.

## Acceptance (the reviewer verifies this, not you)
- A ≈ 50 beats (35.3 s) and B ≈ 52 beats (36.7 s); every segment start sits on a beat (±1 frame).
- B's first frame is the decayed teeth with the hand/tool at work. A's first frame is the face shot.
- Captions: every glyph is inside its card; the cards look clean and premium in the brand teal.
- The zoom transitions into R4, into R5 and back into the mouth read as one continuous move, with a whoosh on each.
- The triptych and CTA are readable, inside the safe zone (y 250–1520, x margins 70), and the phone, address and website are exactly as written above.
- Audio: -14 LUFS ±0.5, true peak ≤ -1 dBTP, calm music, no clipping.

## Report format
What you changed, both durations, LUFS and true peak for each, the caption self-test result, any doubt.
