# R14: veneer transformation with 3D look and shade callout (reel, 18 s, 9:16)
Source: instagram.com/reel/DfcwjWpRdgm · Mohna Suhaib (advertising creative).

## What it does
| t (s) | On screen |
|---|---|
| 0-3 | Full face, faint grid; zoom to the smile with blue up-chevrons below the lips |
| 3-5 | Side macro of the smile; teeth become a 3D-looking orange-tinted model |
| 5-8 | Dot and line callout "VITA shade: A3.5" on one tooth |
| 8-12 | Rotate to vertical on black; old teeth fly away, new veneer shells fly in and seat, black crack lines where they join |
| 12-15 | White teeth with dashed measurement lines and a glowing outline |
| 15-18 | Back to the face, after |

## Seems to use
The real before/after photos, a 3D-styled tooth frame (AI or CAD render), motion graphics for callouts, lines and pieces.

## Rebuild with our stack
- Mostly code on top of the neon reel renderer (style S1 in `../../dental-styles/STYLES.md`): vertical rotate, outlines, measurement lines.
- New in code: orange tint on "before" teeth, shade callout (real shade, for example A3.5 to B1 for whitening), chevrons, face grid, veneer pieces flying in (cut each tooth from the after mask, animate position + shadow).
- AI only if wanted: separate veneer shells on black, or a 3D-styled frame of the patient's teeth.

## Used / candidate
Candidate: style S2.
