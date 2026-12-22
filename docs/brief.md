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

## Still open

1. ~~Which shape?~~ C, with an open ring
2. How wide is the gloved finger?
3. How does the tip attach, and how big is it?
4. Does the tip work through a plastic handle? See the [engineering notes](engineering.md).
5. Exactly where does the holder go on each bike?
6. What load should open the ring? See [safety](safety.md).
