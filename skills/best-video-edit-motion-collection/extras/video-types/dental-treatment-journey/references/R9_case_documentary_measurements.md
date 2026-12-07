# R9: real full-mouth case documentary with measurement overlays (reel, 51 s, 9:16)
Source: instagram.com/reel/Df2tQ10BxWf · Dr Sadaf Fazel (exocad case, 28 zirconia crowns).

## What it does
| t (s) | On screen |
|---|---|
| 0-3 | Face photo with facial lines: midline, smile width in mm, "Repose", "Duchenne" labels |
| 3-6 | Facebow on the patient |
| 6-10 | Retracted teeth photo: yellow occlusal-plane line, mm number above every tooth (upper and lower rows) |
| 10-25 | Screen recording of the CAD software: scan, smile design over the face, digital articulator, molar tabletops |
| 25-30 | Design (green) over the scan, then over the real mouth with tooth outlines and a ruler with shade tabs |
| 30-37 | Zigzag lines trace the incisal edges: orange (before), teal (after), with mm labels |
| 37-45 | After photo, side views with a ruler/shade-tab L overlay |
| 45-51 | After face, then the face repeated 3 times side by side, then doctor with patient and a handwritten name |

## Seems to use
Real clinical photos and real software screen recordings; every line, number and ruler drawn in an editor; a signature PNG.

## Rebuild with our stack (no AI needed if the clinic has the material)
1. Clean and align the real photos (same zoom/angle; see `../../dental-styles/ALIGNMENT.md`).
2. Draw in code: facial lines, mm labels per tooth, incisal-edge trace (before colour vs after colour), ruler with shade tabs; each one "draws on" over 6-12 frames.
3. Cut the screen recording to the beat; finale with the repeated faces; signature written on letter by letter.
4. AI only if there is no screen recording: one "3D design" illustration, labelled "illustrated".

## Used / candidate
Candidate: style S5. Real-case mode. Do not copy the patient, the doctor or the signature.
