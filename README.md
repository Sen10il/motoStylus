# Moto Stylus

**A 3D-printed stylus for tapping a phone map with thick motorcycle gloves on.** It hangs off one finger, so your hand is still free for the controls, and it clicks into a holder on the bike. If it snags, the ring is designed to let go.

![A gloved finger gets no response from a phone screen, then the stylus scrolls, opens the music player and skips a track](docs/images/video-in-use.webp)

*The glove gets no response. The stylus scrolls, taps and skips a track.*

**I made it while I was busy with something else.** I connected Claude, an AI agent, to SolidCraft, an open-source CAD program, and sent it a brief. It did the CAD while I got on with other things. I made the decisions, and edited the models by hand. The stylus is now printed, and in use on my bike.

![From idea to product: a form study, the model open in SolidCraft, and the printed stylus on the bike](docs/images/idea-to-bike.jpg)

| 24 | 4.4 hours | 2.5 hours | 1 |
|:---:|:---:|:---:|:---:|
| messages from me | of Claude working by itself | on the printer | complete set printed, now in use |

<sub>Messages and Claude's hours are counted from the chat log, from first idea to print-ready design. The print time is approximate, and isn't counted as design time. My own edits are extra.</sub>

## On the bike

| Pull it out | Put it away | Grab the controls |
|---|---|---|
| <img src="docs/images/video-pull-out.webp" width="260" alt="A gloved finger hooks the ring and pulls the stylus out of its holder"> | <img src="docs/images/video-put-away.webp" width="260" alt="A gloved hand slides the stylus back into its holder"> | <img src="docs/images/video-controls.webp" width="260" alt="With the stylus still on the finger, the gloved hand closes round the throttle"> |
| One gloved finger through the ring, and it comes free | The wide mouth guides it back in, without careful aiming | The stylus stays on my finger, and my hand still closes round the throttle |

Filmed with the bike parked.

## What it gave me was time

I sent a brief or a correction, did something else, and came back to a model I could open, check and change.

The design took about half a day of work, spread over two days. For most of it, Claude was working and I was busy elsewhere. Then the printer did the same: about 2.5 hours, without me.

## AI-assisted, human in the loop

Claude worked directly in SolidCraft, with SolidCraft's own commands. Every model is a normal parametric design with a full history: change a size and it rebuilds.

It wasn't hands-off. I made the decisions, and **I made manual edits to the models myself**. Once I had the real tip, for example, I made its core 0.15 mm thicker for a better grip. That's now the standard size.

| What Claude did | What I did |
|---|---|
| Drew the shape studies to scale | Set the brief, and measured my glove and the tip |
| Built the parts in SolidCraft | Chose the shapes, and sketched ideas on paper |
| Checked clashes, overhangs and size changes | Found the mistakes the checks missed |
| Simulated the ring, and wrote the guides | Edited the models, then printed and fitted the parts |

**Want to print one?** It's PETG with no supports. [Print guide](docs/pilen.md#print-it)

## Why make one?

Touch screens don't notice thick gloves, and you can't take a glove off at 100 km/h. A stylus fixes that, until the road does something unexpected and you need that hand back.

![A gloved hand tries the phone screen, then scrolls and taps it with the stylus](docs/images/video-gloves.webp)

*The longer clip: first with the glove, then with the stylus.*

So this one hangs on a finger. Pull it from its holder, tap the map, and if you're caught out, just grab the throttle. Put the stylus away once things are calm.

It's made for two Husqvarna motorcycles, a *Vitpilen* and a *Svartpilen*. Those are Swedish for "white arrow" and "black arrow".

## The important part: it has to let go

A ring around your finger is handy right up until the stylus twists and catches on something. Then it's holding your hand back at the exact moment you need the throttle. That could hurt a finger, or cost the second you needed to get the bike back under control.

So the ring is designed to give way, on purpose and in a chosen place.

![Three steps: the ring holds a gloved finger, a thin spot bends when it snags, and the finger comes free](docs/images/release-ring.png)

- **It stays with you.** The ring keeps the stylus on your finger, so your hand can go straight back to the throttle.
- **It's never a closed loop.** The ring has a gap, so there's always a way out.
- **It goes home with a stab.** The holder has a wide funnel mouth and the curve lines the stylus up, so you can push it in without aiming and let go.
- **It gives way in a planned spot.** A thin section bends under a hard pull, opens the gap and frees your finger. Normal use shouldn't set it off.

