# Karambit v4: build, print and test

**Status: modelled and checked in CAD. Nothing has been printed or tested yet.**

![Karambit in its holder on a fork tube](images/karambit-v4-fork.png)

The curved stylus with an open flexing ring. The body is graphite with an orange thumb tab and stripe. The holder is black, and either sticks straight to the bike or screws to a curved adapter for the fork tube.

- **Stab it in.** The holder's mouth is a funnel on all four sides, and the curve lines the stylus up.
- **New in v4: the tip is screwed in.** See [the tip](#the-tip) below.
- **Screws from the front.** A round port in the holder lets a screwdriver reach the one screw that holds the adapter.

![The funnel mouth](images/karambit-v4-funnel.png)

![Cut through the screw](images/karambit-v4-section.png)

## Parts

| Part | File | Print it | Weight if solid |
|---|---|---|---|
| Stylus | `karambit_stylus_v4` | Flat on its back, graphite | 17 g |
| Holder | `karambit_holder_v4` | Front face down, no supports, black | 19 g |
| Fork adapter | `karambit_fork_adapter_v4` | Standing on its mouth end, no supports, black | 20 g |
| Thumb tab | `karambit_tab_v4` | Top face down, in orange | 0.1 g |
| Stripe | `karambit_stripe_v4` | Flat, in orange | 0.1 g |
| Core | `karambit_core_v4` | On its flat side, any colour | 0.3 g |
| 1.6 x 4 mm screw for plastic | Buy: head up to 3.0 mm wide and 1.4 mm tall | | |
| 2.5 x 8 mm screw for plastic | Buy: head up to 5 mm wide and 2 mm tall | | |

The 3MF and STL files are already turned the right way up for the bed. Suggested settings for PETG with a 0.4 mm nozzle: 0.2 mm layers, 5 perimeters and 100% infill. The holder needs 0.2 mm layers: its screw recess is built in 0.2 mm steps so it bridges cleanly. The ring has to be solid, or its release load will change.

## The ring

The ring is open, and about 20 mm of it is thinned to 2.7 mm. That whole length bends, not one small notch, so the plastic is stretched less.

| Estimate (bending model `cad/ring_sim.c`, PETG at 1600 MPa, no friction) | Value |
|---|---|
| Pull to draw the stylus from the holder | about 8 N |
| Pull that opens the ring, straight along the stylus | about 31 N |
| Pull that opens the ring, twisted toward the gap | 6 to 11 N |
| Peak stretch in the plastic at release | about 3.5 % |

The ring hole is 32 mm, for a gloved finger measured at 26 x 30 mm. **These numbers could easily be wrong by half.** That is what the test rings are for.

## The tip

A printed core stiffens the silicone tip, and one 1.6 x 4 mm screw from the side holds it. It is the same core as in the Pilen. How it works, how to fit it and what to test first are on [the tip lock page](tip-lock.md).

![Cut through the tip lock](images/karambit-v4-tip.png)

## Test prints first

![The ring test](images/ring-test.png)

1. **The nose and three cores:** see [the tip lock](tip-lock.md#test-this-first).
2. **`karambit_test_ring_1dot`, `2dot`, `3dot`:** the real ring at 2.5, 2.7 and 2.9 mm. Hook a luggage scale through the hole, put a gloved finger in the ring and pull until it lets go. The model says about 26, 31 and 36 N pulled straight (2.6, 3.1 and 3.6 kg), and 7, 9 and 11 N twisted toward the gap.
3. Repeat each ring 20 times. Look for white marks or a ring that stays open.

## Checks done in CAD

| Check | Wanted | Result |
|---|---|---|
| Length with 8.5 mm of tip showing | 120 mm | 120.0 mm |
| Length out of the holder | At least 60 mm | 64 mm |
| Slides in along its curve, 15 positions | Touches only the catch bump | Pass, for the stylus and the 8 mm tip |
| Sketches fully defined | All | Pass |
| Rebuilds with every size in the [table of sizes](pilen.md#sizes-you-can-change) | No errors | 48 of 48 pass |
| Holder in adapter | No overlap | Pass, 0.15 mm side gap |
| Solid all the way through | Yes | Pass |
| Fits the MK4 bed (250 x 210 x 220 mm) | Yes | Largest part 113 x 41 x 10 mm |

Known limits:

- SolidCraft's own overlap check missed two real overlaps, so `cad/meshcheck.c` checks the path separately.
- A few hidden edges are still square: the ledge the nose rests on, the channel corners, the stripe groove and the underside of the slots.
- The floor inside the holder prints as a bridge 13 to 15 mm wide, and wider in the funnel. Expect it to sag a little. The gap under the stylus is only 0.3 mm, so a bad sag could make it tight. If so, raise `FitZ`.

## Sizes to confirm

The same names and ranges as the [Pilen](pilen.md#sizes-you-can-change), listed first in SolidCraft's Parameters. Still to be measured: the silicone tip (`TipDomeD`, `TipOD`, `TipOut`, `TipHole`) and the fork tube (`ForkD`).

## Fork adapter

It fits the same way as the [Pilen's](pilen.md#fit-the-adapter), with the same warning: tape it only to the fixed upper fork tube. The screwdriver goes through the round port in the front. Lay the tape on the adapter's curved face and trim round the edge.

## Rebuild it

The design is a script, `cad/gen_stylus.py`. Every size is a named parameter in SolidCraft 0.67.1.

```
cd cad
./build.sh all kv4                   # the whole design
./build.sh all kv4 "TipOD=5.6 mm"    # with a different tip
./build.sh ring_test1 rt1 "FlexT=2.5 mm"
./build.sh ring_test2 rt2 "FlexT=2.7 mm"
./build.sh ring_test3 rt3 "FlexT=2.9 mm"
python3 export.py karambit v4        # 3MF and STL
```

`sc.sh` runs SolidCraft in a sandbox. It won't start unless there is enough free memory.
