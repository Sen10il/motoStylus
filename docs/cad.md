# Karambit v1: build, print and test

**Status: modelled and checked in CAD. Nothing has been printed or tested yet.**

![Stylus in its holder](images/karambit-v1-assembled.png)
![The parts](images/karambit-v1-parts.png)

## Parts

| Part | File | Print it | Weight if solid |
|---|---|---|---|
| Stylus | `stylus_v1` | Flat on its back | 12.9 g |
| Holder | `holder_v1` | Front face down, no supports | 13.3 g |
| Thumb tab | `tab_v1` | Top face down, in yellow | 0.1 g |
| Stripe | `stripe_v1` | Flat, in yellow | 0.1 g |
| M4 x 16 mm stud | Buy: grub screw or cut threaded rod | | |

The 3MF and STL files are already turned the right way up for the bed. Suggested settings for PETG with a 0.4 mm nozzle: 0.15 mm layers, 5 perimeters and 100% infill. The ring has to be solid, or its release load will change.

## The ring

The ring is open, and 18 mm of it is thinned to 2.6 mm. That whole length bends, not one small notch, so the plastic is stretched less.

| Estimate (hand calculation, PETG at 1600 MPa) | Value |
|---|---|
| Pull to draw the stylus from the holder | about 8 N |
| Pull that opens the ring far enough to free a 24 mm finger | about 17 N |
| Peak stretch in the plastic at release | about 2.3 % |

At a normal 8 N pull the gap opens from 14 mm to about 19 mm, so a 24 mm finger should stay in. **These numbers could easily be wrong by half.** That is what the test rings are for.

## Locking the tip

![Cut through the tip lock](images/karambit-v1-tip-lock.png)

An M4 metal stud screws into the 3.6 mm bore of the silicone tip. Its threads bite from the inside while the pocket in the nose squeezes from the outside. Nothing shows. The stud is metal, so it can also carry the touch signal: a small hole in the back lets copper tape reach it.

Three versions to compare, all on the same stud:

| Test nose | Pocket | How it holds | Try it if |
|---|---|---|---|
| **A** (1 dot) | Tip diameter | The pocket squeezes the bare silicone | First choice: no glue, tips swap easily |
| **B** (2 dots) | Tip + 0.7 mm | Wind thread tightly over the silicone on the stud, add a drop of glue, then push it in | A pulls out |
| **C** (3 dots) | Tip + 1.0 mm | Reuse about 5 mm of the original metal tube as a collar in the pocket | You want a metal rim |

To fit A: screw the stud into the tip by hand until about 5 mm is inside. Wet the silicone with soapy water, then screw the pair into the nose.

A split collet was considered and dropped. With a 6 mm tip there is only about 1.5 mm of wall left in the nose, too thin for jaws, and the slots would show.

## Test prints first

![Test pieces](images/karambit-v1-tests.png)

1. **`test_nose_A`, `B`, `C`:** fit a tip in each and pull. Pick the one that holds best.
2. **`test_ring_1dot`, `2dot`, `3dot`:** the real ring at 2.2, 2.6 and 3.0 mm. Hook a luggage scale through the hole, put a gloved finger in the ring and pull until it lets go. My estimates are about 10, 17 and 27 N (1.0, 1.7 and 2.8 kg).
3. Repeat each ring 20 times. Look for white marks or a ring that stays open.

## Checks done in CAD

| Check | Wanted | Result |
|---|---|---|
| Length with 8.5 mm of tip showing | 120 mm | 119.7 mm |
| Length out of the holder | At least 60 mm | 64 mm |
| Slides out along its curve, 13 positions | Touches only the catch bump | Pass |
| Parts overlapping when parked | None beyond light contact at the catch | Pass, 0.003 mm³ |
| Sketches fully defined | All | Pass |
| Rebuilds with tip 5 to 6.5 mm, ring bore 26 to 30 mm, flex 2.2 to 3.0 mm | No errors | Pass |
| Fits the MK4 bed (250 x 210 x 220 mm) | Yes | Largest part 113 x 38 x 9 mm |

Known limits:

- The ring bore can't go down to 25 mm without redrawing the flex section.
- A few edges are still square: the rim of the tip pocket, inside the holder mouth, the end of the leaf, the stripe groove and the holder's tape face.
- The wide floor inside the holder prints as a 12 mm bridge. Expect it to sag a little.

## Sizes to confirm

| Name in the design | Value | Basis |
|---|---|---|
| `TipID` | 3.6 mm | Measured |
| `TipIn` | 5 mm | Measured |
| `TipOD` | 6 mm | **Assumed.** Outside of the silicone tip |
| Metal tube wall | 0.4 mm | Taken from "0.4 mm". To be confirmed |
| `RingR` | 14 mm | **Assumed** from a 24 mm gloved finger |

## Rebuild it

The design is a script, `cad/gen_stylus.py`. Every size is a named parameter in SolidCraft 0.67.1.

```
cd cad
./build.sh all v1                    # the whole design
./build.sh all v1 "TipOD=5.6 mm"     # with a different tip
./build.sh nose_test nt
./build.sh ring_test1 rt1 "FlexT=2.2 mm"
./build.sh ring_test2 rt2 "FlexT=2.6 mm"
./build.sh ring_test3 rt3 "FlexT=3.0 mm"
python3 check_path.py v1.sc          # slide-out check
python3 export.py v1                 # 3MF and STL
```

`sc.sh` runs SolidCraft in a sandbox. It won't start unless there is enough free memory.
