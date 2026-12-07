# Dental: treatment-journey reel (real before/after + AI-illustrated steps)

**Who it is for:** a dental clinic that wants to show HOW a case was treated (decay removal, prep, 3D scan, design, milling, seating), not only before and after.
**Format:** 30-40 s, 9:16 (1080x1920, 30 fps), Instagram Reels / TikTok / Shorts.
**Open this file when:** "treatment journey", "how we made the crowns", "steps of the case", "from decay to crowns", veneers/implant/full-mouth journey with real before/after photos. For a photo-only neon reel with no steps use style S1 in `../dental-styles/STYLES.md` instead.
Not sure which style fits? Open `../dental-styles/STYLES.md` first: it lists every dental style with an Instagram example and helps you propose 2-3 options before building.
Studied references (R1-R15) are in `references/`; start with `references/README.md`.

## Ask the client (once, in one message)
1. The real photos: before, during (prepared), after. Same patient, ideally same angle.
2. Which steps happened (decay removal, scan, design, mill, seat, other) and which photos exist per step.
3. Brand: colours, logo (white version), phone, address, website, fonts. See `extras/00-reference-and-brand.md`.
4. Consent for using the patient's photos. Faces: ask whether the patient's face may appear.
5. Language of on-screen text (use the audience's language; never force one).

## Two modes (decide before anything else)
- **Real case**: real photos of a real patient. All rules below apply as written.
- **Example (illustration)**: no real photos, or a concept ad (style S7/S8). Start from a licensed/stock image or an AI image and edit it. Label the whole video "illustration / AI", make no result claim, name no patient, never mix these frames with a real case.

## Honesty rules (medical advertising: check the local advertising rules)
- The real "after" photo is never retouched to look better. Teeth that were not treated stay as they are.
- If the photos show only the mouth, do not invent a full face. If an AI face is used, crop nose-to-chin so no fake identity appears.
- AI-made steps are labelled "illustrated" in the on-screen text or caption. Real photos are labelled "real patient photos".
- No promises ("painless", "guaranteed"). No named result for a named person without consent.
- Instagram: switch on the AI-info label for posts that contain AI-generated footage.

## Pipeline (each stage ends with a review gate: show it and wait for yes)
1. **Fix the real photos** (no tooth changes): rotate, crop, colour/exposure, remove text, name and date overlays. Show them.
2. **Keyframes**: one frame per step in the same framing (any image model; we usually use Codex image generation, then a chat image tool such as ChatGPT). Write the prompt for frames without text. Check teeth against the real photos before showing. Show all frames, then STOP.
3. **Clips**: image-to-video with start frame and end frame per step (any start/end-frame model: Google Flow in our project; Kling and Higgsfield in the studied reels). Negative prompt: "warping teeth, extra teeth, melting anatomy, flicker". Clip length 4-6 s. Show clips, then STOP.
4. **Clean-up**: remove artefacts that AI added (for example white frost on a cheek retractor) with `scripts/clean_retractor.py`: a clean "plate" from the image model, then a per-frame composite that keeps gloves and tools on top.
5. **Edit**: copy `scripts/` into `<project>/edit/`, fill `theme.json` (copy of `theme.example.json`) and a timeline JSON (copy of `timeline.example.json`), run `python edit/render.py --timeline edit/timeline_B.json --preview` for a quick look, then without `--preview`.
6. **QA**: `python edit/qa.py --video <file>`; check the numbers below, give the contact sheet to the user.
7. **Publish pack**: caption, CTA, AI disclosure, music credit, hashtags (`extras/publish-pack.md`).

## Structure (beats at ~85 BPM; 1 beat = 0.7 s)
| Beat | What is on screen | Transition into it |
|---|---|---|
| 1 hook (0-3 s) | Straight on the work (decayed teeth, tool starts). No intro wipe. Offer **version A** (opens on the face) and **version B** (opens on the work); the client picks. | none |
| Step 1-2 | Remove decay (2 clips, 4 beats each) | dissolve 6 frames |
| Step 3 | 3D scan | dissolve |
| Step 4 | Design the crowns (HUD or measurement-line look, see R4/R5/R10). On a real patient draw the HUD in code over the untouched photo (style S4, code path); an AI-made HUD can move teeth, so if you use one, paste the original mouth back | zoom 12 frames + whoosh |
| Step 5 | Milling | zoom |
| Step 6 | Seating by hand (tweezers shot, R5) | zoom, then dissolve |
| Result | BEFORE/AFTER compare wipe (4 beats) then the smile | flash 4 frames |
| Real photos | Big squares one at a time (780 px), pills Before > Prepared > After, heading "Real patient photos" (version B puts this before the end card) | dissolve |
| End card | Logo, phone, address, website in large rows, brand colours | dissolve |
Cuts and transitions land on beats. A clip uses `"speed":"fit"` so it fits its segment exactly.

## Caption card (text inside a box)
Dark rounded box (rgba(6,32,30,.78), radius 28) with a thin accent bar; small label (30 px, "STEP 3"), title (58 px), subtitle (34 px); bottom edge at y=1480 so it clears the platform UI. `caption_self_test()` in `render.py` fails the build if any text leaves the box. The caption is composited **after** the transition so it stays sharp when the frame zooms or blurs.

## Sound
- Music: calm, "transformation" mood, 80-90 BPM. Pick with earshot `rank` over candidates from Openverse (`extras/sfx/openverse_sfx.py`). Keep the CC BY credit in the caption and in `CREDITS.md`.
- SFX: at most ~15 events (whoosh at the middle of each zoom, soft shimmer for the scan, whir for the mill, a beep for the scan). Made with earshot `make` or taken from Openverse. `event_plan()` in `render.py` places them from the timeline.
- Loudness about -14 LUFS, true peak below -1 dBTP (the renderer normalises; QA prints both).

## Review and work split
Claude writes the work order (`references/example_work_order_reedit.md` is a model) and reviews; Codex edits code. Codex's sandbox usually has no numpy/cv2/PIL, so Claude runs the render. Media Player locks open files: render new versions under new names (`_v2`).

## Check before delivery
- [ ] `qa.py` prints 1080x1920, 30 fps, duration in range, about -14 LUFS, true peak under -1 dBTP
- [ ] Contact sheet given to the user (saver mode) or read (full mode)
- [ ] Real "after" photo untouched; untreated teeth still untreated; AI steps labelled
- [ ] No names, dates or overlays from the source photos are visible
- [ ] Phone, address, website match the client brief
- [ ] Music credit in `CREDITS.md` and in the caption
- [ ] User confirmed the keyframes and the clips before the edit started

## Credit
Built from a dental clinic's crowns reel project (Marsad Group, Dec 2026) and the ideas in `references/` (credit lines in `NOTICE.md`). Renderer written with Codex and reviewed by Claude.
