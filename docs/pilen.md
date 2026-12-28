# Pilen v5: build, print and test

**Status: the Pilen is printed and in use, with a white and orange stylus and a black holder and fork adapter. v5 is modelled and checked in CAD, but not printed yet.** The holding and release forces are still not measured.

![The printed Pilen in its holder on the fork](images/pilen-on-bike.jpg)

*The printed Pilen. The holder on this one has no slots for the orange strips.*

An arrow-shaped stylus with an open ring that flexes out of the way. It has an orange line right round the edge, and works in any colours. Some of the pictures here show an earlier graphite version. The holder either sticks straight to the bike or screws to a curved adapter for the fork tube.

![The Pilen model on a fork tube](images/pilen-fork.png)

![The parts](images/pilen-parts.png)

- **Prints without supports.** Two 45° lips hook over the stylus instead of a roof.
- **Goes in either way up,** so the ring gap suits either hand.
- **Held against the lips.** A spring tongue in the floor pushes the stylus up, to stop rattle, and clicks into a groove.
- **Stab it in.** The mouth is an open ramp with sloping sides.
- **New in v5: a [ticket clip](ticket-clip.md)** for the side of the holder, on either side.
- **New in v5: a slimmer nose.** It tapers down to the silicone tip.
- **An optional orange line on the holder.** It lines up with the stripe on the stylus, so the line runs right through. See [the orange strips](#the-orange-strips).
- **The tip is screwed in.** A printed core stiffens the silicone, and a small screw from the side holds it. See [the tip lock](tip-lock.md).

![Cuts through the stylus, holder and adapter, v4 shown](images/pilen-v4-section.png)

## What changed from v4

![The nose of v4 and v5](images/pilen-v5-nose.png)

| Part | Print it again? | Why |
|---|---|---|
| Stylus | Only for the slimmer nose | The nose tapers. The tip screw sits 3.2 mm from the nose, was 2.8 |
| Core | Yes, with the new stylus | The screw hole moved, and the pin is 0.15 mm thicker, which gave the best fit on the printed one |
| Holder | Yes, for the new stylus or the ticket clip | It has a narrower stop for the slimmer nose. It also gains screw holes, magnet pockets and a small ledge on both sides |
| Ticket clip | New | See [the ticket clip](ticket-clip.md) |
| Fork adapter, orange strips | No | The same as v4 |

**The v5 stylus needs the v5 holder.** Its nose is narrower, so in a v4 holder it would slip about 0.7 mm past the stop (calculated). A v4 stylus fits the v5 holder.

## Sizes you can change

Open the design in SolidCraft and look at the top of the **Parameters** list. The sizes to measure are marked as favourites, so they come first. Type a new value and the parts rebuild.

| Name | Now | What it is | Tested range |
|---|---|---|---|
| `TipDomeD` | 8 mm | Widest part of the silicone tip | 6 to 10 mm. Up to 9 mm nothing else changes |
| `TipOD` | 6 mm | Part of the tip inside the pen | 5 to 7 mm |
| `TipOut` | 8.5 mm | Length of tip that shows | 6 to 10 mm |
| `TipIn` | 5 mm | Length of tip held inside the pen. Measured | 4 to 7 mm |
| `TipHole` | 9 mm | Depth of the hole in the tip. **Assumed** | 6 to 12 mm |
| `CoreGrip` | 0.55 mm | How much thicker the core is than the bore. More grips tighter. Found by printing it | 0.2 to 0.8 mm |
| `TScrL`, `TScrD` | 4, 1.6 mm | Tip screw length and thread | 3 to 5, 1.6 to 2 mm |
| `THeadD`, `THeadH` | 3.4, 1.4 mm | Room for the head of the tip screw | 3 to 3.8, 1.1 to 1.7 mm |
| `NoseL` | 6 mm | Length of the taper. Longer looks slimmer, but the screw head then stands out | 5 to 8 mm |
| `LineB` | 50.5 mm | Orange line on the holder: where it ends near the mouth | 40 to 50.5 mm |
| `StripGrip` | 0.1 mm | How much wider the ribs of the strip are than the pocket. More holds tighter | 0 to 0.2 mm |
| `RingR` | 16 mm | Half the ring hole. Fits the measured 26 x 30 mm gloved finger | 14 to 17 mm |
| `FlexT` | 2.3 mm (ring N), 2.7 mm (ring K) | Thickness of the bending part of the ring. Thicker opens at a higher pull | 1.8 to 3.0 mm (N), 2.2 to 3.3 mm (K) |
| `Len` | 120 mm | Total length. Stays the same when the ring or tip changes | 120 to 125 mm |
| `ForkD` | 51 mm | Outside of the fork tube. **Reported by others, not measured** | 43 to 60 mm |
| `TapeT` | 1.1 mm | Tape thickness | 0.8 to 1.1 mm |
| `ScrewL`, `HeadD`, `HeadH` | 8, 5.6, 2.2 mm | Screw length, and the room for its head | 6 to 10, 5 to 6, 1.8 to 2.2 mm |

## The two rings

![Both rings](images/pilen-v4-rings.png)

| | N: narrow neck | K: Karambit ring |
|---|---|---|
| Neck | Short, 2.3 mm thick | Long, 2.7 mm thick |
| Opens, pulled straight along the stylus | 26 N | 30 N |
| Opens, pulled 20° toward the gap | 12 N | 15 N |
| Opens, twisted toward the gap | 6 to 11 N | 7 to 12 N |
| Most the plastic stretches | 4.0 % | 3.5 % |

- Drawing the stylus from the holder takes about 7 N, so a fairly straight pull should not open either ring.
- Prusa lists 5.1 % stretch at yield for its PETG, so both should spring back. K has more margin.
- These come from a simple bending model (`cad/ring_sim.c`), run with 26 and 30 mm fingers. It ignores friction, which will raise the real numbers. Use the test rings.

Switch rings in SolidCraft's **Configuration Table**.

## Print it

| Part | File | Lies on | Colour | Weight if solid |
|---|---|---|---|---|
| Stylus, ring N or K | `pilen_stylus_N_v5`, `pilen_stylus_K_v5` | Its back | Body colour + orange | 17 g |
| Holder | `pilen_holder_v5` | Its tape face | Black | 14 g |
| Fork adapter | `pilen_fork_adapter_v4` | Its wide end, standing up | Black | 16 g |
| Core | `pilen_core_v5` | Its flat side | Any, it is hidden | 0.3 g |
| Ticket clip | `pilen_clip_base_v5`, `pilen_clip_flap_v5` | Its side | Black, and body colour + orange | 1.6 and 3.8 g |
| Orange strips, optional | `pilen_strip_v4`, print two. Or `pilen_orange_parts_v5`: two strips and three cores in one job | Front face down | Orange | 0.1 g each |
| Tip and strip test | `pilen_tip_test_v4`: a short nose, three cores and six strips in one file | As they come | Any | 6 g |
| Test rings | `pilen_test_ring_N_v4` (1 dot), `pilen_test_ring_K_v4` (2 dots) | Back | Any | 8 g |

**Print time:** my complete set, one stylus, holder and fork adapter, took about 2.5 hours in total.

The files already lie the right way. Suggested PETG settings with a 0.4 mm nozzle: 0.2 mm layers, 5 perimeters, 100% infill, **supports off**. Add a 5 mm brim to the fork adapter, because it stands 62 mm tall.

### The orange line

PrusaSlicer pauses the print so you can swap filament. Load the body colour first, then:

1. Slice the stylus with 0.2 mm layers.
2. In the preview, drag the slider on the right to the layer marked **4.00**.
3. Right-click the **+** beside the slider and choose **Add color change (M600)**. Pick orange.
4. Drag to the layer marked **6.00** and add a second colour change, back to the body colour.
5. Slice again. The orange should fill the shallow groove round the edge.

At each pause the printer unloads the filament and asks for the next one. A colour change does this by itself. The plain **pause print** option only stops the printer, and leaves the swap to you.

The orange also shows as a thin stripe across the nose. The [cores for the tip can go in the same job](tip-lock.md#in-the-same-job-as-the-stylus).

## The orange strips

These are only for looks, and you can leave them out. The first printed Pilen has none.

![The press-fit strip and its pocket](images/pilen-v4-strip.png)

Each side wall has a straight pocket, 2.0 mm tall and 1.2 mm deep. The strip presses in without glue. It is the same part for both sides.

- The body of the strip is 0.3 mm narrower than the pocket, so it always starts.
- Eight pairs of small ribs are 0.1 mm wider than the pocket at the front, and thinner at the back. They crush as the strip goes in, and do the holding.
- The ribs start 0.4 mm behind the front face, so they don't show.

**To fit one:** put the ribbed side in first, start at one end and press along it with your thumb. Finish with a flat block of wood.

**Test the grip first.** The top edge of the pocket prints over thin air for 1.2 mm. It will sag a little, which makes the pocket tighter. The [test block](tip-lock.md#test-this-first) has the same pocket and three strips to try: 1 dot is loosest, 2 is the normal size, 3 is tightest. Put the winner in `StripGrip`: 0, 0.1 or 0.2 mm.

## Fit the adapter

You need one 2.5 x 8 mm screw for plastic, with a head up to 5 mm wide and 2 mm tall.

1. Drop the holder into the adapter. Its bevelled bottom edge centres itself in the raised rim.
2. Pass the screw through the front window into the hole near the bottom, and tighten it until snug. Too tight will strip the plastic.
3. Slide the stylus in over the screw head.

## Stick it on

**On the fork: only on the fixed upper tube.** The Vitpilen's forks are upside down, so the thin 43 mm tube at the bottom slides. Nothing may be fixed to that one.

- The 51 mm size comes from an owner's report and a clip-on size chart for the closely related KTM RC390. The tube may get wider further up. Wrap a strip of paper round it at the exact spot, measure the length and divide by 3.1416.
- 3 mm either way is fine, because the tape's foam takes up the difference.
- The ring needs space behind it. On a plain tube it sits about 13 mm off the surface, enough to hook a fingertip but not to push a gloved finger through. Mount it so the ring end reaches past the tube or clamp.
- Turn the bars fully both ways before you stick it down. Check that nothing touches, and that cables stay free.

**Straight onto the bike:** keep tape and glue away from the spring tongue under the holder. It moves down about 1 mm each time the stylus goes in.

The [tape templates](pilen-tape-template.pdf) cover both. Print them at 100%. Tape area is about 8 cm² for the holder and 14 cm² for the adapter, good for roughly 70 N and 117 N at 3M's 85 kPa guide for moving loads.

## Checks done in CAD

| Check | Wanted | Result |
|---|---|---|
| Length with 8.5 mm of tip showing | 120 mm | 120.0 mm |
| Length out of the holder | At least 60 mm | 63.5 mm |
| Surfaces that need support | None | None. The widest flat ceiling in the holder is a 3.2 mm bridge over the tip |
| Slides in, 15 positions, both styluses with an 8 mm tip | Touches only the catch bump | Pass, and so does the v4 stylus |
| Holder in adapter | No overlap | Pass, 0.15 mm side gap |
| Screw head | Clear of the stylus | Pass |
| Size changes in the table above | Rebuild without errors | 47 of 47 passed on v5 |
| Holder wall left behind the orange pocket | At least 2 mm | About 2.6 mm |
| Fits the MK4 bed (250 x 210 x 220 mm) | Yes | Largest part 112 x 39 x 10 mm |

## Rebuild it

```
cd cad
export GEN=gen_pilen.py
./build.sh all pn ring=N
./build.sh all pk ring=K
./build.sh ring_test rtn ring=N
./build.sh ring_test rtk ring=K
./build.sh tip_test tt
python3 export.py pilen v5
```
