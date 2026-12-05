# Creative reel captions: words around and behind the speaker (Arabic and English)

Part of Best Video Edit & Motion Collection. Original tool: **arabic-reel-captions by Dr. Nardeen Saleeb**
(@dr.nardeen_medicalmarketing). Windows support, English support and the model checksum were added here.
The original instructions are kept in `ORIGINAL-SKILL.md.txt`.

Turns a vertical video of one person talking into a reel whose words interact with the speaker: a phrase bending
around the head, a big key word standing behind the head, neon, liquid glass, words painted on the wall, highlighted
word boxes, UI chips and a warm cinematic grade. Every word blurs in, rises and settles; key words pop with a glow.

**When to use it:** the user wants eye-catching or trending-reel captions, "words behind my head", "words around me",
«كابشن ملفت», «كلام ورا راسي», «كلام بيلف حواليا». For normal word-synced captions, silence cutting and the rest
of the edit, use the engine first, then run this on the finished cut (or on one scene of it).

All paths below are relative to this folder (`extras/reel-captions/`). `S` = `extras/reel-captions/scripts`.
Windows: `python`, paths with `C:/…`. Mac/Linux: `python3`.

## Languages
- **Arabic and English both work**, and can be mixed in one reel. Direction is detected per word or phrase.
- Arabic needs Pillow with **raqm** (letter joining). English does not.
- English key word in a `hero`: when the font is left as `callig`, it switches to the elegant italic (`latin_it`)
  automatically. You can also set `"font": "sans_xb"` for a bold modern look.
- Fonts cover both scripts: Alexandria (sans), Aref Ruqaa (Arabic calligraphy), Amiri Bold Italic (English italic),
  Reem Kufi (neon).

## What you need from the user
1. The video: vertical (9:16), one person talking, with some empty wall above or beside the head.
2. The exact words spoken. If they can't give them, transcribe with the engine's Whisper step and ask them to confirm.
3. Optional: which words matter most. If they don't say, pick them (the punchline, the brand, numbers, the call to action).

For a video made of several scenes, run every step per scene and join the results at the end (`ffmpeg -f concat`).

## Setup (once per computer)
```
python -m pip install onnxruntime opencv-python-headless pillow soundfile numpy
python -c "from PIL import features; print('raqm', features.check('raqm'))"
```
- `raqm True` → ready for Arabic.
- `raqm False` on **Windows** → Arabic needs FriBiDi (a 150 KB library that orders right-to-left text, LGPL-2.1).
  Tell the user in one line, then run `python $S/setup_windows.py`: it downloads the official MSYS2 package
  `mingw-w64-ucrt-x86_64-fribidi` 1.0.18, checks both SHA-256 values and puts `libfribidi-0.dll` in
  `extras/reel-captions/bin/`. Nothing is installed in Windows itself; `capfx2.py` finds it there. English works without it.
- `raqm False` on Mac: `brew install fribidi`. Linux: `apt-get install -y libraqm0 libfribidi0`.
- ffmpeg must be on PATH (the engine's `00_setup.sh` checks it).
- The matting model (Robust Video Matting, 15 MB) lives in `models/`. If it is not there yet, `matte.py` downloads it
  once from the official GitHub release and uses it **only if its SHA-256 matches** the pinned value.

## Steps
1. **Cut out the speaker** (only used to put words *behind* them, never to replace the background):
   `python $S/matte.py in.mp4 matte.mp4` (about 4 frames a second at 1080p on CPU).
2. **Time the words**: `python $S/timing.py in.mp4 "<exact line>" words.json` prints every word with its time.
   Check the times against the speech pauses; fix by hand if a word is clearly early or late. If the engine already
   made word-level Whisper timings for this clip, use those instead: they are more accurate.
3. **Write `plan.json`** (format below; full example in `examples/plan_example.json`). Pick each style from what the
   word *means*.
4. **Preview**: `python $S/render.py --video in.mp4 --matte matte.mp4 --plan plan.json --preview 0.6,1.8,3.2`
   writes `preview_<t>.jpg`. Check every event (in saver token mode, hand the previews to the user instead).
5. **Render**: same command with `--out captioned.mp4`. The original sound is kept.
6. **Check** a contact sheet (`ffmpeg -i captioned.mp4 -vf "fps=4,scale=270:-1,tile=8x4" sheet.jpg`), run the
   collection's text QA (`extras/review-and-arabic-qa.md`), then deliver.

## plan.json
```json
{"grade": true, "face": [540, 620],
 "events": [
  {"style": "hero", "text": "استنى", "t0": 0.44, "t1": 1.75, "x": 540, "y": 1340, "size": 260},
  {"style": "arc", "which": "top", "cx": 540, "cy": 620, "rx": 470, "ry": 520, "size": 130, "t1": 2.4,
   "words": [{"w": "came", "t": 1.3}, {"w": "from", "t": 1.5}, {"w": "where?", "t": 1.7}]},
  {"style": "line", "x": 540, "y": 1270, "size": 95, "t1": 3.6,
   "words": [{"w": "every", "t": 2.5}, {"w": "time", "t": 2.7, "box": "red"}, {"w": "I", "t": 2.9}, {"w": "move", "t": 3.0}]},
  {"style": "hero", "text": "بتتغير", "t0": 3.25, "t1": 4.2, "x": 540, "y": 1490, "size": 330}
 ]}
```
`grade`: warm cinematic look with a soft spotlight on `face` (x, y of the face centre). Set `"grade": false` when the
brand or the collection rule says no colour grading of the person's footage (the collection's default is **no
grading**: ask the user before turning it on). Positions are pixels of a 1080x1920 video.

