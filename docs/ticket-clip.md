# The ticket clip

**Status: modelled and checked in CAD. Not printed or tested yet.** It fits the Pilen v5 holder.

![Shut, first click, and folded right down](images/pilen-v5-clip.png)

A small magnetic clip on the side of the holder, for ferry and car-park tickets. Work it with a gloved thumb: pull the tab toward you and down.

- **One clip fits everywhere.** Turn it over to move it from the left side of the holder to the right. It also fits with the tab at the other end, for a holder that hangs ring down.
- **It clicks open.** The first click is at 35° and takes almost no force. After that it gets stiffer, then folds right down. There is no hard stop to break.
- **It holds the paper first, then clamps it.** A weak spring keeps the ticket in place for the few seconds until you flick the flap shut. Then two magnets take over.
- **The ticket lines up by itself.** Rest its edge on the small ledge along the holder wall, on the side nearest the fork.
- **No supports.** Both parts print lying on their side.

![The same clip in four places](images/pilen-v5-clip-swap.png)

## How it works

![Cut through the clip](images/pilen-v5-clip-section.png)

- **The cam** is part of the flap. It has two hollows: one for shut and one for the first click. Behind the second hollow is a hump, which is the soft stop.
- **The click spring** is a strip in the base that rides on the cam.
- **The ticket spring** runs straight, jogs in to touch the paper, then ramps out so the ticket slides under it.
- **The hinge pin** is a screw. A 3 x 20 mm dowel is longer than the clip is wide (12.8 mm).
- **The orange line** on the flap covers the slot in the holder. The holder has screw holes at the bottom of that slot, so an orange strip can hide the ones you don't use.

## What you need

![The parts of the clip](images/pilen-v5-clip-parts.png)

| Item | Quantity | Size |
|---|---|---|
| Neodymium disc magnet | 2 | 6 mm across, 3 mm thick |
| Self-tapping screw for plastic | 2 | 2.5 x 8 mm, with a head up to 5 mm wide and 2 mm tall. The same screw as the fork adapter |
| `pilen_clip_base_v5` | 1 | 1.6 g, black |
| `pilen_clip_flap_v5` | 1 | 3.8 g, the colour of your stylus with an orange line |
| `pilen_holder_v5` | 1 | The v4 holder has no holes for the clip |

## Print it

The files already lie the right way. Use 0.2 mm layers, 5 perimeters, 100% infill and no supports.

For the orange line on the flap, add two colour changes in PrusaSlicer: orange at the layer marked **5.60**, and back to the main colour at **7.60**. Print the base on its own plate, or the changes will show on it too.

## Put it together

1. Push one magnet into the flap from underneath, with a drop of superglue. It sits just below the surface.
2. Let the second magnet snap onto the first, with a piece of paper between them. **Mark the face you can see.** That face must point at the stylus.
3. Glue the second magnet into the pocket inside the holder, at the end where the tab will be. Push it out against the wall.
4. Before the glue sets, check that the flap pulls toward the holder.
5. Slide the flap onto the base. Drive the hinge screw in from the flap's side until the wobble goes, then back it off a little so the flap turns freely.
6. If you fitted orange strips, pull out the one on the side where the clip goes. The ridge under the base sits in that slot.
7. Fold the flap right down, and drive the other screw through the base into the holder.

**To swap sides:** take out the one mounting screw, turn the clip over, and screw it on the other side. The holder needs a magnet there too, with the same face pointing in. If you use the orange strips, put one in the empty slot.

## Use it

- Slide the ticket under the ramp, with its edge on the ledge. Then flick the flap shut.
- About 60 mm of ticket fits along the stylus before it reaches the ring. The other way it can be any size.
- **Magnetic stripes:** put the edge without the stripe on the ledge. Keep the stripe more than 10 mm from the magnet (estimated).

## Sizes you can change

| Name | Now | What it does | Tested range |
|---|---|---|---|
| `DetA` | 35° | Angle of the first click | 20 to 40° |
| `ClickT` | 2.0 mm | Click spring. Thicker clicks harder | 1.6 to 2.4 mm |
| `GripP` | 0.35 mm | How far the ticket spring presses in | 0 to 0.6 mm |
| `GripT` | 0.7 mm | Ticket spring thickness | 0.5 to 0.9 mm |
| `KTabL` | 11 mm | Length of the finger tab | 8 to 14 mm |
| `MagD`, `MagT` | 6, 3 mm | Magnet size | 5 to 8, 2 to 3 mm |

"Tested" means the design rebuilds without errors. It says nothing about how a print will feel.

## Expected forces

These are calculated, not measured. They assume N42 magnets and PETG with a stiffness of 1600 MPa.

| | Force |
|---|---|
| Magnets, pulling straight apart through the skin | About 5 N |
| At the tab, to pull the magnets apart | About 4 N |
| At the tab, to reach the first click | About 0.3 N |
| At the tab, to push past the soft stop | About 1.6 N |
| Ticket spring on the paper | About 0.25 N, the weight of 25 g |

**What to watch for:** the magnets let go at a higher force than the soft stop. If the flap jumps straight past the first click, make `ClickT` 2.4 mm. That raises the soft stop to about 2.7 N.

## Checks done in CAD

| Check | Wanted | Result |
|---|---|---|
| Flap turned from 0 to 180°, left and right, tab at the ring end | Touches only the click spring | Pass |
| The same with the tab at the closed end | Touches only the click spring | Pass to 150°. Folded right back, it touches a parked stylus |
| Stylus slides in and out with the screw and magnet fitted, 15 positions | Touches only the catch bump | Pass |
| Surfaces that need support | None | None. The widest bridge is 5.5 mm, over the hinge screw's head |
| Most the click spring stretches | Below 5.1%, where PETG yields | 2.7%, calculated |

Not rounded: the edges of the ticket spring and the underside of the base. They are thin, or lie flat on the wall.
