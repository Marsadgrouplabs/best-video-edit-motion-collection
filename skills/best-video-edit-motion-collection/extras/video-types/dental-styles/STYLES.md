# Dental reel styles: pick, propose with an example, build

**Open this file first for any dental video request** ("what video can we make from these photos?", whitening/veneers/crowns/implants before-after, a clinic ad). It lists every dental style we can build, each with a real Instagram example, what an AI tool must make and what we make in the edit. The build details live in the files each style points to.

**Optional private part:** the neon renderer (`render_reel.py`) for S1, S2 and S3 lives in a separate part, `dental-before-after/`, that is not in the public release. If that folder is on this computer, use it. If not, build the same steps in code from the style description and the card; every other style here works without it.

Reply in the user's language and dialect. Example links are public Instagram reels (checked Dec 2026); they may disappear, so each style is also described in words. Some reels open only for logged-in viewers.

## How to propose (do this before building)
1. **Look at what the user sent** and decide the mode:
   - **Real case**: real photos of a real patient. The real "after" is never retouched; untreated teeth stay untreated; AI-made shots are labelled "illustrated".
   - **Example (illustration)**: no real photos, or a concept ad. Use a licensed/stock or AI image and edit it. Label "illustration / AI" for the whole video; no result claims, no patient name.
2. **Filter** with the two tables below (what you have, which treatment).
3. **Offer 2-3 styles** (plus one mix if it fits). For each give, in a few lines:
   - name and one line of what it looks like,
   - the example link(s),
   - steps split into: **AI tool makes** (keyframes, clips) and **we make in the edit**,
   - length, and anything extra needed from the client.
   Put the style you recommend first and say why in one line. Then wait for the pick.
4. **Build** from the files listed under the picked style. Every stage ends with a review gate (show it, wait for yes), as in `../dental-treatment-journey/JOURNEY.md`.

## Quick chooser: what do you have?
| You have | Styles that fit |
|---|---|
| Before + after close-ups only (same angle) | S1, S2, S9, S4 (code path) |
| Before + after + face photos | S1, S2, S3, S4 |
| Real photos per step / screen recordings from the CAD software | S5, S6 |
| Only a before photo | S4 (analysis, no result), S6 with AI steps; an "after" is a simulation and must be labelled |
| No photos | S7, S8 (example mode), S10 |
| Want a marketing / education post, not a case | S10, S9 (as content), S8 |

## Which treatment
| Treatment | Best styles |
|---|---|
| Whitening | S1, S2 (shade callout, for example A3.5 to B1), S9, S4 |
| Veneers / Hollywood smile | S2, S1, S3, S4, S7 |
| Crowns / bridges / full mouth | S6, S5, S3 |
| Implants | S6, S3, S10 (HUD/CT look) |
| Cleaning / scaling | S8 |
| Smile design consultation | S4, S5 |

---

## S1. Neon outline before/after (18 s)
**Looks like:** face, zoom to smile with lightning on the bite, rotate to vertical on black, red neon outline on old teeth, blue outline of new ones, compare wipe, measurement lines, back to the after face.
**Examples:** https://www.instagram.com/reels/DezkdaptS1C/ (card R1)
**AI makes:** nothing (or a simulated after, labelled, if there is no real after).
**We make:** all of it in code (outlines, lightning, rotation, wipe, measurement lines). A ready renderer is in the optional `dental-before-after/` part if installed; otherwise build it from the steps above and card R1.
**Needs:** before/after close-ups, same angle; face photos optional. **Build:** card R1 + `ALIGNMENT.md` (+ the optional `dental-before-after/REEL.md` if installed).

