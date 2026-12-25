# Nav -- Old World Blues (add-on)

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-24
**research_run:** 2026-12-09 (one researcher; the Fallout wiki family counts as one publication and SegmentNext adds a second for some rows; the German page was read truncated)

**Type:** paid add-on, a walled region (Big MT) entered from the base-game map
**Linear?:** no (three research sites and a hub, any order, then a finale)
**Chapter:** late-game content for a new player

Zone ids covered: the base node `mojave-drive-in` (entry) and the `old-world-blues.*` places below. Entry and exit edges are OWB-E01, OWB-E02a and OWB-E02b in `architecture.md`. Navigation only: quest solutions, puzzles and enemy strategy are named, never solved here.

## Entry

- Start: at the Mojave Drive-in (south-west of Nipton) a mysterious broadcast plays; stand at the crashed satellite between 11 pm and 3 am to start the quest "Midnight Science Fiction Feature!".
_source: https://segmentnext.com/fallout-new-vegas/dlc-guide, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues_ [Confirmed: 2 sources, 1 language]
- Recommended level: 15 and up (an in-game warning, per the Fandom page and SegmentNext). Some enemies challenge a level 30 or higher courier, and the add-on's enemies scale.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues_ [Confirmed: 2 sources, 1 language]
- Gear is not stripped and the carried-equipment limit stays off. The German page says you wake in a patient gown but with your full equipment.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/de/wiki/Old_World_Blues_(Add-On), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:old-world-blues_ [Confirmed: 2 sources, 1 language]
- Companions are not allowed; one temporary companion, the cyberdog Roxie, can be created. The German page claims an exception "via NCR emergency radio" that the English page does not mention; the German page was fetched truncated (read only as far as its challenges heading), so the conflict is kept open with both values rather than settled.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/de/wiki/Old_World_Blues_(Add-On) 2026-12-09 · capture: browser_fetch · confidence: low · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues · entity: roxie · entity-status: party_ [Contradicted across sources -- see notes]
> see npcs/roxie.md for full summary

## Exit, return and what you keep

> **Cross-system dependency** -- see `dependencies.md` DEP-015.

- You cannot return to the Mojave until the main quest is done (the barrier challenge is named "Outer Space").
_source: https://segmentnext.com/fallout-new-vegas/dlc-guide, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues_ [Confirmed: 2 sources, 1 language]
- After completion you can return through the add-on's teleporter item (the Big Mountain Transportalponder!), but not in combat and not with an active companion.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:old-world-blues_ [Confirmed: 2 sources, 1 language]
- The teleporter does not work inside the Sierra Madre, the Divide or Zion (SegmentNext's list of the other add-on places).
_source: https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:editorial-en]
- It also does not work in Freeside, Camp McCarran or the Strip (the Fandom page adds these city places).
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:community-wiki]
- Nor does it work in the Fort.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:old-world-blues · entity: caesars-legion · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see factions/caesars-legion.md for full summary
- Side quests stay open after completion. SegmentNext says the add-on has no true point of no return; one ending slide set depends on how many locations you explored (see `endings/dlc_endings.md`). Hardcore: the sleep meter stays at zero unless you sleep.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:old-world-blues_ [Confirmed: 2 sources, 1 language]

## Quest order

> **Cross-system dependency** -- see `dependencies.md` SEQ-007.

Main chain, then the research-site quests. The order of the three X quests is not stated as forced.

| Order | Quest | Note | tier |
|---|---|---|---|
| 1 | Midnight Science Fiction Feature! | starts at the Mojave Drive-in | dlc:old-world-blues |
| 2 | Welcome to the Big Empty | start of Big MT; the add-on's first perks and rewards | dlc:old-world-blues |
| 3 | X-2: Strange Transmissions! | | dlc:old-world-blues |
| 4 | X-8: High School Horror! | | dlc:old-world-blues |
| 5 | X-13: Attack of the Infiltrator! | | dlc:old-world-blues |
| 6 | Old World Blues | the final quest | late-game |
| side | A Brain's Best Friend (Borous); Coming Out of Her Shell (Dala); On the Same Wavelength (Doctor 8); What's in a Name? (Doctor 0) | one per Think Tank doctor | dlc:old-world-blues |
| side | Sonic Emitter Upgrade; Project X-13; X-8 Data Retrieval Test; Picking Your Brains; When Visitors Attack!; He Came... And Went | | dlc:old-world-blues |
| side | All My Friends Have Off Switches; Field Research; Influencing People | the three Sink quests | dlc:old-world-blues |

