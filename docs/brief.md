# Design brief

## What it must do

- Work a phone touch screen in motorcycle gloves
- Have a finger ring at the top
- Be 120 mm long in total, with at least 60 mm out of the holder
- Click into the holder with a spring detent built into both parts
- Stay put in heavy vibration and wind
- Mount beside the instrument cluster with 3M VHB tape or silicone sealant
- Fit two bikes: a first-generation Vitpilen 401 and a third-generation Svartpilen 401
- Print in PETG on a Prusa MK4
- Hold the tip securely. The bought styluses this replaces tend to lose theirs
- Look like a finished product, not a hack

## Decisions so far

"Claude" is the AI assistant that drew the concepts. Its choices are flagged so they can be challenged.

| Date | Decision | By |
|---|---|---|
| 2026-12-22 | The requirements above | Scotty |
| 2026-12-22 | Open ring with a planned weak spot, so it can't trap a finger | Scotty |
| 2026-12-22 | Like the look and holder of C, and the any-angle fit of B. No final shape chosen | Scotty |
| 2026-12-22 | 64 mm out and 56 mm in the holder | Claude (flagged) |
| 2026-12-22 | 28 mm ring hole and 6 mm tip, both assumed | Claude (flagged) |
| 2026-12-22 | Build C (karambit) with the open, compliant ring | Scotty |
| 2026-12-22 | Tip bore 3.6 mm, held 5 mm deep, both measured | Scotty |
| 2026-12-22 | Tip lock: M4 metal stud inside, pocket squeeze outside. Thread-wrapped and metal-tube versions as test pieces | Claude (flagged) |
| 2026-12-22 | Flex section 2.6 mm thick and 18 mm long, sized to open at about twice the pull needed to draw the stylus | Claude (flagged) |
| 2026-12-22 | Holder prints face down without supports, so the yellow tab and stripe are separate parts | Claude (flagged) |
| 2026-12-22 | Holder entry must be tapered: stab it in and let go | Scotty |
| 2026-12-22 | No knife edge on the spring leaf. Round the edges | Scotty |
| 2026-12-23 | Second design: Pilen with the open flexing ring, in a narrow-neck version and a Karambit-ring version | Scotty |
| 2026-12-23 | Holder black. Stylus body not white. Accent to match the bike: the yellow from the concept sheets | Scotty |
| 2026-12-23 | As little support as possible, and none inside the holder | Scotty |
| 2026-12-23 | Open front with 45° lips and a spring tongue in the floor, so nothing needs support | Claude (flagged) |
| 2026-12-23 | Accent line made by two filament changes, not a glued part | Claude (flagged) |
| 2026-12-23 | Graphite body with an orange split line, made by swapping filament at a pause in the print | Scotty |
| 2026-12-23 | Gloved finger measured: 26 mm wide, 30 mm tall. Ring hole grows from 28 to 32 mm | Scotty (size), Claude (flagged) for the hole |
| 2026-12-23 | Tip steps out to 8 mm, from memory. Must be easy to change | Scotty |
| 2026-12-23 | Fork tube adapter on both holders, held by one 2.5 x 8 mm screw from the holder side, fixed with VHB tape | Scotty |
| 2026-12-23 | Bevelled edge and raised rim to locate the adapter, instead of pegs | Scotty (idea), Claude (flagged) for the details |
| 2026-12-23 | Fork tube drawn at 51 mm, from second-hand reports | Claude (flagged) |
| 2026-12-23 | Tip lock redesigned: a separate printed core with a shoulder stretches and stiffens the silicone, and a 1.6 x 4 mm self-tapping screw from the side holds it. Replaces the M4 stud | Scotty |
| 2026-12-23 | One flat along the core as key and print face, 4.0 mm pin in the 3.6 mm bore, pin reaching 3 mm past the nose, screw 2.8 mm from the nose | Claude (flagged) |
| 2026-12-23 | The hole in the tip taken as 9 mm deep, not measured | Claude (flagged) |
| 2026-12-23 | Orange line on both sides of the Pilen holder, level with the stripe on the stylus, picked from six studies | Scotty |
| 2026-12-23 | The strips press in without glue | Scotty |
| 2026-12-23 | Grip by small tapered crush ribs, 0.1 mm wider than the pocket | Claude (flagged) |
| 2026-12-25 | Core pin 0.15 mm thicker, found by printing it | Scotty |
| 2026-12-25 | A magnetic ticket clip on the side of the holder, hinged at the bottom, with a 45° finger tab | Scotty |
| 2026-12-25 | First click at 35°, easy to reach, then a stiffer soft stop. No hard stop | Scotty |
| 2026-12-25 | One clip that a person can move from side to side | Scotty |
| 2026-12-25 | Ticket spring that jogs in and ramps out, very weak, because tickets are receipt paper | Scotty |
| 2026-12-25 | Slimmer nose, tapered toward the tip | Scotty |
| 2026-12-25 | Hinge pin is a 2.5 x 8 mm screw. The 3 x 20 mm dowel is longer than the clip is wide | Claude (flagged) |
| 2026-12-25 | The shoulder for the ticket is a ledge on the holder, so the clip stays the same on both sides | Claude (flagged) |
| 2026-12-25 | Magnets 6 x 3 mm, one in the flap and one in the holder wall | Claude (flagged) |
| 2026-12-27 | Printed with a white and orange stylus, a black holder and a black fork adapter. No orange strips on the holder | Scotty |
| 2026-12-27 | The Pilen is a finished, usable product. The ticket holder and its extras are the road map | Scotty |

## Still open

1. ~~Which shape?~~ C, with an open ring
2. ~~How wide is the gloved finger?~~ 26 x 30 mm
3. ~~How big is the tip?~~ The sizes in v4 fit the real one
4. Does the tip work through a plastic handle? See the [engineering notes](engineering.md).
5. Exactly where does the holder go on each bike?
6. What load should open the ring? See [safety](safety.md).
