# Fallout: New Vegas -- Architecture

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-24
**research_run:** first pass 2026-12-08, second pass 2026-12-08, add-on pass 2026-12-09 (one researcher each; zone graph still partial, see "Coverage" below)

Cross-zone structural primitives. The persona reads this file for all cross-zone reasoning -- lookahead warnings (Rule 2), backtrack queries (Rule 3), reachability checks (Rule 4), locks-and-keys notifications (Rule 5). Per-zone gate lists live in `nav/<zone>.md` and reference this file's graph by edge ID. Drift between this file and per-zone files is a bug; run a consistency pass after each ingestion.

**Coverage at the end of the second research pass:** nine per-zone gate files exist (listed in `nav/index.md`). Every other zone is key-only here (locks-and-keys rows below) because its zone page was not read. The edge table is source-backed only and still partial. The chapter-to-zone mapping is filled in at the stage level below. The world-map pin inventory (189 numbered pins) is in `nav/world_map.md`. The four story add-ons are covered in the "Add-on (DLC) additions" section below and in their own per-add-on files listed in `nav/index.md`.

## Hintforge manifest

<!-- Read by the reader at session start (see docs/corpus-format.md §3). Bump corpus-core-version only when a change to docs/corpus-format.md would break an older reader; see the Versioning subsection in that doc. game-version-* fields describe the game build the corpus was authored against (player-supplied at setup; required as of v3); they are orthogonal to corpus-core-version (which is the schema axis). -->
<!-- game-version source: 1.4.0.525 is the last official PC patch (released July 2011) per the community patch list https://fallout.fandom.com/wiki/Fallout:_New_Vegas_patches, read 2026-12-08; the Steam news post https://store.steampowered.com/news/5802 (2011-07-06) confirms the July 2011 update but names no number. The player named "latest" at setup; no later official PC patch was found. -->

```
corpus-core-version: 6
game-version: "1.4.0.525"
game-version-platform: "PC / Steam"
game-version-as-of: 2026-12-08
vector-extensions: puzzles, npcs, factions, reputation, endings, paths, optional_zones
```

## Vector extensions

<!-- Wizard populates from Step 7 conditional-creation decisions. One entry per extension created. Reader uses this list to route topical questions to the right folder. Semantics are one line each; folders may be absent if the game does not need them. -->

- `puzzles/` -- discrete puzzle files with hint ladders, indexed by `puzzles/index.md`
- `npcs/` -- named individual NPCs (any `entity-status`: hostile, friendly, convertible, party, neutral), indexed by `npcs/index.md`. Generic-mob combat content continues to route via the `enemy` vector to `mechanics.md` (no folder needed for that).
- `factions/` -- group entities the player has a relationship with, indexed by `factions/index.md`
- `reputation/` -- reputation tracks / alignment surfaces, indexed by `reputation/index.md`
- `endings/` -- multiple-endings files indexed by `endings/index.md`
- `paths/` -- branching-narrative path files indexed by `paths/index.md`
- `optional_zones/` -- side content keyed to parent zone IDs from the zone graph

## Zone Graph

> **Cross-system dependency** -- see `dependencies.md` DEP-003.

> **Cross-system dependency** -- see `dependencies.md` DEP-005.

> **Cross-system dependency** -- see `dependencies.md` DEP-009.

> **Cross-system dependency** -- see `dependencies.md` PON-013.

**Game-type label:** open-world-with-distinct-dungeons (an inferred classification of a free-roam Mojave map with discrete interior locations; no page states the label). The supporting counts (190 marked locations, interiors behind loading screens) are in the Fallout wiki's locations page.
_source: model analysis 2026-12-08 · capture: derived · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_

**Localization-mechanism class:** hybrid (map-system plus landmark). The second research pass read the evidence: the Pip-Boy world map shows location markers and fast travel is chosen on that map; the developer says the map was built so that "within a grid space ... there would be three visible landmarks that were real locations" to orient by; the official guide numbers every location as zone.number and GameBanshee numbers pins per sector; the Pip-Boy map has no marked edge of the playable area. No page uses the words "map-system" or "hybrid"; the class is a reading drawn from these facts and all of the evidence sits on one wiki and its mirror, so it is single-source. The ask-the-player prompts are in `nav/localization.md`.
_source: https://fallout.fandom.com/wiki/Fast_travel, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_world_map, https://fallout-archive.fandom.com/wiki/Fallout:_New_Vegas_Official_Game_Guide_Collector%27s_Edition_Tour_of_the_Mojave_Wasteland 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- The landmark half is also backed by guide wording in the first research pass that uses in-world landmarks (billboards, a water tower, signs) as directions, and Game8 counts 184 fast-travel points.
_source: https://steamcommunity.com/sharedfiles/filedetails/?id=200499325, https://game8.co/games/Fallout-New-Vegas/archives/455442 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

**Entry node:** goodsprings.doc-mitchell-house (the player leaves Doc Mitchell's house to start the game proper).
**Hub nodes:** goodsprings.town (the start town and a fast-travel point), freeside with strip.north-gate (the gateway to the Strip), novac.town (a mid-map town with a rentable room), strip.lucky-38 (the Strip's central tower; see "Hub access" below). Hoover Dam is the endgame hub and is listed under the late-game nodes below.
**Source-language set:** English (developer country USA) plus German, Polish and Russian, verified in the second research pass: PCGamingWiki says the game ships Polish, Russian and German localizations (Polish and Russian are absent in some releases; their text sits in `*_lang.esp` files); German pages read were a PC Games walkthrough and Wand checklists, a Polish Wand landmark checklist, and a Russian skill-book page. Nothing English was contradicted by the three non-English reads.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://wand.com/de/maps/fallout-new-vegas-ultimate-edition/mojave-wasteland/checklist, https://wand.com/pl/maps/fallout-new-vegas-ultimate-edition/mojave-wasteland/checklist/locations/landmark, https://www.pcgames.de/Fallout-New-Vegas-Spiel-23097/Tipps/Fallout-New-Vegas-Komplettloesung-zum-Rollenspiel-inklusive-Tipps-und-Tricks-794799/, https://shazoo.ru/2010/10/24/2790/fallout-new-vegas-skill-books-knigi-umenij 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 4 sources, 4 languages]

**Region partitions disagree.** The official guide splits the map into six zones: 1 Northwest Mountains; 2 New Vegas Conurbation (sub-zones Westside, North Vegas Square, Freeside, the Strip, South Vegas Ruins); 3 Northeast Territories; 4 Southwest Desert; 5 Central Mountains; 6 East Cliffs and South Rad Zone. GameBanshee splits it into six compass sectors (northwestern, northeastern, western, eastern, southwestern, southeastern). The two partitions disagree on membership (the guide puts Goodsprings in zone 4, Southwest Desert; GameBanshee puts it in the western sector); both are kept and the sector pin inventory in `nav/world_map.md` follows GameBanshee.
_source: https://fallout-archive.fandom.com/wiki/Fallout:_New_Vegas_Official_Game_Guide_Collector%27s_Edition_Tour_of_the_Mojave_Wasteland, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-w.php 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Contradicted across sources -- see notes]

**Nodes** (zone-ids follow `region.place`, lower case, hyphenated; they come only from places named in sources read; the world-map pin inventory uses a separate pin namespace in `nav/world_map.md`):

| zone-id | Place |
|---|---|
| goodsprings.town | Goodsprings |
| goodsprings.cemetery | Goodsprings cemetery |
| goodsprings.doc-mitchell-house | Doc Mitchell's house |

_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas), https://fallout.fandom.com/wiki/Hardcore_mode 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

| zone-id | Place |
|---|---|
| primm.bison-steve-hotel | Primm: Bison Steve Hotel |
| primm.vikki-and-vance-casino | Primm: Vikki and Vance Casino |
| novac.dino-bite | Novac: Dino Bite |
| novac.rangers-bungalow | Novac: Ranger Andy's bungalow |
| nipton.town-hall | Nipton: Town Hall |
| camp-mccarran | Camp McCarran |
| camp-forlorn-hope | Camp Forlorn Hope |
| camp-golf.house-resort | Camp Golf |
| camp-searchlight.church-basement | Camp Searchlight: east church basement |
| cottonwood-cove.hq | Cottonwood Cove headquarters |
| jacobstown.lodge | Jacobstown lodge |
| old-mormon-fort.tower | Old Mormon Fort, western-corner tower |
| freeside | Freeside |
| freeside.mick-and-ralphs | Freeside: Mick & Ralph's |
| freeside.kings-school | Freeside: The King's School of Impersonation |
| freeside.silver-rush | Freeside: Silver Rush |
| strip | The Strip |
| strip.lucky-38 | The Strip: Lucky 38 |
| strip.lucky-38.cocktail-lounge | Lucky 38 cocktail lounge |
| strip.the-tops | The Strip: The Tops |
| strip.the-tops.presidential-suite | The Tops presidential suite |
| strip.vault-21-hotel | The Strip: Vault 21 hotel |
| nellis-afb.gate | Nellis Air Force Base gate |
| nellis-afb.interior | Nellis Air Force Base interior |
| nellis-afb.boomer-museum | Nellis AFB: Boomer Museum |
| vault-3 | Vault 3 |
| vault-11 | Vault 11 |
| vault-19 | Vault 19 |
| vault-22 | Vault 22 |
| vault-34 | Vault 34 |
| vault-34.overseer-office | Vault 34: Overseer's office |
| vault-34.armory | Vault 34: armory |
| hoover-dam.visitor-center | Hoover Dam visitor center |
| repconn-hq | REPCONN headquarters |
| hidden-valley | Hidden Valley |
| broc-flower-cave | Broc flower cave |
| dead-wind-cavern | Dead Wind Cavern |
| devils-throat | The Devil's Throat |
| black-mountain.summit | Black Mountain summit |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_books, https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas), https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons, https://game8.co/games/Fallout-New-Vegas/archives/454153, https://www.gamesradar.com/fallout-new-vegas-snow-globe-guide/ 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]

