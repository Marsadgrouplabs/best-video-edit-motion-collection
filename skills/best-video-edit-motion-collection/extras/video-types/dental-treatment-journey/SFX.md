# SFX files the renderer expects (put them in `<project>/edit/assets/`)
Not shipped (audio is made per job). Make each with earshot `make` (`mcp__earshot__make`) or take a free one from Openverse (`extras/sfx/openverse_sfx.py`), and credit it in `CREDITS.md` if the licence needs it.

| File | Where it plays | Made with |
|---|---|---|
| whoosh-soft.wav | middle of every `"trans":"zoom"` | earshot make: soft whoosh, about 0.7 s |
| tick-minimal.wav | when a new caption appears | earshot make: minimal UI tick |
| scan-beep.wav | scan step (segment with `"src":"R3"`) | earshot make: scanner beep |
| digital-shimmer.wav | design step (`"src":"R4"`) | earshot make: digital shimmer |
| mill-whir.wav | milling step (`"src":"R5"`), faded at the end | earshot make: small mill whir |
| pop-minimal.wav | triptych photos and end-card rows | earshot make: soft pop |
| chime-soft.wav | start of the end card | earshot make: soft chime |

The names `R3/R4/R5` in `src` are defaults from our project. For other jobs add per-segment events in the timeline instead:
`"sfx":[{"name":"my-sound.wav","at":0.5,"gain":0.4}]`. Keep the total at 15 events or fewer.
