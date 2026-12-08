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

## Before you build: four checks (stop and ask the user if any one fails)
Added after a case where only two intraoral photos were sent and the first cut came out as a slideshow (still photos with pan and zoom, no face, nothing moving), which is NOT this style.

### Check 1. Reference parity table (do this first, show it to the user)
Open the card of the reference the user picked (for S6: `references/R5_full_arch_3d_scan_journey.md`, also `R3_face_fixed_3d_objects_in.md`) and read its "What it does" table. Write a short table with one row per element of the reference and, next to each, **will do** or **will skip + why**. The elements of the S6 reference are:
| Element | Default |
|---|---|
| Patient face, camera fixed, never moves | will do (see Check 2 if there is no face photo) |
| 3D scan / CAD model of the arch floats in and settles over the mouth | will do |
| One moving clip per step (tool works inside the mouth; start frame + end frame) | will do (see Check 3) |
| Macro before/after with thin outlines traced around the teeth | will do when a same-angle pair exists |
| Ruler / measurement chart | optional |
| End card with logo, phone, address, website | will do |
Every "skip" needs the user's yes **before** building. Never decide a skip yourself to save time, credits or effort.

### Check 2. Mouth-only photos (no face): ask, do not skip the face and do not decide alone
If the photos show only the mouth, teeth or one jaw, stop and ask **one** question in the user's language: the reference has a patient face, so which face do we use?
- **A. The real patient's face.** Only if the clinic sends a real face photo of that patient and has consent for it. The real mouth photo is placed on that face **unchanged**; the AI may only blend the edges or extend the background. Without a real face photo this option is not available: a face the AI draws around a mouth photo is not the patient's face (that is option B).
- **B. An imagined person's face** (AI-made, nobody real). Use it when there is no consent or the patient declines. The real mouth photo still goes in unchanged. The video says "illustrated" for the AI parts, names no patient and claims no result for a person.
- **C. No face at all** (mouth only). Allowed only if the user says so, as a conscious change from the reference.
In A and B the teeth/jaw are never redrawn: keep the real pixels, and compare the final frame with the source (edge overlay) before showing it. After the answer, continue with the pipeline below with that face (keyframes are made on the face, then clips).

### Check 3. Motion: every step must move
Each treatment step is a **moving clip** (image-to-video with start frame and end frame, stage 3 below) showing the tool or object working. Pan, zoom or a still photo is **not** a step. If no video tool is available or credits are missing, say exactly which step lacks a clip and ask the user how to proceed (wait, other tool, or accept stills for that step). Do not replace clips with code motion on your own and do not tell the user that video "is not necessary".
- Intraoral-only cases (lower arch, tongue-side wire, scaling): keep the same logic, with the tool entering and working (scaler, polishing cup) and a scan/model overlay where it fits.

### Check 4. Minimum inputs and what the AI completes
Needed from the client: at least one real "before" and one real "after" of the same teeth. Everything else may be completed by AI **if labelled "illustrated"**: the face (Check 2), the in-between step frames and clips, 3D scan/model overlays. Real photos stay real (restored for quality only, see stage 1) and are shown as "Real patient photos". Say in one message which parts will be AI before generating anything.

## Honesty rules (medical advertising: check the local advertising rules)
- The real "after" photo is never retouched to look better. Teeth that were not treated stay as they are.
- If the photos show only the mouth, do not decide about the face yourself: ask using Check 2. An AI face is used only after that answer, is labelled "illustrated", and can be cropped nose-to-chin if the client wants no full identity on screen.
- Photo restoration (stage 1) is quality only: use strict "restoration, not redrawing" instructions (same edges, no invented texture, no gloss), keep the soft photographic look, and measure edge match with the source. If it looks AI-made, redo with stricter text before showing.
- AI-made steps are labelled "illustrated" in the on-screen text or caption. Real photos are labelled "real patient photos".
- No promises ("painless", "guaranteed"). No named result for a named person without consent.
- Instagram: switch on the AI-info label for posts that contain AI-generated footage.

## Pipeline (each stage ends with a review gate: show it and wait for yes)
1. **Fix the real photos** (no tooth changes): rotate, crop, colour/exposure, remove text, name and date overlays. Show them.
2. **Keyframes**: one frame per step in the same framing (any image model; we usually use Codex image generation, then a chat image tool such as ChatGPT). Write the prompt for frames without text. Check teeth against the real photos before showing. Show all frames, then STOP.
3. **Clips** (required, see Check 3; never replace with pan/zoom): image-to-video with start frame and end frame per step (any start/end-frame model: Google Flow in our project; Kling and Higgsfield in the studied reels). Negative prompt: "warping teeth, extra teeth, melting anatomy, flicker". Clip length 4-6 s. Show clips, then STOP.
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