Added in the second research pass (ids used by the per-zone files and the locks table; alias spellings in the second-pass result such as `primm.vikki-vance-casino` or `freeside.old-mormon-fort` are not used):

| zone-id | Place | tier |
|---|---|---|
| goodsprings.cave | Goodsprings cave | none |
| goodsprings.source | Goodsprings Source camp | progression |
| primm.town | Primm | none |
| primm.nash-residence | Primm: Nash residence | none |
| nipton.town | Nipton | none |
| mojave-outpost | Mojave Outpost | progression |
| novac.town | Novac | none |
| novac.dino-dee-lite-motel | Novac: Dino Dee-lite motel | none |
| novac.sniper-perch | Novac: sniper perch | none |
| ranger-station-charlie | Ranger Station Charlie | progression |
| freeside.east-gate | Freeside east gate | none |
| freeside.north-gate | Freeside north gate | none |
| old-mormon-fort | Old Mormon Fort (region) | progression |
| freeside.atomic-wrangler | Freeside: Atomic Wrangler | none |
| freeside.cerulean-robotics | Freeside: Cerulean Robotics | none |
| strip.north-gate | The Strip North Gate (the Securitron gate) | none |
| strip.gomorrah | The Strip: Gomorrah | none |
| strip.ultra-luxe | The Strip: Ultra-Luxe | none |
| strip.ncr-embassy | The Strip: NCR Embassy | progression |
| strip.ncr-mp-hq | The Strip: NCR MP headquarters | progression |
| strip.lucky-38.presidential-suite | Lucky 38 presidential suite | progression |
| nellis-afb.pearls-barracks | Nellis AFB: Pearl's barracks | progression |
| nellis-afb.schoolhouse | Nellis AFB: schoolhouse | progression |
| nellis-afb.generator-building | Nellis AFB: generator building | progression |
| nellis-afb.train-tunnel | Nellis AFB: train tunnel approach | progression |
| vault-34.security-office | Vault 34: Security Office | none |
| vault-34.utility-room | Vault 34: Utility Room | none |
| vault-34.reactor-room | Vault 34: Reactor Room | none |
| vault-34.systems-room | Vault 34: systems room | none |
| hidden-valley.bunker | Hidden Valley: bunker interior | progression |
| repconn-test-site | REPCONN Test Site | none |
| boulder-city | Boulder City | progression |
| black-mountain | Black Mountain (region) | progression |
| helios-one | HELIOS One | progression |
| camp-searchlight | Camp Searchlight (region) | progression |
| cottonwood-cove | Cottonwood Cove (region) | progression |
| nelson | Nelson | progression |
| the-fort | The Fort | story |
| hoover-dam.offices | Hoover Dam: offices | late-game |
| legates-camp | The Legate's camp | story |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-e.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-se.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-sw.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:editorial-en]

- The Fort is not on the Strip. GameBanshee pins it in its eastern sector and the official guide lists it in zone 3, the Northeast Territories; the first research pass's note that it was a Strip location is corrected by this. Its exact position relative to the other zones is still unverified.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-e.php, https://fallout-archive.fandom.com/wiki/Fallout:_New_Vegas_Official_Game_Guide_Collector%27s_Edition_Tour_of_the_Mojave_Wasteland 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Confirmed: 2 sources, 1 language]

Other named places seen in sources and not yet given zone-ids: Westside, The Thorn, Sloan, Red Rock Canyon and the El Dorado dry lake (region level; their pins are in `nav/world_map.md`).

- Counts from map tools (they measure related sets, so they are not one contradiction): Gamestegy's legend counts 25 caves, 12 cities, 41 encampments, 8 factories, 18 military sites, 2 monuments, 23 natural landmarks, 7 offices, 1 sewer ruin, 19 town ruins, 12 urban ruins, 17 settlements, 5 unmarked and 5 vaults (195 legend pins); Game8 counts 184 fast-travel points and 5 vaults; GameBanshee numbers 189 pins (5 flagged as not shown on the world map); the Fallout wiki counts 190 marked locations. The totals are kept side by side in `nav/world_map.md`; they are not matched pin by pin.
_source: https://gamestegy.com/fallout-new-vegas/maps/mojave-wasteland, https://game8.co/games/Fallout-New-Vegas/archives/454153, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Contradicted across sources -- see notes]

**Edges** (source-backed only; the edge id is in the Notes column):

| From | To | Type | Direction | Condition | Point of no return | Notes |
|---|---|---|---|---|---|---|
| goodsprings.doc-mitchell-house | goodsprings.town | story-gate | one-way src→tgt (start) | leave the house; Hardcore mode may be switched on just before leaving | none | E01 |
| any discovered location | any discovered location | fast-travel | bidirectional | discovered and visited locations only; Hardcore adds hunger, thirst and sleep cost; over-encumbered blocks it unless the Long Haul perk is taken | none | E02 |

_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://fallout.fandom.com/wiki/Fast_travel, https://www.speedrun.com/fallout_nv/guides/6q5d0 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

| From | To | Type | Direction | Condition | Point of no return | Notes |
|---|---|---|---|---|---|---|
| freeside | strip.north-gate | story-gate | bidirectional | pass the Securitron gate: carry 2,000 caps for the credit check, or a Counterfeit Passport, or pass Science 80, or take the Vegas Gate Key from a killed Securitron; the Freeside east and north gates lead from the wasteland into Freeside, not onto the Strip | none | E03 |
| camp-mccarran | strip | conditional | bidirectional | monorail, needing NCR approval; a liked-or-better NCR reputation or a faction disguise also bypasses Freeside | none | E23 |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/freeside.php, https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php, https://fallout.fandom.com/wiki/Ring-a-Ding-Ding!, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: ncr · entity-status: unspecified_ [Confirmed: 2 sources, 1 language]
> see factions/ncr.md for full summary