## S2. 3D veneer transformation with shade callout (18-20 s)
**Looks like:** face with a faint grid, chevrons point to the smile, teeth tinted, a "VITA shade" callout, rotate to vertical, old teeth fly out and veneer shells fly in, dashed measurement lines, glowing outline, back to the face.
**Examples:** https://www.instagram.com/reel/DfcwjWpRdgm/ (card R14)
**AI makes (optional):** veneer shells on black, or a 3D-styled frame of the patient's teeth.
**We make:** tint, shade callout with the real shades, chevrons, face grid, flying pieces (cut from the after mask, move + shadow), lines and outline; base renderer = the S1 renderer or your own code.
**Needs:** before/after close-ups, real shade before/after if known. **Build:** S1 + card R14 + `ALIGNMENT.md`.

## S3. Scan mode + rotating 3D arch (20 s)
**Looks like:** scan mesh on the face, teal monochrome "scan" grade, a 3D arch turning in neon rings with the problem tooth highlighted, old teeth turn to ghosts and are replaced, light streak over the new teeth, teal wipe from before to after, natural after face.
**Examples:** https://www.instagram.com/reel/Df7lRmRRkKE/ (card R15)
**AI makes:** a 3D arch render matched to the smile, and a 4-5 s turn of it (start/end frame).
**We make:** grade and wipe, mesh, rings, light streak, ghost replacement, the face hand-off.
**Needs:** before/after face + close-up. **Build:** card R15 + the S1 renderer (optional part) or your own code for the face/close-up hand-off.

## S4. DSD / AR analysis HUD reveal (3-8 s shot or a short reel)
**Looks like:** the patient photo stays still while white/silver (or brand-colour) analysis panels, facial lines, tooth outlines and measurement guides draw in around it; optional glitch into the after.
**Examples:** https://www.instagram.com/reel/Dc9sLarokA0/ (R10, shows the steps) · https://www.instagram.com/reel/DdWnHcSoXSh/ (R11, wireframe + breakdown) · https://www.instagram.com/reels/Dga75A0xUVc/ (R4, dark CT HUD)
**Two paths:**
- **Code path (real patients, default):** we draw every panel, line and number in code over the untouched photo; real numbers only. AI makes nothing.
- **AI path (examples or the look only):** AI makes the HUD end frame from the photo, then a start/end clip (3-5 s); we compare the mouth with the original and paste the original mouth back if anything moved.
**We make (both):** panel timing on the beat, UI ticks, caption, CTA.
**Needs:** one clear face or smile photo. **Build:** cards R10, R11, R4; caption box and renderer from `../dental-treatment-journey/scripts/`.

## S5. Real case documentary with measurements (40-60 s)
**Looks like:** facial lines with mm labels, mm number on every tooth, CAD screen recording cut to the beat, incisal-edge trace (before colour vs after colour), ruler with shade tabs, after face repeated side by side, doctor + patient, handwritten signature.
**Examples:** https://www.instagram.com/reel/Df2tQ10BxWf/ (R9) · https://www.instagram.com/reels/DfrWUyfglBL/ (R5, macro outlines + signature)
**AI makes:** nothing if the clinic has photos and recordings; otherwise one "3D design" illustration, labelled.
**We make:** alignment, all overlays drawn on, recording cuts, finale, signature write-on.
**Needs:** real photos (face, retracted, after), CAD screen recording if any, doctor photo, consent. **Build:** card R9; alignment from `ALIGNMENT.md`; renderer from `../dental-treatment-journey/scripts/`.

## S6. Treatment journey: real before/after + AI-illustrated steps (30-40 s)
**Looks like:** fixed camera on the patient, steps one by one (decay removal, scan, design, milling, seating with tweezers), caption box per step, compare wipe, real-photo squares, end card.
**Examples:** https://www.instagram.com/reels/DfrWUyfglBL/ (R5) · https://www.instagram.com/reels/Df5WavHSUkJ/ (R3, face fixed, 3D objects fly in)
**AI makes:** one keyframe per step, then a start/end clip per step (4-6 s).
**We make:** clean-up, edit on the beat, caption cards, sound, QA, end card.
**Needs:** real before / prepared / after photos, list of steps, brand, consent. **Build:** `../dental-treatment-journey/JOURNEY.md`: read its "Before you build: four checks" first (reference parity table, ask about the face when the photos show only the mouth, every step is a moving clip, what AI may complete). A pan/zoom slideshow of stills is not S6.

