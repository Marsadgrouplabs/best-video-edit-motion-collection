# R12: before/after photo matching tool, shown as content (reel, 15 s, 9:16)
Source: instagram.com/reel/DgYNkstuO4U · Dr. Karim Elshikh (dentography). Promotes a free Claude skill ("Comment MATCH").

## What it does
Claude Code is asked `/before-after-match` with two photos. A UI shows a moving divider between before and after, a red "NOT MATCHED" badge and four values: zoom x1.22, tilt -3.5 deg, position 65 px, light -0.5 EV. The values are fixed one by one until "MATCHED" (x1.00, 0.0 deg, 0 px, 0.0 EV), "locked on the midline, the incisal plane and the gum line". End: account card and "Comment MATCH".

## Seems to use
A Claude skill that aligns two photos on dental landmarks and matches exposure, plus a recorded UI.

## Rebuild with our stack
- Our alignment (similarity transform from 2-3 landmarks) already covers zoom/tilt/position. Add: tilt from the incisal plane, exposure/colour match on the skin, and a printed report (zoom, tilt, shift, light) before rendering. See `../../dental-styles/ALIGNMENT.md`.
- Content idea: "why your before/after does not convince" with the divider sliding across a mismatched pair, then the matched pair.

## Used / candidate
Used: the alignment-report rule. Candidate: style S9. We do not copy their skill or UI.
