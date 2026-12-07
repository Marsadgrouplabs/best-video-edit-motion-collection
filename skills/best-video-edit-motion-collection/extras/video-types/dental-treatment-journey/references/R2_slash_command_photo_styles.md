# R2: five named photo styles from one chat tool (reel, 22.5 s, 9:16)
Source: instagram.com/reels/Df74OfcNBde.

## What it does
Screen recording of a phone chat app. A short command is typed (a style name with a slash), a reference tooth photo is attached, and a full-screen poster is revealed. Five styles in order:
1. **Smile Outline**: white tooth contours traced under the real teeth with small yellow markers at the gum line.
2. **Anatomy Map**: grey X-ray look with colour-coded teeth (blue and green) and thin labelled lines.
3. **Studio Relight**: the photo re-lit on a bright backdrop with soft coloured side lights.
4. **Macro Focus**: camera HUD corner brackets and a lens line (focal length, aperture) over an extreme close-up.
5. **Before / After**: two close-ups stacked on black, a small "same case, new layout" subtitle.
End: a grid of all six posters, then a call to action "Comment <WORD> for every style's prompt".

## Seems to use
A chat assistant with saved commands (skills) producing poster images; screen recording; cuts between typing and poster. Titles in a bold sans with a small coloured subtitle line.

## Rebuild with our stack
- The "style" idea: a set of named prompt presets per type of dental photo (outline, anatomy, relight, macro, before/after). Keep them in `prompts/` of the project, one text file each, frames **text-free**, labels added in the edit.
- Poster reveal: full-screen still + 6-frame dissolve + caption card (see `scripts/render.py`, `photo`/`design` segments).
- HUD brackets for macro: four corner L-shapes + a small mono text line, drawn with Pillow.

## Used / candidate
Candidate only (marketing posts about "what AI can do for dental photos"). The measurement-line look fed our "design the crowns" caption style.
