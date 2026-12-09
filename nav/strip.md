# Nav -- The Strip (street, Lucky 38, The Tops and the other casinos)

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-09
**research_run:** second pass 2026-12-08 (single researcher; most gates rest on one site, GameBanshee or the Fallout wiki)

**Type:** hub (casino district)
**Linear?:** no
**Chapter:** the Strip (see `architecture.md`, Chapter and Zone Mapping)

Zone ids covered: strip.north-gate, strip.lucky-38 (with .cocktail-lounge and .presidential-suite), strip.the-tops (with .presidential-suite), strip.gomorrah, strip.ultra-luxe, strip.vault-21-hotel, strip.ncr-embassy, strip.ncr-mp-hq. Gomorrah, Ultra-Luxe and the Vault 21 hotel are key-only here (the pages for their interiors were not read: [location inventory incomplete]).

## Entry

> **Cross-system dependency** -- see `dependencies.md` DEP-005.

> **Cross-system dependency** -- see `dependencies.md` DEP-007: winning past a casino's chip threshold bans the player from that casino's gambling.

From `freeside` through the Securitron gate (E03), or by monorail from `camp-mccarran` (E23). The street is one gate area with three internal map areas behind "internal gates", and entrances to Lucky 38, Gomorrah, The Tops, Ultra-Luxe and the Vault 21 hotel (E24).
_source: https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]

## Exit

Back to `freeside` through the gate; to `camp-mccarran` by monorail with NCR approval (E23). **Point of no return:** none stated for the street; see the missable rows for The Tops below.

## Outgoing edges

- `(strip.north-gate, strip internal areas)` -- hub-spoke, through internal gates (E24).
- `(strip, camp-mccarran)` -- conditional, monorail, needs NCR approval.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php, https://fallout.fandom.com/wiki/Ring-a-Ding-Ding! 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: ncr · entity-status: unspecified_ [Confirmed: 2 sources, 1 language]
> see factions/ncr.md for full summary

## Entry tips (3 max)

1. Casinos take your weapons at the door; Sneak 50 lets slightly larger weapons through, and a vendor on the street sells holdout weapons that can be concealed.
2. Three magazine vending machines on the street each give one random magazine the first time they are opened.
3. Casinos ban a player who wins past a chip total; the totals are in the ban table below.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php, https://strategywiki.org/wiki/Fallout:_New_Vegas/Gambling 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

## Sequential gates

| # | Gate | tier |
|---|---|---|
| 1 | Casinos confiscate weapons on entry; Sneak 50 lets slightly larger weapons through. | none |
| 2 | Three magazine vending machines each give one random skill magazine the first time they are opened; nine red magazine boxes on the Strip are also random-magazine containers. | none |
| 3 | A vendor named Mister Holdout sells holdout weapons. | progression |
| 4 | NCR Embassy, the NCR MP headquarters and Michael Angelo's Workshop stand outdoors on the Strip. | progression |
| 5 | NCR MP HQ prison: the NCR Embassy Cell Key comes from an "average" desk; the storage room needs Captain Pappas's key or a "hard" lock. | progression |
| 6 | Monorail station to Camp McCarran: needs NCR approval. | progression |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_magazines 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

| Casino | Ban at chips won | tier |
|---|---|---|
| Vikki and Vance Casino (Primm) | 2,500 | none |
| Atomic Wrangler (Freeside) | 5,000 | none |
| Gomorrah | 9,000 | none |
| The Tops | 10,000 | none |
| Ultra-Luxe | 15,000 | none |

_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Gambling, https://mlwgames.com/news/443/how-to-win-the-who-broke-the-bank-achievement-in-fallout-new-vegas 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: the-courier-who-broke-the-bank · achievement-hidden: unknown · trigger_type: collection · missable: yes_ [Confirmed: 2 sources, 1 language]

- After a casino loss, loading a save triggers a 60-second anti-cheat wait. A banned player can still use the casino's other facilities. The pages read describe no in-game way to undo a ban.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Gambling, https://mlwgames.com/news/443/how-to-win-the-who-broke-the-bank-achievement-in-fallout-new-vegas, https://www.gamerguides.com/fallout-new-vegas/psn-trophies/the-courier-who-broke-the-bank 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 3 sources, 1 language]
- No undo is documented for a casino ban; a reload of an earlier save is the only reversal suggested.
_source: model analysis 2026-12-09 · capture: derived · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Hypothesis -- unverified]

## Lucky 38 (strip.lucky-38)

> **Cross-system dependency** -- see `dependencies.md` DEP-003.

