# R7: dental CT prompt pack (PDF, 4 pages) from the account behind R4
Supplied by the user. The content belongs to its author: keep ideas, not wording.

## What it contains (structure)
1. **Image prompt A**: dark HUD infographic, 4:5. Sections in the prompt: format and background; style words; main visual (position, subject, glow colour, dimension lines); left sidebar of UI panels with names; bottom panel with a slider; toolbar icons; quality words.
2. **Image prompt B**: the same family as a poster: headline with one word in the accent colour, subtitle, main visual, labels, sidebar, ruler, rim light and depth of field.
3. **Video prompt**: image-to-video with start and end frame, 10 s, 9:16, mode Professional, creativity about 0.6. Four scenes with seconds: interface build-up (panels in one by one), active planning (scan line, slider), transformation (panels refresh, camera arcs, part morphs), final title (headline and labels draw in).
4. **Negative prompt**: garbled text, distorted letters, flickering UI, warping teeth, melting anatomy, extra teeth, panels appearing all at once, hard cut, camera shake, colour shift.
5. **Start-frame cleanup prompt**: remove panels, labels and measurements, keep only the main 3D object and the background.
6. **Tips**: split a 10 s video into two 5 s clips and join in the editor; if text warps, use text-free frames and add text later.

## Rules we keep from it
- Writing order for a still prompt: format, background, style, main visual with position, side/bottom panels, quality words.
- A video prompt lists scenes with seconds and says "staggered, one after another", "no hard cuts".
- Always add a negative prompt for teeth: "warping teeth, extra teeth, melting anatomy".
- Frames without text; text and measurements added in the edit.
- Start frame = the clean version, end frame = the full version (or the next state).
- Two short clips joined are more reliable than one long clip.

## Our stack mapping
Start/end frame video: Google Flow (same recipe, see `../JOURNEY.md` "Generate"). Image edits: Codex image generation or the chat tool. Text and numbers: `scripts/render.py` captions.
