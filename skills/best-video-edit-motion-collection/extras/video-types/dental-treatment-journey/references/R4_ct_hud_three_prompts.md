# R4: dark HUD infographic from three prompts (reel, 27 s, 9:16)
Source: instagram.com/reels/Dga75A0xUVc · same account supplied the prompt pack (see R7).

## What it does
| t (s) | On screen |
|---|---|
| 0-3 | Hook title "3 PROMPTS. A full implant animation." over the finished HUD video |
| 3-12 | Screen recording: prompt 1 typed in the chat tool, image generated; prompt 2 typed, image generated |
| 12-19 | Prompt 3 pasted into a video tool with the two images as start and end frame, Generate pressed |
| 19-24 | The finished animation plays: panels slide in one by one, the jaw rotates, the implant glows, headline "CT and Planning" appears |
| 24-27 | CTA card: "Comment <WORD> to get all 3 prompts", "Follow for more prompts" |
Colours: pure black, thin grey grid, translucent grey X-ray anatomy, one accent orange (#FF6A1A), thin sans labels.

## Seems to use
A chat model for two infographic stills, an image-to-video model with start and end frame for the animation, screen recordings for the "how", a plain CTA card.

## Rebuild with our stack
- Style: define one accent colour and keep everything else monochrome. For the crowns "design" shot we used a dark HUD frame with teal instead of orange (brand colour wins).
- Staggered panels: add panels one per beat in the edit, not inside the generated video (generated UI text warps).
- CTA mechanic: "Comment <WORD> to get the file" needs a person or tool to reply with the file. Offer it only if the client will run it.

## Used / candidate
Used: monochrome HUD look with one accent, and the rule "generate frames without text, add text in the edit". Candidate: a how-we-made-it reel for marketing.
