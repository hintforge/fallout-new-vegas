# Nav -- Novac

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-09
**research_run:** second pass 2026-12-08 (single researcher; most gates rest on one site, GameBanshee)

**Type:** main-story zone (town)
**Linear?:** yes (with optional branches)
**Chapter:** Road to Vegas (see `architecture.md`, Chapter and Zone Mapping)

Zone ids covered: novac.town, novac.dino-dee-lite-motel, novac.dino-bite, novac.sniper-perch, novac.rangers-bungalow (Ranger Station Charlie is an edge target, id ranger-station-charlie).

## Entry

From `nipton.town` per the quest chain (edge E16 in `architecture.md`).

## Exit

To `repconn-test-site` during the quest Come Fly with Me (edge E17); to `ranger-station-charlie` (edge E18). **Type:** story-gate / optional. **Point of no return:** a missable trigger at Ranger Station Charlie (below).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests, https://www.gamebanshee.com/falloutnewvegas/locations/novac.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · missable: yes_ [Single source -- verify · class:community-wiki]

## Outgoing edges

- `(novac.town, repconn-test-site)` -- conditional, during the quest Come Fly with Me (E17).
- `(novac.town, ranger-station-charlie)` -- optional (E18); the station is attacked after the player speaks to the ranger in town, so a safe inside it is reachable only before that.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/novac.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-se.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · missable: yes · entity: caesars-legion · entity-status: unspecified_ [Single source -- verify · class:editorial-en]
> see factions/caesars-legion.md for full summary

## Entry tips (3 max)

1. The Dino Dee-lite motel front desk rents a room for 100 caps; the room has a bed and safe containers.
2. The sniper perch is entered through the Dino Bite gift shop, and the shop's back room has a "very easy" lock.
3. Check the Ranger Station Charlie safe before speaking to the ranger in town if the "average" safe inside matters to you.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/novac.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-se.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · missable: yes_ [Single source -- verify · class:editorial-en]

## Sequential gates

> **Cross-system dependency** -- see `dependencies.md` PON-004.

| # | Gate | tier |
|---|---|---|
| 1 | A man named Victor stands in town on the first visit. | progression |
| 2 | Dino Dee-lite front desk: rent a room for 100 caps; the motel room key is free once reputation with Novac is at Accepted. | none |
| 3 | Dino Bite gift shop back room: a "very easy" lock; the key can be bought during the quest Come Fly with Me. | progression |
| 4 | The sniper perch is entered through the gift shop. | none |
| 5 | Jeannie May's safe: an "easy" lock, or her Safe Key. | progression |
| 6 | The sniper Craig Boone is found in his room or on the perch; the quest One for My Baby starts only if he is caught on the perch. | progression |
| 7 | The mini-quest Midnight Ranch Attacks starts at the McBride pen near midnight. | progression |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/novac.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]
> see npcs/victor.md for full summary
> see npcs/craig-boone.md for full summary

- Victor stands in town on the first visit, the same man who later opens the way into the Strip tower.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/novac.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: victor · entity-status: friendly_ [Single source -- verify · class:editorial-en]
> see npcs/victor.md for full summary
- Craig Boone is found in his room or on the perch; the quest One for My Baby starts only if he is caught on the perch.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/novac.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · missable: yes · entity: craig-boone · entity-status: party_ [Single source -- verify · class:editorial-en]
> see npcs/craig-boone.md for full summary

## Optional branches / shortcuts

- The motel room key is free at Accepted reputation; otherwise the room costs 100 caps.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/novac.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · entity: fame-infamy · entity-status: unspecified_ [Confirmed: 2 sources, 1 language]
> see reputation/fame-infamy.md for full summary

## Common confusions

- Dino Dee-lite is the motel (rooms for rent); Dino Bite is the gift shop with the sniper perch behind it.

Save and rest: the motel room has a bed and safe containers.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/novac.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

## Sources

- https://www.gamebanshee.com/falloutnewvegas/locations/novac.php (English, 2026-12-08)
- https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing (English, 2026-12-08)