The tricky bit is the number in the middle: strong enough that it never lets go by accident, weak enough that it always lets go in time. Finding it will take a lot of deliberate breaking. [How the safety features will be tested](docs/safety.md)

## The four shapes

![Four stylus concepts, each shown loose and parked in its holder](docs/images/banner.png)

These were the starting point: four possible shapes for the same small object.

| | The idea | What I like | The catch |
|---|---|---|---|
| **[A · Pilen](docs/concepts.md#a--pilen)** | A flat arrow with a yellow line round its edge | Slim, simple and strong | Closed ring |
| **[B · Halo](docs/concepts.md#b--halo)** | A round bar and a round ring | Goes back in at any angle | Bulky holder, closed ring |
| **[C · Karambit](docs/concepts.md#c--karambit)** | A curved handle in a matching sheath | The best looking, and a great holder | Closed ring, only fits one way round |
| **[D · Skelett](docs/concepts.md#d--skelett)** | An open frame with a hook for a ring | The open ring slips off if it catches | Could slip off by accident |

C came first in CAD: its own curve and holder, with the open ring of D. The any-angle fit of B didn't make it, because a curved stylus only goes in one way round.

![The Karambit in its holder](docs/images/karambit-v4-fork.png)

**Then A came back, and it's the one I printed.** The arrow now has its own open ring, prints without any supports, and goes in either way up.

Both designs can stick straight to the bike, or screw to a curved adapter that sits on the fork tube.

**The tip can't wander off.** Bought styluses tend to lose theirs. Here a small printed core sits inside the rubber tip, and one tiny screw pins the tip, the core and the handle together. [How the tip lock works](docs/tip-lock.md)

![Cut through the tip lock](docs/images/tip-lock.png)

## Old ideas in a new object

Almost nothing here is new, which is half the fun.

- **Rings on handles are ancient.** Harvard has a [bronze knife with a ring at the end of its handle](https://harvardartmuseums.org/collections/object/200840) from China, made somewhere between the 13th and 8th centuries BCE.
- **The curved one borrows from a farm tool.** The [karambit](https://en.wikipedia.org/wiki/Karambit) is a small curved knife usually traced to the Minangkabau people of West Sumatra. It's thought to have started out in the fields, and many have a ring for a finger.
- **Lizards got to the breakaway part first.** Many can [shed their tail at a built-in weak point](https://pmc.ncbi.nlm.nih.gov/articles/PMC6904483/) when something grabs it. Lose a small part, keep the animal. That's exactly the bargain this ring is meant to make.

## Road map

**Done**

- [x] Work out what it has to do, and draw four shapes to scale
- [x] Model the Karambit and the Pilen in SolidCraft
- [x] Print the Pilen, tune the fit of the tip, and use it on the bike

**Designed, next to print**

- [ ] **Magnetic ticket holder** for ferry and car-park tickets. It opens with one gloved hand, and the same part fits either side. [How the ticket holder works](docs/ticket-clip.md)
- [ ] **Slimmer nose** that tapers down to the tip

![The ticket holder: shut, first click, and folded down](docs/images/pilen-v5-clip.png)

**Then test on the bike**

- [ ] Tune the click and the ticket spring for thin receipt paper
- [ ] Try tickets with a magnetic stripe
- [ ] Measure the force that opens the finger ring. [How the safety features will be tested](docs/safety.md)

**Later**

- [ ] A ticket holder that prints in one piece, hinge and springs included
- [ ] The same ticket holder for the Karambit
- [ ] More add-ons for the same mount

The force that opens the ring is calculated, not measured yet, so please don't treat it as proven safety gear.

The phone stays in a fixed mount, and the stylus is only for brief taps. [New Zealand's phone rules](https://www.nzta.govt.nz/safety/driving-safely/driver-distraction/using-mobile-phones-while-driving) still apply.

## Would you have picked the same one?

I'd love to know, especially if you have a reason I haven't thought of. Tell me directly, or [leave a note here](https://github.com/Sen10il/motoStylus/issues).

---

**More detail:** [Karambit build](docs/cad.md) · [Pilen build](docs/pilen.md) · [the tip lock](docs/tip-lock.md) · [the ticket clip](docs/ticket-clip.md) · [the four concepts](docs/concepts.md) · [safety features](docs/safety.md) · [design brief](docs/brief.md) · [engineering notes](docs/engineering.md)
