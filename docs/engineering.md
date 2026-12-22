# Engineering notes

**All loads here are hand estimates. Nothing has been tested.**

## Biggest unknown: will the tip work?

A simple stylus tip works by linking the screen to your hand electrically. A plastic handle breaks that link, and a glove makes it worse. Test this before any detailed design: push a tip into a plastic pen tube and try it on a phone in gloves. If it fails, run a metal core or copper foil from the tip to the grip.

## Will the holder keep hold of it? (concept A)

Two springy side leaves press into notches in the stylus. Each is treated as a simple cantilever.

| Input | Value | Basis |
|---|---|---|
| Leaf length x width x thickness | 20 x 9 x 2.2 mm | Modelled |
| Leaf lift | 0.6 mm | Modelled |
| PETG stiffness | 1600 MPa | Assumed |
| Friction | 0.3 | Assumed |
| Ramp angle | 45° | Assumed |

| Result | Value |
|---|---|
| Force per leaf, `E b t³ y / (4 L³)` | 2.9 N |
| Peak strain, `1.5 t y / L²` | 0.5 % |
| Pull to release both leaves | about 11 N |

| Load on the parked stylus | Value | Basis |
|---|---|---|
| Vibration | 3.3 N | 17 g stylus at an assumed 20 g |
| Wind at 130 km/h | 0.8 N | About 810 mm² exposed, drag factor 1.2 |

The tape area is 12.6 cm². At the 85 kPa that [3M suggests for dynamic loads](https://multimedia.3m.com/mws/media/1400379O/3m-vhb-tape-design-guide.pdf), that is about 107 N, so the catch lets go long before the tape should. 3M also says the tape reaches about 50% strength in 20 minutes, 90% in 24 hours and 100% in 72 hours at room temperature.

## Printing

- Both parts are far smaller than the MK4 bed (250 x 210 x 220 mm).
- Print the stylus flat, so the layers run round the ring and along the shank.
- Concept B is round, so it needs supports or two glued halves.
- Round or chamfer every edge.

## Rebuilding the pictures

`concepts/src/sdf.c` holds the true-scale shapes and a small renderer. `concepts/src/sheets.py` adds the text and dimensions. These are shape studies, not printable CAD files.

1. Install `gcc`, `python3` and Pillow.
2. Put `Barlow-Regular`, `Barlow-SemiBold`, `BarlowCondensed-Medium` and `BarlowCondensed-SemiBold` (`.ttf`, from [Google Fonts](https://fonts.google.com/?query=barlow)) in `concepts/fonts/`.
3. Run `concepts/all.sh`.
4. Copy the finished pictures from `concepts/out/` to `docs/images/`.

`docs/images/social-preview.png` is the picture shown when the repo link is shared. GitHub does not read it from here: upload it by hand under Settings > General > Social preview.