| From | To | Type | Direction | Condition | Point of no return | Notes |
|---|---|---|---|---|---|---|
| camp-mccarran | freeside / old-mormon-fort | conditional | one-way | after the quest Three-Card Bounty, Little Buster (holds the Cram Opener) leaves by the north gate; his corpse lies by the railroad tracks near Old Mormon Fort for 1 to 2 in-game days | missable-trigger | E04 |
| camp-mccarran | camp-forlorn-hope | conditional | one-way | after the quest Three-Card Bounty, Corporal Sterling (La Longue Carabine) moves to the command tent at Camp Forlorn Hope | missable-trigger | E06 |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · missable: yes_ [Confirmed: 2 sources, 1 language]

| From | To | Type | Direction | Condition | Point of no return | Notes |
|---|---|---|---|---|---|---|
| nellis-afb.gate | nellis-afb.interior | conditional | one-way src→tgt | artillery bombardment on approach; it stops once the gate is reached; the base's Master-at-Arms sends the player to Mother Pearl | none | E05 |
| nellis-afb.train-tunnel | nellis-afb.interior | optional | one-way src→tgt | a train tunnel between Raul's Shack and the Brotherhood safehouse, with two "very hard" locks, ghouls and traps; the tunnel is not shown on the world map | none | E25 |

_source: https://game8.co/games/Fallout-New-Vegas/archives/454153, https://www.gamebanshee.com/falloutnewvegas/locations/nellisairforcebase.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: boomers · entity-status: unspecified_ [Confirmed: 2 sources, 1 language]
> see factions/boomers.md for full summary

| From | To | Type | Direction | Condition | Point of no return | Notes |
|---|---|---|---|---|---|---|
| vault-34.overseer-office | vault-34.armory | optional | one-way src→tgt | the terminal in the Overseer's office unlocks the armory (the Overseer's Password from the Overseer, or a "very hard" hack); the chest inside needs Lockpick 100 or Colonel Blackwell's key (Nellis, Pearl's barracks) | none | E07 |
| vault-34 first floor | vault-34.reactor-room | optional | one-way src→tgt | the reactor door is unlocked from the Security Office "very hard" terminal; the Reactor Room terminal needs the Overseer's Password | none | E26 |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325, https://www.gamebanshee.com/falloutnewvegas/locations/vault34.php 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 3 sources, 1 language]

| From | To | Type | Direction | Condition | Point of no return | Notes |
|---|---|---|---|---|---|---|
| strip.lucky-38 | strip.lucky-38.cocktail-lounge / strip.lucky-38.presidential-suite | story-gate | one-way src→tgt (access) | talk to Mr. House, agree to help, then ask Victor for the Presidential Suite and Cocktail Lounge access | none | E08 |

_source: https://www.gamesradar.com/fallout-new-vegas-snow-globe-guide/, https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas), https://www.speedrun.com/fallout_nv/guides/6q5d0, https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: victor · entity-status: friendly_ [Confirmed: 3 sources, 1 language]
> see npcs/victor.md for full summary

| From | To | Type | Direction | Condition | Point of no return | Notes |
|---|---|---|---|---|---|---|
| strip.the-tops | the-fort | conditional | one-way | Benny stays at The Tops, or is moved to The Fort if he was not killed in the quest Ring-a-Ding-Ding (he carries the pistol Maria); if he is spoken to and The Tops is left unresolved he flees the Strip and, if he escapes with the chip, is later "caught by the Legion and can be found at the Fort" | missable-trigger | E09 |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons, https://fallout.fandom.com/wiki/Ring-a-Ding-Ding! 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · missable: yes · entity: benny · entity-status: hostile · entity-hidden: yes_ [Single source -- verify · class:community-wiki]
> see npcs/benny.md for full summary

| From | To | Type | Direction | Condition | Point of no return | Notes |
|---|---|---|---|---|---|---|
| hoover-dam (final battle) | ending slides | story-gate | one-way | complete the faction endgame quest; the game cannot be continued after the slides, only reloaded | permanent | E10 |
| hoover-dam | legates-camp | story-gate | one-way | open only during the endgame quests No Gods, No Masters, All or Nothing, Eureka! and Veni, Vidi, Vici | permanent | E30 |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_endings, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:community-wiki]

New edges added in the second research pass (progression tier and below; the quest chain names the order Goodsprings, Primm, Nipton or Mojave Outpost, Novac):

| From | To | Type | Direction | Condition | Point of no return | Notes |
|---|---|---|---|---|---|---|
| goodsprings.town | primm.town | story-gate | bidirectional | per the quest chain; a first town to the south | none | E11 |
| primm.town | goodsprings.town | optional | bidirectional | return route | none | E12 |
| primm.town | mojave-outpost | optional | bidirectional | through Primm Pass; a blind foe is in the pass | none | E13 |
| mojave-outpost | nipton.town | story-gate | bidirectional | per the quest chain | none | E14 |
| primm.town | nipton.town | story-gate | bidirectional | per the quest chain | none | E15 |
| nipton.town | novac.town | story-gate | bidirectional | per the quest chain | none | E16 |
| novac.town | repconn-test-site | conditional | bidirectional | during the quest Come Fly with Me | none | E17 |
| novac.town | ranger-station-charlie | optional | bidirectional | the station is attacked after the player speaks to the ranger in town; a safe inside is reachable only before the attack | missable-trigger | E18 |
| wasteland | freeside.east-gate / freeside.north-gate | hub-spoke | bidirectional | the two wasteland gates into Freeside | none | E19 |
| freeside outer | freeside inner | story-gate | bidirectional | a second gate inside Freeside | none | E21 |
| freeside | old-mormon-fort | optional | bidirectional | in Freeside | none | E22 |
| strip.north-gate | strip internal areas | hub-spoke | bidirectional | three internal map areas behind internal gates; entrances to Lucky 38, Gomorrah, The Tops, Ultra-Luxe and the Vault 21 hotel | none | E24 |
| wasteland | hidden-valley.bunker | conditional | bidirectional | door; with Veronica in the party it opens freely, else a password, a "very hard" lock or a key | none | E27 |
| wasteland | repconn-hq | optional | bidirectional | lobby entrance | none | E28 |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/goodsprings.php, https://www.gamebanshee.com/falloutnewvegas/locations/primm.php, https://www.gamebanshee.com/falloutnewvegas/locations/novac.php, https://www.gamebanshee.com/falloutnewvegas/locations/freeside.php, https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php, https://www.gamebanshee.com/falloutnewvegas/locations/hiddenvalley.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

| From | To | Type | Direction | Condition | Point of no return | Notes |
|---|---|---|---|---|---|---|
| any | hoover-dam.visitor-center | optional | bidirectional | open from the start of the game | none | E29 |
| hoover-dam.offices | hoover-dam saferoom | conditional | one-way | the Hoover Dam saferoom key, from desks in the T-shaped room or the leader's desk | none | E31 |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game_ [Single source -- verify · class:community-wiki]

**Edge types:**
- `story-gate` -- passing this edge advances the story; usually one-way at time of passing
- `one-way` -- direction is permanently fixed
- `optional` -- player's choice; access is permanent
- `hub-spoke` -- connection between hub node and a dungeon/zone; usually bidirectional
- `fast-travel` -- fast-travel network edge
- `conditional` -- access depends on a flag (item, story progress, NG+)