| style | looks like | fields | best for |
|---|---|---|---|
| `line` | small words that blur in one by one | `words` [{w, t, font?, fill?, size?, box?, glow?}], `t1`, `x`, `y`, `size` | most of the sentence |
| `hero` | one big key word that pops with a glow | `text`, `t0`, `t1`, `x`, `y`, `size`, `fill` (creamgrad/goldgrad), `font`, `behind` | the key word |
| `hero` + `"behind": true` | the big word stands on the wall and the head covers part of it | same | "behind my head", a word that should feel huge |
| `arc` | the phrase bends around the head; `top` passes behind the head, `bottom` in front under the chin | `which`, `cx`, `cy`, `rx`, `ry`, `words`, `t1`, `size`, `off0`/`off1` (slide in px) | questions, "around", "everywhere" |
| `neon` | neon tube sign that flickers on, behind the speaker | `text`, `t0`, `t1`, `x`, `y`, `size`, `colour` | light, shine, a brand name |
| `glass` | liquid-glass letters that refract the room, behind the speaker | `text`, `t0`, `t1`, `x`, `y`, `size` | one strong short word |
| `wall` | lines painted on the wall in perspective, behind the speaker | `lines` [{w, t, font?, fill?, size?}], `t1`, `x`, `y`, `size`, `tilt`, `fill` | a remark on an empty wall |
| `chips` | UI pills that pop in one after another | `items` [{text, x, y, t, bg?, fg?, rot?}], `t1` | lists of options |
| `counter` | editor-style "frame 0081 / 1305" pill | `t0`, `t1`, `x`, `y` | talking about editing frame by frame |

Word options: `font` = sans / sans_xb / sans_md / callig / latin_it, `fill` = white / cream / gold / creamgrad /
goldgrad / ink / [r,g,b], `box` = red / blue / yellow (word on a coloured box). On a dark wall use a light `fill` for
`wall` (default `ink` is dark brown, made for light walls).

## Rules (check every preview)
- **Never over the face** (eyes, nose, mouth). Put text above the head, on the wall beside it, or on the chest.
- **Big and readable**: on a 1080-wide video use 85–100 px for small words, 250–330 px for the key word, 110–160 px
  for arcs. Every phrase stays until the next phrase starts in the same spot, never less than 1 s; key words 1.2 s+.
- **One big effect at a time**, at most two things on screen.
- **Hook in the first second**: a `hero` or an `arc` on the first words.
- **Safe zone**: keep text between 6% and 85% of the height and away from the right-edge buttons (the engine's
  `08_safe_check.js` can check the final video).
- Copy the spoken words exactly (the collection rule: never invent words). No tashkeel. English words stay in English.
- Behind / neon / glass / wall need empty wall behind the text; if the wall there is busy, move the text.
- Use 5–7 different styles in a 20–30 s reel and change style every 2–4 seconds.

## Credits and licences
- Tool and design: **Dr. Nardeen Saleeb** (@dr.nardeen_medicalmarketing), arabic-reel-captions. No licence was
  declared. Always credit her when this part is shared or published.
- Fonts: Alexandria, Aref Ruqaa, Amiri, Reem Kufi — SIL Open Font License (`fonts/OFL-LICENSES.txt`).
- Matting: Robust Video Matting by Peter Lin et al. (GPL-3.0), github.com/PeterL1n/RobustVideoMatting, release v1.0.0.
- FriBiDi (if added to `bin/`): LGPL-2.1, from the MSYS2 project.
