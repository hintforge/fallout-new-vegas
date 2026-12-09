# Nav -- Nellis Air Force Base

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-09
**research_run:** second pass 2026-12-08 (single researcher; the gates rest on one site, GameBanshee, with the Fallout wiki for keys)

**Type:** main-story zone (faction base, optional)
**Linear?:** yes (with optional branches)
**Chapter:** Strip and beyond (see `architecture.md`, Chapter and Zone Mapping)

Zone ids covered: nellis-afb.gate, nellis-afb.interior, nellis-afb.boomer-museum, nellis-afb.pearls-barracks, nellis-afb.schoolhouse, nellis-afb.generator-building, nellis-afb.train-tunnel (an approach). A separate area outside the gate holds the approach tips seller.

## Entry

By foot through the destroyed town and the canyon to the gate, or through a train tunnel (E25). Artillery fire stops at the gate and does not hit the player by the perimeter fence (edge E05).
_source: https://www.gamebanshee.com/falloutnewvegas/locations/nellisairforcebase.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: boomers · entity-status: unspecified_ [Confirmed: 2 sources, 1 language]
> see factions/boomers.md for full summary

## Exit

A single wasteland exit is listed for the hangars and the array. **Point of no return:** none stated; killing the residents or failing the artillery run is not described.

## Outgoing edges

- `(nellis-afb.gate, nellis-afb.interior)` -- conditional, one-way, artillery on approach, then the front gate (E05).
- `(nellis-afb.train-tunnel, nellis-afb.interior)` -- optional, two "very hard" locks, ghouls and traps; the tunnel is not shown on the world map (E25).

## Entry tips (3 max)

1. A man past Fields' Shack sells approach tips for 300 caps (200 with Barter 40); a refund is paid if you do not use them.
2. Approach A hugs the canyon's western wall to the fence; approach B is the train tunnel between a shack and the Brotherhood safehouse.
3. The schoolhouse holds six skill magazines on or in a "very easy" desk.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/nellisairforcebase.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

## Sequential gates

> **Cross-system dependency** -- see `dependencies.md` DEP-008.

> **Cross-system dependency** -- see `dependencies.md` DEP-009.

| # | Gate | tier |
|---|---|---|
| 1 | Approach tips seller: 300 caps (200 with Barter 40); refunds double. | progression |
| 2 | Approach A: hug the western wall of the canyon to the fence. | progression |
| 3 | Approach B: the train tunnel between Raul's Shack and the Brotherhood safehouse; two "very hard" locks, ghouls and traps. | progression |
| 4 | Front gate: the Master-at-Arms sends you to Mother Pearl, who grants permission to move around the base and gives the quest Volare!. | progression |
| 5 | Pearl's barracks filing cabinet holds Colonel Blackwell's Key (opens the Vault 34 armory gun case) and an Inventory Transfer Order. | progression |
| 6 | The generator building needs the Nellis Generator Key from the Master-at-Arms (quest Ant Misbehavin'). | progression |
| 7 | Schoolhouse: six skill magazines in or on a "very easy" desk. | progression |
| 8 | Hangars and array: a single wasteland exit is listed. | progression |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/nellisairforcebase.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: boomers · entity-status: unspecified_ [Single source -- verify · class:editorial-en]
> see factions/boomers.md for full summary

- Colonel Blackwell's Key (Pearl's barracks filing cabinet) opens the Vault 34 armory gun case; the Nellis Generator Key comes from the Master-at-Arms.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/nellisairforcebase.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 3 sources, 1 language]

## Optional branches / shortcuts

- The train tunnel skips the artillery stretch but has two "very hard" locks and hostile ghouls.

## Common confusions

- Nellis (a Boomers base, north-east) is not Nelson (a Legion town, south-east); they are one letter apart.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-e.php, https://www.gamebanshee.com/falloutnewvegas/locations/nellisairforcebase.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

## Sources

- https://www.gamebanshee.com/falloutnewvegas/locations/nellisairforcebase.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php (English, 2026-12-08)
- https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons (English, 2026-12-08)
- https://steamcommunity.com/sharedfiles/filedetails/?id=200499325 (English, 2026-12-08)