**Point-of-no-return subtypes:**
- `permanent` -- passing locks out the source zone forever
- `chapter-bound` -- access ends at chapter transition, may resume later
- `missable-trigger` -- passing locks out a missable item or quest in another zone
- `point-of-divergence` -- choice gate; alternative branch becomes unreachable

## Add-on (DLC) additions

> **Cross-system dependency** -- see `dependencies.md` PON-014.

> **Cross-system dependency** -- see `dependencies.md` PON-016.

> **Cross-system dependency** -- see `dependencies.md` PON-017.

> **Cross-system dependency** -- see `dependencies.md` PON-018.

> **Cross-system dependency** -- see `dependencies.md` PON-020.

Nodes, edges, support, optional content, locks and name pairs for the four story add-ons. Edge ids carry the add-on prefix (DM, HH, OWB, LR); the base graph E01 to E31 is unchanged. Zone ids follow the existing spelling (`region.place`, lower case, hyphenated) with the add-on name as the region; they are proposed ids, not names from a page, and the base nodes they hang on keep the guide's own ids. Per-add-on gate lists: `nav/dead-money.md`, `nav/honest-hearts.md`, `nav/old-world-blues.md`, `nav/lonesome-road.md`. Gun Runners' Arsenal and Courier's Stash add no zones.

### Add-on edges

Columns as the base edge tables, with a trailing `tier` column. The point-of-no-return typing is inferred from the cited pages unless a page states it.

| Id | From | To | Type | Direction | Condition | Point of no return | Notes | tier |
|---|---|---|---|---|---|---|---|---|
| DM-E01 | abandoned-bos-bunker | dead-money.villa | one-way | one-way | add-on installed; walk to the radio room at the end of the bunker hall (a warning shows at the first door); companions dismissed and gear taken | permanent (missable-trigger) | the real entry point of no return per the Fandom pages | dlc:dead-money |
| DM-E02 | dead-money.villa | dead-money.casino | story-gate | forward | the Villa quests and the gala sequence; the exact gate was not read | chapter-bound | no fast travel inside | dlc:dead-money |
| DM-E03 | dead-money.casino.vault | abandoned-bos-bunker (area) | one-way | out | the ending sequence after the vault terminal; gear returned (SegmentNext only); the Sierra Madre closes afterwards | permanent | | story |
| DM-E04 | abandoned-bos-bunker (vending machine and dropbox) | none | optional (hub-spoke) | none | after the add-on; 100 chips every 3 days | none | persists after the add-on | dlc:dead-money |

_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/de/wiki/Dead_Money, https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:dead-money · missable: yes_ [Single source -- verify · class:community-wiki]

| Id | From | To | Type | Direction | Condition | Point of no return | Notes | tier |
|---|---|---|---|---|---|---|---|---|
| HH-E01 | northern-passage | honest-hearts.southern-passage, honest-hearts.eastern-virgin | story-gate | forward (14 days) | travel with the caravan; companions dismissed by the player; weight limit 75 lb (100 lb with the checks) | none (repeatable after completion) | | dlc:honest-hearts |
| HH-E02 | honest-hearts.sorrows-camp (quests) | honest-hearts.three-marys or honest-hearts.pine-creek-tunnel | conditional | forward | choose one of the two ending quests | point-of-divergence (permanent) | fast travel stops in the second branch | story |
| HH-E03 | honest-hearts.southern-passage | northern-passage | one-way, repeatable | out | the exit quest; later return allowed | none | 14-day trip each way | story |

_source: https://fallout.fandom.com/wiki/Honest_Hearts, https://fallout.fandom.com/wiki/Honest_Hearts_endings, https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:honest-hearts · missable: yes_ [Single source -- verify · class:community-wiki]

| Id | From | To | Type | Direction | Condition | Point of no return | Notes | tier |
|---|---|---|---|---|---|---|---|---|
| OWB-E01 | mojave-drive-in | old-world-blues.sink, old-world-blues.think-tank | one-way | in | stand at the satellite between 11 pm and 3 am | chapter-bound (no return until the main quest is done) | gear kept | dlc:old-world-blues |
| OWB-E02a | old-world-blues (Big MT) | mojave-drive-in | fast-travel (item) | both | after the main quest: the Transportalponder, not in combat, no active companion | none | can also fire from Higgs Village outside the houses | late-game |
| OWB-E02b | old-world-blues (Big MT) | blocked places | conditional | none | the teleporter does not work in the Sierra Madre, the Divide, Zion, Freeside, Camp McCarran, the Strip or the Fort | none | the Fort clause carries the story tier | story |

_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/de/wiki/Old_World_Blues_(Add-On), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:community-wiki]

| Id | From | To | Type | Direction | Condition | Point of no return | Notes | tier |
|---|---|---|---|---|---|---|---|---|
| LR-E01 | canyon-wreckage | lonesome-road.hopeville | story-gate | in | add-on installed; the radio message | none | | dlc:lonesome-road |
| LR-E02 | lonesome-road.hopeville, lonesome-road.high-road, lonesome-road.ashton, lonesome-road.cave-of-the-abaddon, lonesome-road.ulysses-temple (in that order) | next place in the chain | story-gate chain | forward | the quests The Silo, The Job, The Launch, The Divide, The Tunnelers | the pages read do not state that The Launch cannot be undone; the temple approach is a point of divergence; the game warns first | | story |
| LR-E04 | lonesome-road (the Divide) | canyon-wreckage | optional | both | any time except before the final fight | none | | story |

_source: https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:lonesome-road · missable: yes_ [Single source -- verify · class:community-wiki]

- LR-E03: lonesome-road.ulysses-temple to mojave.dry-wells or mojave.long-15, conditional, out, point of divergence; the choice of launch target decides which. The game's own message: the launch devastates the target, and the ruined place then opens as a new, highly irradiated area. NCR target: Long 15, through the western gate at the Mojave Outpost. Legion target: Dry Wells, by boat from Cottonwood Cove. Both targets: both places.
_source: Data/LonesomeRoad.esm (installed game files), https://fallout.fandom.com/de/wiki/Lonesome_Road_(Add-On), https://segmentnext.com/fallout-new-vegas/dlc-guide, https://fallout.fandom.com/wiki/Lonesome_Road_endings 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:lonesome-road · missable: yes_ [Single source -- verify · class:datamining]

### Add-on support topology

- Fast travel: blocked inside the Sierra Madre; allowed inside Zion except during the second branch of the ending quest; Big MT has map markers plus the Transportalponder home after its main quest; not stated for the Divide. Rest and save points are not stated for any add-on zone in the pages read.
_source: https://fallout.fandom.com/wiki/Dead_Money, https://segmentnext.com/fallout-new-vegas/dlc-guide, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: low · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:unspecified_ [Hypothesis -- unverified]
- Hubs: the Villa fountain and the casino lobby (Dead Money, an inference from the cited pages); the Sink with its Auto-Doc (Old World Blues); nothing named for Honest Hearts or Lonesome Road. The Villa clinic holds a stimpak recipe.
_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: low · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:unspecified_ [Hypothesis -- unverified]

### Add-on optional content

