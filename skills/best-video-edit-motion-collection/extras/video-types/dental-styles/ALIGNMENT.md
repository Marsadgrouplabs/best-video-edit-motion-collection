# Aligning before/after photos (shared step for dental styles)

Used by S1, S2, S3, S5 and S9 in `STYLES.md`, and by the journey reel. Written for Claude to follow with Python, OpenCV and numpy. The point: a before/after only convinces when both photos have the same zoom, angle and light.

## Steps
1. **Pick 2-3 landmarks** that are in both photos: the two mouth corners and the gap (or contact point) between the two upper central incisors. Mark them by eye on a zoomed crop, or detect them and check by eye. Automatic feature matching (ORB) often fails on faces and on teeth, so prefer landmarks.
2. **Similarity transform** (rotate + scale + shift, no skew) from the landmarks: `cv2.estimateAffinePartial2D`. Warp the second photo onto the first.
3. **Level the tilt on the incisal plane**: the line through the two central incisal edges (or the two canine tips). Rotate both photos so that line is horizontal, or rotate the after to match the before.
4. **Match the light on skin and lips, never on teeth**: in LAB, take a ring of skin/lip around the mouth (teeth masked out) and shift the second photo's L mean and a/b means to match the first. The teeth colour is the result being shown: do not touch it. Do not use this step to make the "after" look better.
5. **Print a report before rendering**: zoom ratio, tilt (degrees), shift (pixels), light difference (L). Aim for zoom 1.00 +/- 0.02, tilt under 0.5 degrees, shift under 4 px.
6. **Show the user an overlay check** (the two photos at 50% on top of each other, plus the midline and the incisal line) and wait for a yes.

## Real case or example
- **Real case**: nothing in this step may change the teeth. If the photos cannot be matched well enough, say so and use the closest pair rather than editing.
- **Example (illustration)**: label the video as an illustration.

Idea for the report and the "red to matched" look: see card R12 in `../dental-treatment-journey/references/`.
