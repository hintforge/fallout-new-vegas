# Nav -- Primm

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-09
**research_run:** second pass 2026-12-08 (single researcher; most gates rest on one site, GameBanshee)

**Type:** main-story zone (town)
**Linear?:** yes (with optional branches)
**Chapter:** Road to Vegas (see `architecture.md`, Chapter and Zone Mapping)

Zone ids covered: primm.town, primm.vikki-and-vance-casino, primm.bison-steve-hotel, primm.nash-residence.

## Entry

From `goodsprings.town` via edge E11 in `architecture.md`.

## Exit

To `mojave-outpost` via Primm Pass (edge E13); to `nipton.town` per the quest chain (edge E15); back to `goodsprings.town` (edge E12). **Type:** story-gate / optional. **Point of no return:** none stated.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-sw.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

## Outgoing edges

- `(primm.town, goodsprings.town)` -- optional, bidirectional (E12).
- `(primm.town, mojave-outpost)` -- optional, through Primm Pass; a blind foe waits in the pass (E13).
- `(primm.town, nipton.town)` -- story-gate, per the quest chain (E15).

## Entry tips (3 max)

1. On the first visit the town is held by escapees from a nearby prison and the residents are sheltering in the Vikki and Vance Casino; plan the visit around that.
2. The Bison Steve Hotel has an elevator that needs Repair 35, a stairwell, and debris piles that can be climbed between upper floors.
3. A bed is available in the sheriff's office (shared with two corpses) and in the Nash residence once its family has moved back.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/primm.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

## Sequential gates

> **Cross-system dependency** -- see `dependencies.md` DEP-007: winning past a casino's chip threshold bans the player from that casino's gambling.

> **Cross-system dependency** -- see `dependencies.md` DEP-016.

| # | Gate | tier |
|---|---|---|
| 1 | On arrival the town is held by escapees from the NCR Correctional Facility and the residents are inside the Vikki and Vance Casino. | progression |
| 2 | After the quest My Kind of Town, the Nash family moves to their house and the residents go home; later an ambush by NCR deserters happens in the casino, and the casino reopens a few days after. | progression |
| 3 | Bison Steve Hotel: main entrance, side entrance and stairwell door; the elevator needs Repair 35. | none |
| 4 | A locked door in the hotel opens with a "hard" lock or by hacking an "easy" terminal; inside, the Bison Steve Maintenance Key opens an "easy" maintenance door shortcut. | none |
| 5 | Debris piles let the player climb between the upper floors. | none |
| 6 | The upper-room gun cabinet ("average" lock) opens with a Worn Key dropped by a convict. | progression |
| 7 | Gift shop: a "hard" floor safe behind the counter holds the unique revolver Lucky (Lockpick 75); sources disagree on whether this safe is in the gift shop or in the casino cashier area. | none |
| 8 | Casino gambling uses the Vikki and Vance chips; a player who has won 2,500 chips is banned. | none |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/primm.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

- Lucky's floor safe: the Bison Steve gift shop is named by GameBanshee, the Fallout wiki, a Steam Community guide and a speedrun route; the Vikki and Vance cashier safe is named by StrategyWiki, the official guide transcript and (read in the first research pass) Game8. Both values are kept (see `items/weapons.md`).
_source: https://www.gamebanshee.com/falloutnewvegas/locations/primm.php, https://fallout.fandom.com/wiki/Lucky_(Fallout:_New_Vegas), https://steamcommunity.com/sharedfiles/filedetails/?id=200499325, https://www.speedrun.com/fallout_nv/guides/40hhg, https://strategywiki.org/wiki/Fallout:_New_Vegas/Unique_Weapons 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: easter-egg · spoiler: none_ [Contradicted across sources -- see notes]
- The casino ban at 2,500 chips is also an achievement progress item (see `achievements.md`, The Courier Who Broke the Bank).
_source: https://www.gamebanshee.com/falloutnewvegas/locations/primm.php, https://strategywiki.org/wiki/Fallout:_New_Vegas/Gambling 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: the-courier-who-broke-the-bank · achievement-hidden: unknown · trigger_type: collection · missable: yes_ [Confirmed: 2 sources, 1 language]
- After the quest My Kind of Town, the town's population and the casino's opening change; the ambush in the casino comes later.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/primm.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · missable: yes_ [Single source -- verify · class:editorial-en]
- Convicts hold the dining hall and the convict leader drops an Incinerator.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/primm.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

## Optional branches / shortcuts

- Elevator versus stairs in the hotel: the elevator needs Repair 35; the stairwell door and the debris piles reach the same floors.

## Common confusions

- Vikki and Vance Casino and Bison Steve Hotel are two buildings; a floor safe is claimed in each by different sources (see the contradicted claim above).

Point of no return: none stated. Save and rest: the sheriff's office bed (two corpses beside it) and the Nash residence bed.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/primm.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

## Sources

- https://www.gamebanshee.com/falloutnewvegas/locations/primm.php (English, 2026-12-08)
- https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-sw.php (English, 2026-12-08)
- https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://fallout.fandom.com/wiki/Lucky_(Fallout:_New_Vegas), https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests (English, 2026-12-08)
- https://strategywiki.org/wiki/Fallout:_New_Vegas/Gambling, https://strategywiki.org/wiki/Fallout:_New_Vegas/Unique_Weapons (English, 2026-12-08)
