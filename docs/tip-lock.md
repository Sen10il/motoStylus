# The tip lock: a printed core and one small screw

**Status: printed on the Pilen v4, where it fits well.** Pull strength and screen contact are not measured. The Karambit version is not printed yet.

![Cut through the tip lock](images/tip-lock.png)

- **The core** is a small printed pin with a shoulder. It is 4.15 mm thick in a 3.6 mm bore on the Pilen, so it stretches the silicone by about 12% and stiffens it. The Karambit still has a 4.0 mm pin. The skirt of the tip stops at the shoulder.
- **The pin reaches 3 mm past the nose,** which steadies the tip where it bends. It stops 5.5 mm short of the end, so the dome can still flatten on the screen.
- **The flat side** has two jobs. It is the key that lines up the screw hole, and it is the face the core prints on. The layers then run along the pin, which makes it much harder to snap.
- **Two shallow flats on the tail** leave room for the ceiling of the socket, which sags a little when it prints.
- **The screw** goes in from the side, 3.2 mm from the nose on the Pilen v5 and 2.8 mm on the others. It passes through the wall of the stylus and the silicone, and bites 1.4 mm into the core. The head sits below the surface, so it can't scrape the holder.

## What you need

| Item | Size |
|---|---|
| Self-tapping screw for plastic | 1.6 x 4 mm, with a head up to 3.0 mm wide and 1.4 mm tall |
| Core | The one made for your stylus: `pilen_core_v5`, `pilen_core_v4` or `karambit_core_v4` |

## Test this first

![The test block, cores and strips](images/tip-test.png)

Print `pilen_tip_test_v4.3mf`: the real nose, cut short, three cores and six strips. It is about 6 g of plastic, against 17 g for a whole stylus, and it fits both designs.

The block also has two pockets for [press-fit strips](pilen.md#the-orange-strips): the Karambit's on top, and the Pilen holder's on the side. Dots mark the grip: 1 is loosest, 3 is tightest.

| Core | Pin | Stretch of the bore |
|---|---|---|
| 1 dot | 3.8 mm | about 3% |
| 2 dots (the normal one) | 4.0 mm | about 8% |
| 3 dots | 4.2 mm | about 13% |

1. Measure the hole in your tip with a matchstick. The core assumes it is at least 9 mm deep. If it's shallower, change `TipHole`.
2. Try the tip on each core. It should need a firm push and stay on when you shake it, without splitting.
3. Use the winner by changing `CoreGrip`: 0.2, 0.4 or 0.6 mm. On the first print, 0.55 mm fitted best.
4. Slide the core into the nose. If it is too tight, change `CoreFit` from 0.3 to 0.4 mm.
5. Fit the tip as below, then pull hard on it.

## Fit the tip

1. Wet the pin with soapy water and push the tip on until it touches the shoulder.
2. Slide the core into the nose, with the flat side facing **away** from the screw hole. It only goes all the way in one way round.
3. Push a pin through the screw hole to pierce the silicone. This stops the screw winding it up.
4. Drive the screw until the head touches, then stop. The threads are in plastic and strip easily.

To change the tip, take the screw out and pull.

## Will it still work on the screen?

**This is the biggest risk, so test it before printing a whole stylus.** The earlier version had a metal stud that could carry the touch signal. A plastic core can't. Through a plastic handle and a glove, the phone may not notice the tip at all.

The new screw helps here. It is metal and it bites into the silicone, so it can act as the contact:

1. Fit the test nose and try it on the phone, with your gloves on.
2. If the phone doesn't react, run a strip of 3 mm copper foil tape along the side of the stylus to where your glove holds it. Fold the end into the screw recess and put the screw through it.
3. Try again. If it works, the foil can stay.

## Print the core

Lay it on its flat side, which is how the files are turned. Use 0.2 mm layers, 100% infill and no supports. Print three at a time, so each layer can cool.

### In the same job as the stylus

You can't hold back the cores until the orange goes in. PrusaSlicer prints every part on the plate layer by layer together, and [its colour change does not work with printing parts one by one](https://help.prusa3d.com/article/color-change_1687).

You don't need to, because the core is hidden once the stylus is together:

1. Add the core to the same plate as the stylus, right-click it and set three copies.
2. Set the colour changes for the [orange line](pilen.md#the-orange-line) as usual.
3. The pin is 3.4 mm tall lying down, so it finishes in the body colour before the first change. Only the top of the tail comes out orange.

For cores that are orange all through, print them as a separate small job while the orange is loaded.

## Checks done in CAD

| Check | Wanted | Result |
|---|---|---|
| Core seated in the nose | No overlap | Pass, both designs |
| Core slides out of the nose | Touches nothing | Pass |
| Screw fitted, stylus slides into its holder, 15 positions | Touches only the catch bump | Pass, both designs |
| Screw head | Below the surface | Pass, with a 1.4 mm tall head |
| Bending stress in the pin, 10 N sideways on the dome | Below about 45 MPa | About 25 MPa, calculated without any help from the nose |
| Core prints without supports | Yes | Pass |

## Sizes you can change

They are in the [table of sizes](pilen.md#sizes-you-can-change), and listed first in SolidCraft's Parameters.
