# R3: face stays still, 3D objects enter the mouth (reel, 28.9 s, 9:16)
Source: instagram.com/reels/Df5WavHSUkJ · a dental clinic (logo card at the end).

## What it does
| t (s) | On screen |
|---|---|
| 0-3 | Close portrait, cheek retractor, a large 3D dental handpiece sweeps in from the foreground and fills the frame |
| 3-6 | Tight crop on the open mouth, the instrument works inside the mouth |
| 6-8 | Three 3D implants float down into the mouth area |
| 8-10 | A pink 3D denture arch is carried into place with an instrument |
| 11-13 | Reveal: big smile, then a profile view |
| 15-18 | Anatomy interludes: face with muscles, then a skull with teeth and bone (render style) |
| 20-26 | Laughing portraits, then two portraits side by side, then the two hugging/pointing |
| 27.7 | Logo card on dark green |

## Seems to use
A real patient shoot plus 3D renders composited over the footage (tracked to the face), image-to-video for the anatomy shots, smooth push-ins, a final logo card.

## Rebuild with our stack
- Face still + object overlay: keep the camera fixed, generate the object as a transparent PNG or short clip, composite with `alpha_composite`, add a 12-frame scale-up with ease-out.
- Anatomy interlude: image model for the render, image-to-video for a slow rotation, 2-3 s long.
- Finale: side-by-side before/after on one frame, hold 2 s.

## Used / candidate
Used: fixed camera on the face with tools entering (the scan and milling clips). Candidate: anatomy interlude for educational reels.
Do not copy: the patient, the 3D models, the logo.