_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/de/wiki/Old_World_Blues_(Add-On) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:community-wiki]

- Four Think Tank doctors can speak up for you at the end (O, 8, Borous, Dala), and the game counts them: with one or two Klein silences them, with three or more he meets a mutiny. So three of the four are enough. SegmentNext adds that the Think Tank can also be talked down (Speech 75, or high Medicine or Science) or fought.
_source: Data/OldWorldBlues.esm (installed game files), https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:datamining]

## Zones

| Zone id | Place | Reached from | tier |
|---|---|---|---|
| mojave-drive-in | base-game drive-in south-west of Nipton, with the crashed satellite | the wasteland | progression |
| old-world-blues.sink | the Sink: player housing with the Auto-Doc | the satellite, one way | dlc:old-world-blues |
| old-world-blues.think-tank | the Think Tank, the add-on's main building | the Sink | dlc:old-world-blues |
| old-world-blues.higgs-village | Higgs Village | Big MT | dlc:old-world-blues |
| old-world-blues.research-sites | the X and Y and Z sites (X-2, X-8, X-12, X-13, X-17, X-22, X-66, Y-0, Y-17, Z-9, Z-14, Z-38, Z-43), Little Yangtze, Cuckoo's Nest, the signal hills transmitter, the magnetohydraulics complex, tunnels | Big MT | dlc:old-world-blues |
| old-world-blues.forbidden-zone | the dome area at the end | Big MT | late-game |
| old-world-blues.elijahs-watch | the hideout of a character from Dead Money | Big MT | story |

_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:community-wiki]

Big MT lists 36 named places on the Fandom page (the challenge table counts 35 locations; the two counts may measure different things). The ids are proposed ids, not names from a page.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:old-world-blues_ [Contradicted across sources -- see notes]

## Sequential gates

| # | Gate | tier |
|---|---|---|
| 1 | The Drive-in satellite, then the Sink (Welcome to the Big Empty), then the Think Tank. | dlc:old-world-blues |
| 2 | The X-2 array, the X-8 research center and the X-13 research facility, in any order. | dlc:old-world-blues |
| 3 | The Forbidden Zone dome (the main quest), the dome's inhabitant, the brain choice, the Think Tank finale, then the Transportalponder home. | story |
| 4 | Optional: the Sink upgrade quests, Higgs Village, Little Yangtze, Cuckoo's Nest and other sites. | dlc:old-world-blues |
| 5 | A pylon fence around Big MT blocks leaving until the main quest is done. | dlc:old-world-blues |
| 6 | Dome inhabitant: Repair 75, Science 50 or Speech 65 gets him to listen; taking down the force field needs the Sonic Emitter Upgrade quest. | story |
| 7 | Sink upgrades come from personality and appliance holotapes; the ten personality holotapes are listed in `items/collectibles.md`, the upgrade holotapes were not read. | dlc:old-world-blues |

_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:old-world-blues_ [Confirmed: 2 sources, 1 language]

Soft-lock: none stated in the pages read.

## Support (rest, save, fast travel)

> **Cross-system dependency** -- see `dependencies.md` DEP-013.

- The Sink is player housing with an Auto-Doc that heals, removes rads and addiction, repairs limbs, changes traits once, sells implants and does hair; the German page adds workbench and reloading features. The fast-travel nodes inside Big MT are its map markers, and the Transportalponder links back to the Mojave Drive-in; it can also fire from Higgs Village outside the houses. No first save location is stated.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/de/wiki/Old_World_Blues_(Add-On) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:community-wiki]

## Entry tips (3 max)

1. The satellite starts the add-on only between 11 pm and 3 am; the add-on cannot be left until its main quest is done, so be ready before you start.
2. Companions cannot come; plan to leave them at home, and expect to use the Sink as your base.
3. Visit as many places as you can: one ending slide set counts locations explored.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:old-world-blues_ [Confirmed: 2 sources, 1 language]

## Pointers

Perks, traits and implants: `items/abilities_dlc.md`. Gear and uniques: `items/dlc_gear.md`. Endings: `endings/dlc_endings.md`.
