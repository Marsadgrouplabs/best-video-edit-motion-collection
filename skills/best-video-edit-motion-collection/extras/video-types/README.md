# Video types by business category

A video type is a ready template for one kind of business or one kind of video: what to ask the client, what the video looks like beat by beat, which style and sounds fit, what to check before delivery. Open the type that matches the request, then use the editing engine and the shared extras for everything else (captions, sound, delivery).

## Types available

| Type | Folder and file | Open when |
|---|---|---|
| **Dental styles catalog (open first for any dental request)** | `dental-styles/STYLES.md` | Picking how to make a dental video: 10 styles (S1-S10), each with an Instagram example link, what an AI tool makes and what we make in the edit, plus mixes. Propose 2-3 styles with examples, then build from the file the style points to. |
| Dental treatment-journey reel (30-40 s, 9:16, real before/after + AI-illustrated steps, beat-synced, CTA card) | `dental-treatment-journey/JOURNEY.md` | "How we treated the case", crowns/veneers/implants journey, steps + before/after. Also holds 15 reference cards (`references/`) from studied Instagram reels. |

**Optional private part:** the neon renderer for before/after reels (`dental-before-after/`, used by styles S1-S3) is not in the public release. If it is installed next to these folders, `dental-styles/STYLES.md` points to it.

## Add a new category (for example a law firm, a restaurant, a gym)

1. Copy `_template/TYPE.md` to `<category>/TYPE.md` and fill it in. Add `scripts/` next to it only if the type needs code.
2. Add a row to the table above and a credit line in `NOTICE.md` (author, source, licence).
3. Keep the rules of the profession in the file: what the ad may not claim, what must be labelled, what needs the client's written consent. Say "check the local advertising rules for this profession"; do not invent legal rules.
4. A type never replaces the engine: it describes the video, the engine builds it.

## Rules for every type
- Work only from material the client supplied or that is licensed for this use (`CREDITS.md` for sounds).
- Never show real people's faces, names or case results without the client confirming consent.
- Simulations and AI-generated images are labelled as such in the delivery note.
- Record who made the type. If the author is unknown, write "author not identified" in `NOTICE.md`; never present it as our own work.