| # | Gate | tier |
|---|---|---|
| 1 | Entrance: a man named Victor lets the player in once the player speaks to him. | progression |
| 2 | Cocktail lounge and presidential suite: open after agreeing to help the owner and asking Victor (edge E08). | progression |
| 3 | Presidential suite: housing; companions can be sent only to this suite and to home locations. | progression |
| 4 | Cocktail lounge magazines: Future Weapons Today, Boxing Times, True Police Stories, and La Fantoma! in a Hard-locked briefcase; the suite holds Today's Physician twice. | progression |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php, https://www.speedrun.com/fallout_nv/guides/6q5d0, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_magazines 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: victor · entity-status: friendly_ [Confirmed: 3 sources, 1 language]
> see npcs/victor.md for full summary

| # | Gate | tier |
|---|---|---|
| 5 | The penthouse has a "secret door to the owner's inner sanctum", controlled from a terminal that needs the Lucky 38 VIP keycard (where to find the card is in `nav/architecture.md`, Locks and Keys). | story |
| 6 | The Lucky 38 basement and the arc of the quest The House Always Wins run through the tower. | story |
| 7 | Killing the owner or siding against him permanently fails or changes the quest arcs that depend on him (see `achievements.md`). | story |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests, https://www.speedrun.com/fallout_nv/guides/6q5d0 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · missable: yes · entity: mr-house · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see npcs/mr-house.md for full summary

## The Tops (strip.the-tops)

> **Cross-system dependency** -- see `dependencies.md` PON-006.

| # | Gate | tier |
|---|---|---|
| 1 | Weapons are confiscated at the door; if the manager is convinced, they are never confiscated again. | progression |
| 2 | The manager's checks need Speech 15, 30 or 45, or three evidence items. | progression |
| 3 | The High Roller suite key comes from the table manager after enough winnings (the quest Big Winner, The Tops). | progression |
| 4 | Casino ban at 10,000 chips (see the ban table above). | none |

_source: https://fallout.fandom.com/wiki/Ring-a-Ding-Ding!, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]

| # | Gate | tier |
|---|---|---|
| 5 | The presidential suite key comes from the quest's central figure or his corpse; his own suite key comes from the casino's manager; the suite has safe containers and no workbench. | story |
| 6 | If that figure is spoken to and the player leaves The Tops without resolving it, he flees the Strip; if he escapes with the chip he is later "caught by the Legion and can be found at the Fort" (edge E09). | story |
| 7 | The sub-basement elevator unlocks only when he leaves, through the forgive or sleep-with branches; killing him after sparing him opens that elevator only if it was unlocked when he left. | story |

_source: https://fallout.fandom.com/wiki/Ring-a-Ding-Ding!, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · missable: yes · entity: benny · entity-status: hostile · entity-hidden: yes_ [Single source -- verify · class:community-wiki]
> see npcs/benny.md for full summary

## Other casino interiors (keys only; [location inventory incomplete])

| Place | Keys read | tier |
|---|---|---|
| Gomorrah | Zoara Club key (pickpocket a casino manager, or from another man after selling his journal back), room keys for two suites, an office key and a utility-room key; the sources for two room keys are blank on the key page ("key: unknown"). | progression |
| Ultra-Luxe | members-only key (quest Beyond the Beef), kitchen and freezer keys, investigator's room key, penthouse key, and the Bon Vivant suite from casino winnings (11,250 chips per the housing page, under the 15,000 ban). | progression |
| Vault 21 hotel | a clerk rents a room for 100 caps, discounts with vault suits, free at 30 suits; a passcard for another room (quest The Finger of Suspicion). | progression |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]

## Optional branches / shortcuts

- Monorail from Camp McCarran skips Freeside (NCR approval needed).

## Common confusions

- The Lucky 38 (the tower) is not The Tops (a casino); "Vault 21" on the Strip is a hotel with a vault theme, not one of the five map vaults.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php, https://game8.co/games/Fallout-New-Vegas/archives/455442, https://gamestegy.com/fallout-new-vegas/maps/mojave-wasteland, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 4 sources, 1 language]

Save and rest: the Lucky 38 presidential suite (after speaking to the owner); the Tops high-roller suite from winnings.

## Sources

- https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php (English, 2026-12-08)
- https://fallout.fandom.com/wiki/Ring-a-Ding-Ding!, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_magazines (English, 2026-12-08)
- https://strategywiki.org/wiki/Fallout:_New_Vegas/Gambling, https://mlwgames.com/news/443/how-to-win-the-who-broke-the-bank-achievement-in-fallout-new-vegas, https://www.gamerguides.com/fallout-new-vegas/psn-trophies/the-courier-who-broke-the-bank (English, 2026-12-08)
- https://www.speedrun.com/fallout_nv/guides/6q5d0 (English, 2026-12-08)