| Name | Unlock condition | Access window | Parent zone | Failure mode | tier |
|---|---|---|---|---|---|
| Dead Money companions (3) | the three Find Collar quests | alive through the end of the add-on | dead-money.villa | a companion can die, which removes ending slides; the achievement for recruiting all three needs all three | story |
| Sierra Madre snow globe | Dean's Secret Stash area, Salida del Sol North | before leaving the Sierra Madre | dead-money.villa | missable: the add-on closes after you leave | dlc:dead-money |
| Honest Hearts side quests | Zion | before the main quest ends | honest-hearts.zion-canyon | cannot be started or finished afterwards | dlc:honest-hearts |
| Rite of Passage reward | the White Bird quest | before the main ending | honest-hearts.zion-canyon | missable | dlc:honest-hearts |
| Old World Blues side content (Sink personalities, 35 locations, X-8 and X-13 runs) | Big MT | none (side quests stay open) | old-world-blues | none | dlc:old-world-blues |
| Roxie as a temporary companion | the X-8 quests | not stated | old-world-blues.research-sites | not stated | dlc:old-world-blues |
| Divide sets: eyebot boards (5), RALPHIE posters (20), pieces of history (10) | the Divide | not stated | lonesome-road | not stated; Dry Wells and Long 15 appear after the final choice | story |
| Divide sets: warheads (30) | the Laser Detonator | before the final choice is the safe reading; the Divide can be re-entered | lonesome-road | not stated | late-game |
| Gun Runners' Arsenal weapons | vendors | a bug can block three weapons from the Vendortron if a vendor turned hostile after a base quest | Freeside, Novac, Hidden Valley | missable (bug) | dlc:gun-runners-arsenal |

_source: https://fallout.fandom.com/wiki/Dead_Money_endings, https://fallout.fandom.com/wiki/Honest_Hearts, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal, https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: dlc:unspecified · missable: yes_ [Single source -- verify · class:community-wiki]

### Add-on locks and keys

Each row names its key or condition, or records "key: unknown" with its gap.

| Lock location | Key or condition | Key source | Visible before key? | Notes | tier |
|---|---|---|---|---|---|
| Villa signal and radio hazards (Dead Money) | the collar timer; one companion perk raises the time (see `items/abilities_dlc.md`) | the Villa | unknown (not stated) | which radios: key: unknown | dlc:dead-money |
| executive suites (Dead Money) | items named for a suites security pass and a suites password reminder exist | not read | unknown (not stated) | door mapping: key: unknown | dlc:dead-money |
| service doors (Dead Money) | a maintenance pass, an entertainer pass and an electric box fuse exist | not read | unknown (not stated) | door mapping: key: unknown | dlc:dead-money |
| vending machine recipes (Dead Money) | holotape codes teach recipes (a spliced holotape) | not read | unknown (not stated) | which codes: key: unknown | dlc:dead-money |
| vault terminal and vault doors (Dead Money) | reading the personal-accounts file seals the doors and starts the ending | the terminal | unknown (not stated) | whether a key item opens the vault: key: unknown | story |
| Zion workbench crates (Honest Hearts) | access conditions not read | Angel Cave, Cueva Guarache, Fallen Rock Cave, Stone Bones Cave | yes | four crates that place random books | dlc:honest-hearts |
| Fallen Rock Cave reloading room (Honest Hearts) | behind an open wooden box | the cave | yes | holds a unique rifle (see `items/dlc_gear.md`) | dlc:honest-hearts |
| Big MT barrier (Old World Blues) | the pylon fence blocks leaving until the main quest is done | the add-on's main quest | yes | | dlc:old-world-blues |
| Sink upgrades (Old World Blues) | personality and appliance holotapes unlock Sink services | places of the ten personality holotapes: `items/collectibles.md`; the upgrade holotapes were not read | unknown (not stated) | key: unknown | dlc:old-world-blues |
| Forbidden Zone dome (Old World Blues) | Repair 75, Science 50 or Speech 65 gets the dome's inhabitant to listen; the force field comes down only after the Sonic Emitter Upgrade quest | the add-on's quests | yes | | story |
| Divide warheads (Lonesome Road) | the Laser Detonator opens the warheads | the add-on's quests | yes | key: unknown beyond the detonator | late-game |
| Sunstone Tower bookshelf (Lonesome Road) | explosives | not stated | yes | holds a skill book | dlc:lonesome-road |
| Divide commissary terminals (Lonesome Road) | caps, for the three Red Glare upgrades; costs not read | the terminals | yes | key: unknown (cost) | dlc:lonesome-road |

_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Honest_Hearts, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons, https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:community-wiki]

### Add-on name pairs

| Pair | Distinction | tier |
|---|---|---|
| the Sierra Madre vs the Strip's casinos | the Sierra Madre is an add-on-only resort; the Villa is the town around it; neither is a Strip casino | dlc:dead-money |
| Hopeville and Ashton (Lonesome Road) vs the Mojave's vault and silo sites | the Divide places carry the same names but belong to the add-on only | dlc:lonesome-road |
| Little Yangtze vs other Yangtze names | a Big MT prison camp only | dlc:old-world-blues |
| Weathered 10mm pistol, Sturdy caravan shotgun, Broad machete, Mercenary's grenade rifle vs the base 10mm pistol, caravan shotgun, machete and grenade rifle | the four are pack-added variants of base weapon classes; the base weapons stay separate items | dlc:item-packs |
| Greased Lightning vs the base Hidden Valley wares | the power fist exists only with Gun Runners' Arsenal installed | dlc:gun-runners-arsenal |
| the duplicate ED-E in the Divide vs the Mojave ED-E | the duplicate cannot leave the Divide | dlc:lonesome-road |
| Dog (Dead Money companion) vs Rex | different characters | dlc:dead-money |
| the Sierra Madre, Zion Canyon, Big MT and the Divide | four different places with different rules (gear, companions, return) | progression |

_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal, https://fallout.fandom.com/wiki/Courier's_Stash, https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:community-wiki]

- Dry Wells, the Long 15 and the gate and boat to them (Lonesome Road map additions) share names with base-game places; whether they overlay those places is unverified.
_source: https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://fallout.fandom.com/de/wiki/Lonesome_Road_(Add-On) 2026-12-09 · capture: browser_fetch · confidence: low · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:lonesome-road_ [Hypothesis -- unverified]

## Chapter ↔ Zone Mapping

The game has no formal chapters. The stage names below are the guide's own, built from quest names that carry an achievement of the same name. The second research pass filled the early stages from the quest list; the order below is the quest-driven order, not a game feature.

| Stage | Zones | Notes |
|---|---|---|
| Prologue (Goodsprings) | goodsprings.doc-mitchell-house, goodsprings.town | the quest Ain't That a Kick in the Head; Hardcore mode becomes available just before the player first leaves Doc Mitchell's house |

_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements, https://fallout.fandom.com/wiki/Hardcore_mode 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

| Stage | Zones | Notes |
|---|---|---|
| Road to Vegas | primm.town, mojave-outpost, nipton.town, novac.town, boulder-city | the quest They Went That-a-Way passes through Primm, Nipton, Novac and Boulder City; the northern route holds cazadores and deathclaws; the quest can be skipped by walking straight to the Strip |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests, https://www.pcgames.de/Fallout-New-Vegas-Spiel-23097/Tipps/Fallout-New-Vegas-Komplettloesung-zum-Rollenspiel-inklusive-Tipps-und-Tricks-794799/ 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 2 languages]

The later stages (the Strip stage, the faction fork, the second battle at Hoover Dam and the ending slides) are story-tier and are recorded in `paths/faction_endgame.md` and `endings/ending_slides.md`.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_endings, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_quests 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:community-wiki]

A second battle at Hoover Dam is part of the main questline's last stage.
_source: https://fallout.fandom.com/wiki/Karma_(Fallout:_New_Vegas), https://game8.co/games/Fallout-New-Vegas/archives/454153 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game_ [Confirmed: 2 sources, 1 language]