## S7. One-shot AI concept ad (15-20 s, example mode)
**Looks like:** one continuous camera move through the whole procedure (scan, shade, prep, veneers, curing light, mirror reaction).
**Examples:** https://www.instagram.com/reel/DgQbCDtNFO4/ (R13)
**AI makes:** about 7 keyframes of one consistent face, then chained start/end clips (end of clip N = start of clip N+1).
**We make:** hidden joins, speed ramps, real sounds, title, AI disclosure.
**Needs:** brand only. **Never** presented as a patient result. **Build:** card R13 + JOURNEY pipeline stages 2-5.

## S8. Satisfying procedure / ASMR (20-60 s)
**Looks like:** macro shots of a procedure (scaling, polishing) from dirty to clean, no face, sound carries it.
**Examples:** https://www.instagram.com/reel/Dfray9LHw-E/ (R8, AI, logged-in only)
**AI makes:** 6-8 start frames (or real intraoral photos) and a 4-5 s clip each.
**We make:** order, speed ramps on the payoff, real scaler/water sounds, hook text, CTA, AI label.
**Needs:** nothing (example) or real intraoral photos. **Build:** card R8.

## S9. Before/after match reveal (10-15 s)
**Looks like:** a divider slides across a before/after pair; zoom, tilt, position and light values go from red to "matched"; then the clean comparison.
**Examples:** https://www.instagram.com/reel/DgYNkstuO4U/ (R12)
**AI makes:** nothing.
**We make:** the alignment (with the report) and the reveal UI in code.
**Needs:** a before/after pair. Good as an intro to S1/S2 or as a marketing post. **Build:** `ALIGNMENT.md` + card R12.

## S10. How-we-made-it / prompt marketing (15-30 s, or a carousel)
**Looks like:** result first, then the screen recording of the steps (frames, prompt, timeline), "Comment WORD" CTA; or poster-style photo looks.
**Examples:** https://www.instagram.com/reel/DdWnHcSoXSh/ (R11 breakdown layout) · https://www.instagram.com/reels/Df74OfcNBde/ (R2 photo styles) · https://www.instagram.com/p/DfmtsIyETwS/ (R6 carousel) · R7 prompt-pack recipe (PDF, no link)
**AI makes:** whatever the showcased video needs.
**We make:** split-screen breakdown layout, screen-recording cuts, CTA card. "Comment WORD" needs someone to reply with the file; offer it only if the client will.
**Build:** cards R2, R6, R7, R11.

---

## Mixes that work
- **S9 intro + S1 or S2**: "first we match the photos", then the neon or 3D transformation.
- **S4 opening + S1**: analysis panels draw in on the before face, then the neon before/after.
- **S8 hook (2-3 s) + S6**: a satisfying cleaning shot as the hook, then the journey.
- **S3 grade as the transition inside S2**: the teal scan wipe instead of the flash.

## Example answer (whitening, before/after close-ups)
"Three ways to make this whitening case:
1. **3D transformation with shade (recommended)**: rotate, tint, 'A3.5 → B1' callout, compare. Example: https://www.instagram.com/reel/DfcwjWpRdgm/. AI: nothing needed. Edit: all of it. ~18 s.
2. **Neon before/after**: lightning, red/blue outlines, wipe. Example: https://www.instagram.com/reels/DezkdaptS1C/. AI: nothing. ~18 s.
3. **Match reveal + neon**: shows the photos being matched, then the result. Example: https://www.instagram.com/reel/DgYNkstuO4U/. ~25 s.
Do you have the shade before and after?"

## Add a new style
New study reel: write a card `R<n>_<short_name>.md` in `../dental-treatment-journey/references/` (what it does, seems to use, rebuild with our stack, used/candidate), add it to that folder's README, then add or extend a style here with its link.
