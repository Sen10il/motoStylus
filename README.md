# Moto Stylus

**A stylus for using a phone map in thick motorcycle gloves. It clips to the bike, hangs off one finger, and is designed to let go of you the moment it gets in the way.**

![Four stylus concepts, each shown loose and parked in its holder](docs/images/banner.png)

These are four possible shapes for the same small object. **C, the karambit, has been chosen**, with an open ring like the one on D:

![The chosen design in its holder](docs/images/karambit-v4-fork.png)

## Why make one?

Touch screens don't notice thick gloves, and you can't take a glove off at 100 km/h. A stylus fixes that, until you're holding it and the road does something unexpected. Then you have two bad choices: drop it, or fumble for the throttle with a pen in your hand.

So this one hangs on a finger. Pull it from its holder, tap the map, and if you're caught out you just grab the throttle. The stylus stays with you, and you can put it away once things are calm.

It will be 3D printed for two Husqvarna motorcycles, a *Vitpilen* and a *Svartpilen*. Those are Swedish for "white arrow" and "black arrow".

## The important part: it has to let go

A ring around your finger is handy right up until the stylus twists and catches on something. Then it's holding your hand back at the exact moment you need the throttle. That could hurt a finger, or cost the second you needed to get the bike back under control.

So the ring is being designed to fail, on purpose and in a chosen place.

![Three steps: the ring holds a gloved finger, a thin spot bends when it snags, and the finger comes free](docs/images/release-ring.png)

- **It stays with you.** The ring keeps the stylus on your finger, so your hand can go straight back to the throttle.
- **It's never a closed loop.** The ring has a gap, so there's always a way out.
- **It goes home with a stab.** The holder has a wide funnel mouth and the curve lines the stylus up, so you can push it in without aiming and let go.
- **It gives way in a planned spot.** A thin section bends under a hard pull, opens the gap and frees your finger. Normal use shouldn't set it off.

The tricky bit is the number in the middle: strong enough that it never lets go by accident, weak enough that it always lets go in time. Finding it will take a lot of deliberate breaking. [How the safety features will be tested](docs/safety.md)

## The four shapes

| | The idea | What I like | The catch |
|---|---|---|---|
| **[A · Pilen](docs/concepts.md#a--pilen)** | A flat arrow with a yellow line round its edge | Slim, simple and strong | Closed ring |
| **[B · Halo](docs/concepts.md#b--halo)** | A round bar and a round ring | Goes back in at any angle | Bulky holder, closed ring |
| **[C · Karambit](docs/concepts.md#c--karambit)** | A curved handle in a matching sheath | The best looking, and a great holder | Closed ring, only fits one way round |
| **[D · Skelett](docs/concepts.md#d--skelett)** | An open frame with a hook for a ring | The open ring slips off if it catches | Could slip off by accident |

The design being built is the curve and holder of C with the open ring of D. The any-angle fit of B didn't make it: a curved stylus only goes in one way round.

**A is back too.** The arrow now has its own open ring, prints without any supports, and goes in either way up:

![Pilen in its holder on a fork tube](docs/images/pilen-v4-fork.png)

Both can stick straight to the bike, or screw to a curved adapter that sits on the fork tube.

**It holds your ticket too.** A small magnetic flap on the side of the Pilen's holder grips a ferry or car-park ticket, and opens with a gloved thumb. The same clip fits either side. [How the ticket clip works](docs/ticket-clip.md)

![The ticket clip: shut, first click, and folded down](docs/images/pilen-v5-clip.png)

**The tip can't wander off.** Bought styluses tend to lose theirs. Here a small printed core sits inside the rubber tip, and one tiny screw pins the tip, the core and the handle together. [How the tip lock works](docs/tip-lock.md)

![Cut through the tip lock](docs/images/tip-lock.png)

## Old ideas in a new object

Almost nothing here is new, which is half the fun.

- **Rings on handles are ancient.** Harvard has a [bronze knife with a ring at the end of its handle](https://harvardartmuseums.org/collections/object/200840) from China, made somewhere between the 13th and 8th centuries BCE.
- **The curved one borrows from a farm tool.** The [karambit](https://en.wikipedia.org/wiki/Karambit) is a small curved knife usually traced to the Minangkabau people of West Sumatra. It's thought to have started out in the fields, and many have a ring for a finger.
- **Lizards got to the breakaway part first.** Many can [shed their tail at a built-in weak point](https://pmc.ncbi.nlm.nih.gov/articles/PMC6904483/) when something grabs it. Lose a small part, keep the animal. That's exactly the bargain this ring is meant to make.

## Where it's up to

- [x] Work out what it has to do
- [x] Draw four shapes to scale
- [x] Choose a shape: C, with an open ring
- [x] Model it in CAD
- [x] Print the first Pilen
- [ ] Check that the tip still works through a plastic handle and a glove
- [ ] Print test rings and pull them until they open
- [ ] Print the ticket clip and the slimmer nose
- [ ] Try it on a parked bike, then on the road

Everything pictured is a computer drawing. **One Pilen has been printed, and none of the forces have been measured**, so please don't treat any of it as proven safety gear.

The phone stays in a fixed mount, and the stylus is only for brief taps. [New Zealand's phone rules](https://www.nzta.govt.nz/safety/driving-safely/driver-distraction/using-mobile-phones-while-driving) still apply.

## Would you have picked the same one?

I'd love to know, especially if you have a reason I haven't thought of. Tell me directly, or [leave a note here](https://github.com/Sen10il/motoStylus/issues).

---

**More detail:** [Karambit build](docs/cad.md) · [Pilen build](docs/pilen.md) · [the tip lock](docs/tip-lock.md) · [the ticket clip](docs/ticket-clip.md) · [the four concepts](docs/concepts.md) · [safety features](docs/safety.md) · [design brief](docs/brief.md) · [engineering notes](docs/engineering.md)