**Editorial walkthrough order (a German walkthrough's 27 chapters).** A 2010 German walkthrough orders the base game as 27 chapters; the chapters are the editors' structure, not a game feature. The order is zone-level only (translated from: German).

| Chapter | Zone-id(s) | tier |
|---|---|---|
| 1 | goodsprings.town (with the cemetery and the Source camp; quests 1 to 9) | none |
| 2 | primm.town | progression |
| 3 | mojave-outpost | progression |
| 4 | novac.town | progression |
| 5 | camp-forlorn-hope | progression |
| 6 | cottonwood-cove | progression |
| 7 | boulder-city | progression |
| 8 | camp-guardian | progression |
| 9 | sloan | progression |
| 10 | vault-19 | progression |
| 11 | red-rock-canyon | progression |
| 12 | repconn-hq | progression |
| 13 | aerotech-office-park and ncr-sharecropper-farms | progression |
| 14 | camp-mccarran | progression |
| 15 | crimson-caravan-company | progression |
| 16 | freeside (quests 1 to 7) | progression |
| 17 | hidden-valley | progression |
| 18 | nellis-afb | progression |
| 19 | strip (21 quests across Gomorrah, Lucky 38, The Tops, Ultra-Luxe and the Vault 21 hotel) | progression |
| 20 | the-fort | story |
| 21 | hoover-dam | late-game |
| 22 | camp-golf | progression |
| 23 | bitter-springs | progression |
| 24 | camp-searchlight | progression |
| 25 | the-thorn | progression |
| 26 | jacobstown | progression |
| 27 | vault-3 | progression |

_source: https://www.pcgames.de/Fallout-New-Vegas-Spiel-23097/Tipps/Fallout-New-Vegas-Komplettloesung-zum-Rollenspiel-inklusive-Tipps-und-Tricks-794799/ 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:editorial-non-en]

## Optional Content

> **Cross-system dependency** -- see `dependencies.md` DEP-001.

> **Cross-system dependency** -- see `dependencies.md` PON-003.

> **Cross-system dependency** -- see `dependencies.md` PON-004.

> **Cross-system dependency** -- see `dependencies.md` PON-006.

> **Cross-system dependency** -- see `dependencies.md` SEQ-001.

| Name | Unlock condition | Access window | Parent zone | Recommended chapter | Failure mode |
|---|---|---|---|---|---|
| Hardcore achievement | Hardcore mode on continuously from just before leaving Doc Mitchell's house through the main questline | whole game; turning it off makes it unobtainable | whole game | Prologue | missable |
| Snow globe set | find all 7 base-game globes | whole game | seven base zones (see `items/collectibles.md`) | any | selling needs Mr. House alive |

_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas), https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · missable: yes_ [Single source -- verify · class:community-wiki]

