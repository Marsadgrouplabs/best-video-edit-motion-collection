# R5: full-arch treatment journey (reel, 35 s, 9:16): the closest match to our crowns reel
Source: instagram.com/reels/DfrWUyfglBL · dentist's account, logo card at the end.

## What it does
| t (s) | On screen |
|---|---|
| 0-3 | Patient smiles with worn, discoloured teeth, holding a clear cheek retractor |
| 3-7 | Retractor in place, **the face camera never moves**; a grey 3D scan model of the upper arch floats in and settles over the mouth |
| 7-10 | Lower-arch scan model rises from below; upper arch moves up out of frame |
| 10-13 | Mouth shows prepared sites with abutments/posts in the gums |
| 13-16 | Metal bars/framework seated |
| 16 | Finished bridge placed with tweezers: white teeth in the mouth |
| 19-22 | Macro intraoral photos: before (worn, stained teeth), then after with **thin coloured outlines traced around each crown** |
| 24-25 | Black screen with a ruler-style measurement chart: lines, ticks and one tooth tinted green |
| 27-31 | Side smile close-up with a handwritten signature along the edge; before then after |
| 33.5 | Black card, gold logo, dentist's name |

## Seems to use
Real patient photo/video shot from the same position, 3D scan or CAD model exports composited over the face, macro clinical photos, line overlays drawn in an editor, signature as a PNG, logo end card.

## Rebuild with our stack (this is our backbone)
1. Same-position face frames: first frame = patient before; keep the camera fixed (review gate: show frames before any video).
2. Scan/CAD model over the mouth: image of a 3D arch on a transparent background, scale-up + ease-out, 12 frames (or an AI clip start/end frame pair).
3. Work inside the mouth: one clip per step (decay removal, prep, scan, design, mill, seat).
4. Macro before/after with traced outlines: see style S1 in `../../dental-styles/STYLES.md` and `../../dental-styles/ALIGNMENT.md`.
5. Measurement chart: dark frame, thin white lines, 5-6 ticks, one tinted tooth (candidate "design the crowns" shot).
6. End card: logo, name, phone, address, website.

## Used
The step order, the fixed camera, the tweezers seating shot, the macro before/after with outlines, the end card. We did **not** use the signature overlay or gold palette (brand colours rule).
Do not copy: the patient, the framework design, the signature, the logo.
