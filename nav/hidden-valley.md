# Nav -- Hidden Valley

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-09
**research_run:** second pass 2026-12-08 (single researcher; the gates rest on one site, GameBanshee, with the Fallout wiki for keys)

**Type:** main-story zone (faction base)
**Linear?:** no
**Chapter:** mid-game (see `architecture.md`)

Zone ids covered: hidden-valley (exterior), hidden-valley.bunker (interior). The Brotherhood safehouse is a separate place.

## Entry

From the wasteland through the bunker door (E27). A fence gap south-east of the bunker leads to Scorpion Gulch.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/hiddenvalley.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: brotherhood-of-steel · entity-status: unspecified_ [Single source -- verify · class:editorial-en]
> see factions/brotherhood-of-steel.md for full summary

## Exit

Back to the wasteland by the bunker door. **Point of no return:** the destruction of the bunker (story-tier row below).

## Outgoing edges

- `(wasteland, hidden-valley.bunker)` -- conditional, door; with a particular party member the door opens and the player moves freely (E27).

## Entry tips (3 max)

1. With Veronica in the party the bunker door opens and you move freely; without her, entry is by a password found on dead Brotherhood patrols, or by a "very hard" door lock, which brings three armored guards.
2. The bunker's quartermaster stock grows after a quest advances.
3. Power Armor Training comes from one of three quests, not from a trainer.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/hiddenvalley.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

## Sequential gates

> **Cross-system dependency** -- see `dependencies.md` DEP-010.

> **Cross-system dependency** -- see `dependencies.md` DEP-017.

> **Cross-system dependency** -- see `dependencies.md` SEQ-006.

| # | Gate | tier |
|---|---|---|
| 1 | With Veronica in the party the bunker door opens; without her, entry by password (found on dead Brotherhood patrols) or the "very hard" door lock brings three paladins, who take weapons and armor and start the quest Still in the Dark; refusing makes the Brotherhood hostile. | progression |
| 2 | Ramos' key (the Hidden Valley bunker key) opens the door; killing him yields T-51b armor. | progression |
| 3 | The depot key from the bunker's vendor opens the depot with T-45d sets. | progression |
| 4 | The quartermaster's stock grows after Still in the Dark parts. | progression |
| 5 | Power Armor Training comes from the quests Eyesight to the Blind, Tend to Your Business or For Auld Lang Syne. | progression |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/hiddenvalley.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: brotherhood-of-steel · entity-status: unspecified_ [Single source -- verify · class:editorial-en]
> see factions/brotherhood-of-steel.md for full summary

- With Veronica in the party the bunker door opens.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/hiddenvalley.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: veronica-santangelo · entity-status: party_ [Single source -- verify · class:editorial-en]
> see npcs/veronica-santangelo.md for full summary
- Power Armor Training comes from Eyesight to the Blind, Tend to Your Business or For Auld Lang Syne (see `items/armor.md`).
_source: https://www.gamebanshee.com/falloutnewvegas/locations/hiddenvalley.php, https://game8.co/games/Fallout-New-Vegas/archives/455413, https://fallout.fandom.com/wiki/T-51b_power_armor_(Fallout:_New_Vegas) 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 3 sources, 1 language]
- The bunker's "virus" mini-game: save when its timer starts and reload to keep the terminals already found.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/hiddenvalley.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

| # | Gate | tier |
|---|---|---|
| 6 | The self-destruct terminal needs three keycards (the Elder's, the Head Scribe's and the Head Paladin's, carried by three leaders). | story |
| 7 | Blowing up the bunker costs Karma and makes the Brotherhood vilify the player. | story |
| 8 | The Brotherhood must be destroyed (all killed or the bunker destroyed) before progressing with the House or Legion endgame lines. | story |
| 9 | The House Always Wins V sends the player here; Wild Card: Side Bets and For the Republic Part 2 also pass here. | story |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/hiddenvalley.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · missable: yes · entity: brotherhood-of-steel · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see factions/brotherhood-of-steel.md for full summary

## Optional branches / shortcuts

- Password, lockpick, party member or key: four ways through the bunker door (see gate 1 and gate 2).

## Common confusions

- Hidden Valley (the Brotherhood bunker) is a different place from the Hidden Supply Cave, a hidden cazador nest, the abandoned Brotherhood bunker and the Brotherhood safehouse.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-e.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

Save and rest: the Brotherhood safehouse bed (key from a Brotherhood leader after Still in the Dark) has a workbench and a reloading bench.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]

## Sources

- https://www.gamebanshee.com/falloutnewvegas/locations/hiddenvalley.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-e.php (English, 2026-12-08)
- https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations, https://fallout.fandom.com/wiki/T-51b_power_armor_(Fallout:_New_Vegas), https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing (English, 2026-12-08)
- https://game8.co/games/Fallout-New-Vegas/archives/455413 (English, 2026-12-08)