| Name | Unlock condition | Access window | Parent zone | Recommended chapter | Failure mode |
|---|---|---|---|---|---|
| Wild Wasteland trait content (alien blaster, Holy Frag Grenade, Abilene Kid LE BB gun in Jimmy's well) | the trait is chosen at character creation | fixed at creation; it costs YCS/186 | various | creation | missable (the trait cannot be re-assigned without DLC) |
| Cram Opener | Camp McCarran, around the quest Three-Card Bounty | time-limited | camp-mccarran | early | missable |
| Dinner Bell | quest Bleed Me Dry (Deathclaw eggs) | open while the quest is open | The Thorn | any | always available while the quest is open |
| Pew Pew | 50 star bottle caps to Festus (quests A Valuable Lesson / The Legend of the Star) | always available | Sunset Sarsaparilla HQ | any | none |
| Casino bans | winning 2,500 chips at Vikki and Vance, 5,000 at Atomic Wrangler, 9,000 at Gomorrah, 10,000 at The Tops or 15,000 at Ultra-Luxe | per casino; the pages read describe no in-game undo | primm.town, freeside, strip | any | missable (a ban closes that casino's gambling) |
| Ranger Station Charlie safe | an "average" safe reachable only before the station is attacked | before the attack that follows speaking to the ranger in Novac | ranger-station-charlie | early | missable |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_traits, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325, https://strategywiki.org/wiki/Fallout:_New_Vegas/Gambling, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-se.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: easter-egg · spoiler: progression · missable: yes_ [Single source -- verify · class:community-wiki]

| Name | Unlock condition | Access window | Parent zone | Recommended chapter | Failure mode |
|---|---|---|---|---|---|
| Maria (9mm) | Benny carries it (The Tops, or The Fort if he was not killed in Ring-a-Ding-Ding) | cannot be obtained if Benny is crucified | the-fort | early main quest | missable |
| Blade of the East | carried by Legate Lanius in the final battle if siding NCR, Yes Man or House | final battle only | Hoover Dam (Legate's camp) | final stage | missable by faction choice |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: easter-egg · spoiler: story_ [Single source -- verify · class:community-wiki]

## Support Topology

### Save stations

Manual saves, quicksave and autosave exist on PC; quicksave and quickload are confirmed by two publications. Whether the pause menu allows saving anywhere, and whether any save is tied to resting, is not stated by any page read. The Saves path and file format are in `mechanics.md`.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://www.speedrun.com/fallout_nv/guides/6q5d0 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

Cautions: after a casino loss, loading a save triggers a 60-second anti-cheat wait. Failing the Force Lock on the Gobi Campaign rifle case loses the rifle unless an earlier save is loaded. A stealth foe at Brooks Tumbleweed Ranch disappears if the game is loaded after talking to him; the fix is to exit the game fully and reload.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Gambling, https://fallout.fandom.com/wiki/Gobi_Campaign_scout_rifle, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-nw.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]

### Beds, rented rooms and owned homes (rest and storage)

| Zone | Place | Access | Notes | tier |
|---|---|---|---|---|
| goodsprings | camper north of the Prospector Saloon | free | a mattress | none |
| goodsprings | Doc Mitchell's house | free | no beds; supplies | none |
| primm | sheriff's office bed (corpses beside it) | free | | none |
| novac | Dino Dee-lite motel room | 100 caps, or free at reputation Accepted | safe containers and a bed | none |
| freeside | Atomic Wrangler corner room | 10 caps, free after the quest Debt Collector, or after killing the man who holds the key | no safe storage | progression |
| strip | Lucky 38 presidential suite | after speaking to the owner | companions can be sent only here besides their home locations | progression |
| strip | Vault 21 hotel room | 100 caps, discounts to free at 30 vault suits | | progression |
| strip | Tops High Roller suite; Ultra-Luxe Bon Vivant suite | casino winnings (Bon Vivant: 11,250 chips) | | none |
| hidden-valley | Brotherhood safehouse | key from a leader after Still in the Dark | workbench and reloading bench | progression |
| freeside / north-west | Followers safehouse | Idolized with the Followers and accept their lead doctor's offer | key from the lead doctor | progression |
| ncr | NCR Ranger safehouse | Liked with the NCR; key from a colonel | containers are unsafe | progression |
| legion | Caesar's Legion safehouse | Liked with the Legion; key from a Legion officer | | progression |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing, https://www.gamebanshee.com/falloutnewvegas/locations/goodsprings.php, https://www.gamebanshee.com/falloutnewvegas/locations/primm.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]

| Zone | Place | Access | Notes | tier |
|---|---|---|---|---|
| strip | Tops presidential suite | after the quest Ring-a-Ding-Ding! | safe containers, no workbench | story |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing, https://fallout.fandom.com/wiki/Ring-a-Ding-Ding! 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:community-wiki]

Incidental beds (no ownership; "1 to 30+ beds"): Raul's Shack, Neil's Shack, the Goodsprings Source camp, Grub n' Gulp's makeshift bedding, Harper's shack (2), the Coyote Mine house (4), El Dorado Gas & Service (5), the Prospector's Den (10), Vault 19 (30+), the Mountain Shadows campground (3), and about 20 more rows. The Pip-Boy rest and wait rules were not read.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-e.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-w.php 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

### Fast-travel network

- A location becomes eligible once discovered and visited; there is no fast travel to undiscovered places. Over-encumbered blocks it unless the Long Haul perk is taken; sneaking lengthens the trip. The page says New Vegas is "identical" to Fallout 3 apart from time, and the Fallout 3 section lists blocks for being inside a location, in the air or near enemies; that transferred list is kept medium. Hardcore mode adds hunger, thirst and sleep cost to a trip. The Explorer perk marks all locations on the map.
_source: https://fallout.fandom.com/wiki/Fast_travel, https://www.speedrun.com/fallout_nv/guides/6q5d0 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- Location counts: the installed game holds 189 map markers in the base game: 186 on the main map, three of which are switched off until later in the game (Goodsprings Cemetery, Jimmy's Well, a ranger's corpse), and three outside it (the Strip's north gate, Vault 3, Miguel's Pawn Shop). Published counts: 190 marked locations (Fallout wiki), 184 fast-travel points (Game8), 189 numbered pins with 5 not shown on the world map (GameBanshee), 195 legend pins with 5 unmarked (Gamestegy).
_source: Data/FalloutNV.esm (installed game files), https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations, https://game8.co/games/Fallout-New-Vegas/archives/455442, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php, https://gamestegy.com/fallout-new-vegas/maps/mojave-wasteland 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]
- Two speedrun routes name these fast-travel targets: Goodsprings, Hidden Valley, Black Mountain, REPCONN, Aerotech, Primm, Nipton, Strip North Gate, Freeside North Gate, El Rey Hotel, North Vegas Square, Sunset Sarsaparilla HQ, The Thorn, Westside West Entrance, Camp Searchlight, Wolfhorn Ranch, Red Rock Canyon, Jacobstown, Toxic Dump Site, Gibson Scrap Yard, Black Rock Cave, El Dorado Substation and El Dorado Dry Lake.
_source: https://www.speedrun.com/fallout_nv/guides/40hhg, https://www.speedrun.com/fallout_nv/guides/6q5d0 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:forum]
- The monorail to the Strip needs NCR approval.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php, https://fallout.fandom.com/wiki/Ring-a-Ding-Ding! 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

### Hub access

| Hub | Role | Return route | tier |
|---|---|---|---|
| goodsprings.town | start town; a fast-travel point beside the general store; services, a mailbox and benches | fast travel | none |
| freeside / strip.north-gate | gateway; hub-spoke edge to the Strip | fast travel to "Strip North Gate" (route) | none |
| novac.town | mid-map town with a rentable room and a sniper perch | fast travel | none |
| hidden-valley, black-mountain, repconn, el-dorado-substation, the-thorn | route fast-travel anchors | fast travel | none |
| strip.lucky-38 | main-quest hub; penthouse suite | fast travel to the Strip | progression |
| hoover-dam | endgame hub | fast travel | late-game |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing, https://www.gamebanshee.com/falloutnewvegas/locations/novac.php, https://www.speedrun.com/fallout_nv/guides/6q5d0, https://www.speedrun.com/fallout_nv/guides/40hhg 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game_ [Single source -- verify · class:community-wiki]

## Locks and Keys

> **Cross-system dependency** -- see `dependencies.md` DEP-006.

> **Cross-system dependency** -- see `dependencies.md` DEP-008.

> **Cross-system dependency** -- see `dependencies.md` DEP-017.

> **Cross-system dependency** -- see `dependencies.md` PON-005.

Each row names its key or condition, or records "key: unknown" with its gap. "Visible before key?" is stated only where the source table gave it (a locked door seen before the key is known); otherwise "unknown (not stated)". A page's dead-NPC or dialogue-only marker on a key row could not be read, so "only if the NPC is dead" is not recorded. Zones with their own file also list their keys there.

| Lock location | Key or condition | Key source | Visible before key? | Notes | tier |
|---|---|---|---|---|---|
| repconn-hq Very Hard door and Q-35 modulator room | level-3 REPCONN card, or wall terminal (Science 100), or Lockpick 100 | REPCONN second-floor card printer, or a briefcase on the third floor | yes | the route picks the door at 50 and 100 | progression |
| vault-34 armory pulse gun case | Lockpick 100, or Colonel Blackwell's Key | filing cabinet in Pearl's barracks, Nellis AFB | yes | | progression |
| camp-searchlight Knock-Knock location (fire station) | fire station key | Logan, Camp Searchlight | yes | Logan can be looted; a Steam guide ties it to the quest Wheel of Fortune | progression |
| sealed sewers body (The Humble Cudgel) | Luke's Find | central sewers ("blind" Luke or "sweet" Jill) | yes (sealed entrance) | | progression |
| strip.lucky-38 lounge and presidential suite | Victor's permission after agreeing to help Mr. House | the Strip | yes | | progression |
| wins-hideout very hard safe (Vance's 9mm SMG) | Speech 55 for the combination, or Lockpick 100 (first pass also read Science 50 with Primm Slim) | wins-hideout | yes | | progression |
| gibson-scrap-yard garage metal box ("average") | Old Lady Gibson's key | the dead Gibson, Gibson scrap yard | yes | holds Thrust Control Modules | progression |
| primm: maintenance door and hotel gun cabinet | Bison Steve Maintenance Key; Worn Key | a table in a locked room; a convict | yes | | progression |
| jean-sky-diving locker ("average") | key | a table inside | yes | | none |
| nellis-afb.generator-building | Nellis Generator Key | the Master-at-Arms (Ant Misbehavin') | yes | | progression |
| hidden-valley bunker door | password, or Hidden Valley bunker key, or a "very hard" lock, or Veronica in the party | Ramos; dead Brotherhood patrols | yes | | progression |
| hidden-valley depot; self-destruct terminal | depot key (the bunker's vendor); three keycards | Torres; McNamara or Hardin, Taggart, Hardin or Ramos | yes | the self-destruct row is story-tier, see `nav/hidden-valley.md` | progression |
| strip.north-gate (Securitron gate) | 2,000 caps, or Counterfeit Passport, or Science 80, or Vegas Gate Key | Mick & Ralph's (Ralph) or Securitrons; Hadrian or the Drifter (quest Talent Pool) | yes | | progression |
| strip monorail | NCR "Liked" or a faction disguise | camp-mccarran | yes | | progression |
| strip.ncr-mp-hq cells and storage | NCR Embassy cell key; storage key | Captain Pappas's desk | yes | | progression |
| ncr-ranger-safehouse | key from Colonel Hsu, NCR Liked | camp-mccarran | yes | | progression |
| followers-safehouse (door; one skill book) | Followers safehouse key; Idolized and joined | old-mormon-fort (their lead doctor) | yes | the bedside-shelf detail was not found | progression |
| vault-19 red and blue sectors | red and blue key cards | the two vault staff named on the keys page | yes | | progression |
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325, https://www.speedrun.com/fallout_nv/guides/40hhg, https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php, https://www.gamebanshee.com/falloutnewvegas/locations/freeside.php, https://www.gamebanshee.com/falloutnewvegas/locations/hiddenvalley.php, https://www.gamebanshee.com/falloutnewvegas/locations/nellisairforcebase.php, https://www.gamebanshee.com/falloutnewvegas/locations/vault34.php 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

| Lock location | Key or condition | Key source | Visible before key? | Notes | tier |
|---|---|---|---|---|---|
| goodsprings: house south of Doc's, safe | a key | under pre-War money in the same bookcase | unknown (not stated) | | none |
| Lucky 38 VIP keycard (an item) | none (it is picked up) | a desk at Camp Golf (House Resort, first floor), or a desk at H&H Tools (top floor) | unknown (not stated) | the terminal it opens is in `nav/strip.md` | progression |
| nipton.town-hall basement | Worn Key | the Town Hall counter | unknown (not stated) | | none |
| ruby-hill-mine explosives crate | Worn Key | a female Jackal in the mine | unknown (not stated) | | progression |
| bloodborne-cave very hard gate | key | campfire in the cave | unknown (not stated) | | none |
| brewers-beer-bootlegging cellar and hard gun cabinet | two keys | a shelf by the cellar door; under a Big Book of Science | unknown (not stated) | | none |
| central sewers radiation-suit case; east-central gun cabinet | key; Worn Key | a dead prospector; a glowing one | unknown (not stated) | | progression |
| nellis-afb.train-tunnel | two "very hard" locks, no key named (an item named NellisTunnelKey exists with blank fields) | the train tunnel | yes | key: unknown for the item row (gap) | progression |
| strip.the-tops.presidential-suite, Benny's suite | keys from a figure or his corpse, and from the manager | the-tops | yes | story-tier rows, see `nav/strip.md` | story |
| strip.ultra-luxe members-only, kitchen, freezer, penthouse, investigator's room, Bon Vivant suite | keys from three staff; chips | ultra-luxe | unknown (not stated) | | progression |
| strip.gomorrah Zoara Club, two suites, office, utility room | keys | a pickpocket target; a manager; two suite keys with blank sources on the key page | unknown (not stated) | key: unknown for two room keys (gap) | progression |
| camp-mccarran control tower and confiscated-goods trunk | access code; trunk key | a captain or an MP (quests I Put a Spell on You, The White Wash) | unknown (not stated) | | progression |
| camp-forlorn-hope jail and storage shed | jail key; storage key | a guard (Medical Mystery); the quartermaster | unknown (not stated) | | progression |
| ncr-correctional-facility administration, visitors center, cell block B | three keys | three staff named on the keys page | unknown (not stated) | | progression |
| freeside: King's School doors, Silver Rush room, Cerulean tool cabinet, ruined store | five keys | listed on the keys page without a specific source | unknown (not stated) | key source unspecified (gap) | progression |
| freeside.atomic-wrangler cashier, storage, corner room | bank key; upstairs key; room key | two staff | yes | | progression |
| novac.dino-bite storeroom; motel rooms; Jeannie May's safe | storeroom key; room key; safe key | Cliff Briscoe; Jeannie May | yes | | progression |
| techatticup-mine storage | storage key | a miner (Anywhere I Wander) | unknown (not stated) | | progression |
| searchlight north gold mine hard gate | key | a dead prospector | unknown (not stated) | | none |
| black-mountain containers and the broadcast building's upper floor | equipment key; room key | a resident (Crazy, Crazy, Crazy) | unknown (not stated) | | progression |
| vault-3 maintenance and jail | maintenance key; fiend prisoner key | a resident (I Love Bananas) | unknown (not stated) | | progression |
| vault-22 cave door | cave door keycard | Vault 22 Common Areas | unknown (not stated) | | none |
| vault-21 (the Strip hotel): two rooms | passcards; dresser key | two staff | unknown (not stated) | | progression |
| repconn-test-site rooms, basement and jail | Davison's key; basement key; jail key | Davison; Jason Bright; the nightkin jailer | unknown (not stated) | | progression |
| casa-madrid: Saint James' room | room key | a Westside woman (The Coyotes) | unknown (not stated) | | progression |
| strip.lucky-38 penthouse inner sanctum terminal | Lucky 38 VIP keycard | the VIP keycard row in the first locks table above | unknown (not stated) | story-tier, see `nav/strip.md` | story |
| gun-runners gate | Gun Runners gate key | key: unknown (blank source on the keys page) | unknown (not stated) | gap | none |
| harland / the-thorn: Harland's key; the Thorn's cages key (Fight Night) | keys | key: unknown (blank cells) | unknown (not stated) | gap | progression |
| sloan, great-khans: Papa Khan's room; supply cache | Papa Khan's key; Great Khans supply cache key | Papa Khan; the supply cache's keeper | unknown (not stated) | | progression |
| cottonwood-cove prison gate; the Fort weapons footlocker | slave key; footlocker key | a Canyon Runner; a Legionary gate guard | unknown (not stated) | names the Legion's base, so tagged story | story |
| hoover-dam: dam key; saferoom key | Hoover Dam key; saferoom key | a President and an NCR assassin; offices desks | unknown (not stated) | late-game and story rows | story |
| strip tops-weapons-locker | Lockpick 100 (bank locker; equipment retrieval) | the-tops | unknown (not stated) | | progression |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php, https://fallout.fandom.com/wiki/Ring-a-Ding-Ding! 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:community-wiki]

| Lock location | Key or condition | Key source | Notes | tier |
|---|---|---|---|---|
| primm: Lucky's floor safe (Hard) | Lockpick 75 | none | in the Bison Steve Hotel, behind the gift shop counter | none |
| sniper's-nest (Cottonwood Cove area) Gobi Campaign rifle case (Very Hard) | Lockpick 100; no key; failing Force Lock removes the rifle | none | the container is named Gun Case | none |

_source: Data/FalloutNV.esm (installed game files), https://fallout.fandom.com/wiki/Lucky_(Fallout:_New_Vegas), https://www.gamebanshee.com/falloutnewvegas/locations/primm.php, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325, https://www.speedrun.com/fallout_nv/guides/40hhg, https://strategywiki.org/wiki/Fallout:_New_Vegas/Unique_Weapons, https://fallout.fandom.com/wiki/Gobi_Campaign_scout_rifle 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]

Keycards on the keys page: the Elder's, Head Scribe's and Head Paladin's (self-destruct), Jenny Millet's, REPCONN second and third floor, Lucky 38 VIP, the Blue and Red sector cards, and the Vault 22 cave door card.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]

## Name pairs that share words but are different places

| Pair | Distinction | tier |
|---|---|---|
| The Strip vs Freeside vs North Vegas Square vs Westside vs "New Vegas" | the Fallout wiki treats "New Vegas" as the umbrella; the Strip is walled off from Freeside by a gate | none |
| Lucky 38 (tower) vs The Tops vs the Vault 21 hotel vs a vault | Vault 21 is a hotel on the Strip; the five map vaults are 3, 11, 19, 22 and 34 | none |
| Hoover Dam vs Boulder City vs Boulder Beach Campground vs Lake Mead and Lake Las Vegas | separate map entries | progression |
| Camp McCarran, Camp Golf, Camp Forlorn Hope, Camp Searchlight, Camp Guardian, the Legion raid camp, four Powder Ganger camps, a Great Khan encampment | all camp-named, different factions and positions | progression |
| Mojave Outpost vs the Mojave Wasteland vs Mojave Drive-in vs the Mojave Express office | different places and a courier company | progression |
| Nelson (a Legion town) vs Nellis Air Force Base (Boomers) | one letter apart | progression |
| Hidden Valley (Brotherhood bunker) vs Hidden Supply Cave vs a hidden cazador nest vs the abandoned Brotherhood bunker vs the Brotherhood safehouse | five different places | progression |
| REPCONN Headquarters vs REPCONN Test Site | two sites | none |
| Searchlight gold mines vs Camp Searchlight | the mines are separate map entries | none |
| Dead Wind Cavern vs Dead Money (an expansion); The Devil's Throat vs The Devil's Gullet | names that share words | none |
| Sunset Sarsaparilla Headquarters vs the billboard vs the sunken truck vs the Star Bottle Caps | four different things | none |
| Gun Runners (a vendor site) vs Gun Runners' Arsenal (an item pack) vs the Gun Runners gate key | three different things | progression |
| Vault 34 (north-east) vs Vault 3 (west) | a GameBanshee pin text for Vault 34 reads "Vault 23", a typo on that page | none |
| The Strip North Gate (Strip) vs Freeside's north and east gates | the first is the Securitron gate onto the Strip, the others lead from the wasteland into Freeside | none |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations, https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-e.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-se.php, https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://www.speedrun.com/fallout_nv/guides/6q5d0 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]
