# Changelog

## v2.2.1

- Treatment-journey reel: four checks before building (reference parity table, ask which face to use when the photos show only the mouth, every step is a moving clip, what AI may complete) and stricter photo restoration.
- Face option A needs a real face photo of the patient with consent.

## v2.2.0

- New part **dental video styles** (`video-types-dental`, `extras/video-types/`): a catalog of 10 dental reel styles (S1-S10). Each style has an Instagram example link, what an AI tool makes and what is made in the edit, plus a chooser by inputs and by treatment, mixes of styles, and an example answer.
- The treatment-journey reel (`dental-treatment-journey/JOURNEY.md`): real before/after plus AI-illustrated steps, with a renderer, QA script and two modes (real case, example illustration).
- 15 notes on studied reels (R1-R15): ideas and structure only, each credited to its source account in `NOTICE.md`.
- The photo-alignment step (`dental-styles/ALIGNMENT.md`): landmarks, incisal-plane tilt, light match on skin only, and a printed report.
- Written by Marsad Group with Claude and Codex.

## v2.1.0

- New part **creative reel captions** (`captions-creative`, `extras/reel-captions/`), by Dr. Nardeen Saleeb (@dr.nardeen_medicalmarketing): Arabic and English captions that bend around the head, a big calligraphy word behind the head, neon, liquid glass, words painted on the wall, word boxes, UI chips and a frame counter.
- Added on top of the original: English support, Windows support (UTF-8 files, `python`, `setup_windows.py` for Arabic letter joining), and SHA-256 checks on the two first-run downloads (matting model, FriBiDi). Neither is bundled in the repo.

## v2.0.2

- Changed the `LICENSE`: the skill is free to install and use, including for client work. Copying, republishing, changing it or presenting it as your own needs written permission.

## v2.0.1

- Added a `LICENSE` file, in the repository and inside the skill folder so it travels with the zip. It covers what Marsad Labs wrote; other authors' parts keep their licenses.
- Credit for DeepFilterNet (used by `local_enhance.py`) added to `NOTICE.md`.

## v2.0.0

First public release of **Best Video Edit & Motion Collection**.

- An always-updated collection of AI video editing and motion tools; every bundled part keeps its author's credit in `NOTICE.md`.
- Works in any language: the skill replies in the user's language, and captions follow the speaker's language.
- One full editing engine: silence removal, 9:16 reels, word-synced captions, montage, 2-camera podcast, touch studio, collage, audio clean-up, generated scenes.
- 5 motion styles: HyperFrames, onetake (non-commercial), collage B-roll, hand-drawn cartoon, 43 cinematic looks.
- Sound effects: CC0 sound kit, Openverse search with a credits file, real-sfx by Clipwing (network listening page disabled, phone pack instead), earshot by Leon Lin.
- Dubbing into another language or dialect in the speaker's own voice with ElevenLabs (workflow credited to Aly Elazab).
- `COMPONENTS.md` and `components.json` list every part with what it does, size, needs and licence. Claude offers the parts and installs all, the recommended set, or only the ones you pick; `install.ps1 -Components` and `install.sh <target> <parts>` do the same from a terminal.
