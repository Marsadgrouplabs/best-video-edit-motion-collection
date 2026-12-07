# R10: monochrome DSD analysis HUD in two tools (tutorial reel, 28 s, 9:16, spoken Arabic)
Source: instagram.com/reel/Dc9sLarokA0 · DentaScope (dental motion design).

## What it does
| t (s) | On screen |
|---|---|
| 0-4 | Result first: patient photo, white/silver "Digital Smile Design" panels draw in around him (facial analysis, skull, smile analysis, arch, tooth library, veneer design row) |
| 4-11 | Screen recording: photo uploaded to a chat image tool; prompt asks to add only the DSD panels around the ORIGINAL photo, keep face and teeth exactly, monochrome luxury look, reel size |
| 11-21 | Video tool (start and end frame): start = original photo, end = the HUD image; prompt asks that only the graphics fade and draw in, no face/teeth/mouth/camera movement, 3 s, 1080p |
| 21-28 | The finished animation plays again |

## Seems to use
ChatGPT image editing for the end frame, Kling Video 3.0 for the start/end-frame clip.

## Rebuild with our stack
- AI path (good for examples): image model makes the HUD end frame from the photo; start/end-frame video 3-5 s; then compare the mouth with the original and paste the original mouth back if anything changed.
- Code path (use for real patients): draw the panels in code over the untouched photo, one panel per beat; real numbers (shade, widths) instead of generated text. Teeth cannot change.
- Edit: soft UI ticks for every panel, caption, CTA.

## Used / candidate
Candidate: style S4. We take the panel layout idea, not their panels or prompt text.
