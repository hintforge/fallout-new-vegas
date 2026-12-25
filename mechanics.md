# Fallout: New Vegas -- Mechanics Reference

**status:** research-integrated
**last_reconciled:** 2026-12-24
**research_run:** first pass 2026-12-08, gear pass 2026-12-09 (single researcher each)
<!-- zipper 2026-12-09: accepted as design -- the fame, infamy and karma sections here hold the full rules and tables; `reputation/fame-infamy.md` and `reputation/karma.md` are the reputation-class entity summaries that point back here. Both ways are cross-referenced; do not merge. -->

Core game-system rules read in the first research pass. VATS, damage, difficulty, extra Hardcore rules and weapon condition are in the gear section before Sources. **Not yet covered:** the full barter formula (no page read). Character tables (SPECIAL, skills, traits, perks) are in `items/abilities.md`.

## Combat basics

- Weapon damage = base x (100 + skill)/200 for non-unarmed weapons, so skill 0 does half damage and skill 100 does full damage. Perks that add attack damage apply after the target's Damage Threshold.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skills, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Damage Resistance is a percentage applied before Damage Threshold; Damage Threshold is subtracted from the damage. Armor, perks and implants raise Damage Threshold; Kamikaze, Med-X, Slasher, Battle Brew and clothing alter Damage Resistance.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_SPECIAL 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

## Skill checks and speech

- Skill checks in dialogue are score-based, not chance-based: the skill either meets the minimum or it does not. Failing options are shown in red, and the experience reward scales with the difficulty of the check.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skills, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Examples of check values: Explosives 25 with Easy Pete in the quest Ghost Town Gunfight; Barter 50 for the Mysterious Magnum during the quest Talent Pool.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skills, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]
- Speech 55 gives the combination to the Wins' safe (Vance's 9mm SMG).
_source: https://steamcommunity.com/sharedfiles/filedetails/?id=200499325 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: easter-egg · spoiler: progression_ [Single source -- verify · class:community-wiki]

## Hardcore mode

> **Cross-system dependency** -- see `dependencies.md` PON-001: turning Hardcore mode off makes the Hardcore achievement unobtainable for the playthrough.

> **Cross-system dependency** -- see `dependencies.md` DEP-014.

> **Cross-system dependency** -- see `dependencies.md` DEP-015.

Hardcore is switched on in the options just before the player first leaves Doc Mitchell's house, and the needs do not scale if the game's timescale is changed. The unpatched game can stop leveling, and the Hardcore meters can vanish.

- Stimpaks and RadAway heal over time instead of at once. Doctor's bags heal limbs partly or fully (one limb fully). Limbs otherwise heal only by a doctor, certain beds, a healing poultice, a weapon binding ritual, the Old World Blues Auto-Doc (DLC) or Hydra.
- Ammo has weight, companions can die, and fast travel is allowed but adds needs. Raw meat has penalties unless cooked at a campfire.
_source: https://fallout.fandom.com/wiki/Hardcore_mode 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

Three meters rise over game time and cost stats at thresholds of 200, 400, 600 and 800; reaching 1000 is death. Growth is about 12 per hour for water (H2O), 4.75 per hour for food and 2.4 per hour for sleep.

| Meter | at 200 | at 400 | at 600 | at 800 |
|---|---|---|---|---|
| H2O | -1 END | -1 PE, -2 EN | -2 PE, -1 IN, -3 EN | -2 PE, -3 EN, -2 AG, -1 IN |
| FOOD | -1 ST | -2 ST, -1 CH | -3 ST, -1 PE, -2 CH | -3 ST, -2 PE, -2 CH |
| SLEEP | -1 AG | -1 IN, -2 AG | -2 IN, -1 EN, -3 AG | -2 IN, -2 EN, -3 AG |

_source: https://fallout.fandom.com/wiki/Hardcore_mode 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

The designer Joshua Sawyer is quoted on the wiki as calling Hardcore "basically" a copy of the survival loop in S.T.A.L.K.E.R.: Call of Pripyat.
_source: https://fallout.fandom.com/wiki/Hardcore_mode 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: lore · spoiler: none_ [Single source -- verify · class:community-wiki]

## Reputation: fame and infamy

> **Cross-system dependency** -- see `dependencies.md` DEP-004: wearing a faction's armor as a disguise sets that faction's reputation to Neutral while it is worn.

> **Cross-system dependency** -- see `dependencies.md` DEP-020.

Fame and Infamy are separate pools per faction or town, each with levels 0 to 3. Titles run from Neutral, Accepted, Liked and Idolized for fame to Vilified and Wild Child for infamy. A reputation change is worth 1, 2, 4, 7 or 12 points depending on the deed. The points needed to reach levels 1 / 2 / 3:

| Group | Level 1 / 2 / 3 |
|---|---|
| Boomers | 8 / 25 / 50 |
| Brotherhood of Steel | 3 / 10 / 20 |
| Caesar's Legion | 15 / 50 / 100 |
| Followers of the Apocalypse | 8 / 25 / 50 |
| Great Khans | 5 / 15 / 30 |
| Powder Gangers | 5 / 15 / 30 |
| NCR | 12 / 40 / 80 |
| White Glove Society | 2 / 5 / 10 |
| Freeside | 11 / 35 / 70 |
| Goodsprings | 3 / 8 / 15 |
| Novac | 3 / 10 / 20 |
| Primm (listed but unused) | 5 / 15 / 30 |
| The Strip | 6 / 20 / 40 |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_reputations 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · entity: fame-infamy, boomers, brotherhood-of-steel, caesars-legion, followers-of-the-apocalypse, great-khans, powder-gangers, ncr, white-glove-society · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see reputation/fame-infamy.md for full summary
> see factions/boomers.md for full summary
> see factions/brotherhood-of-steel.md for full summary
> see factions/caesars-legion.md for full summary
> see factions/followers-of-the-apocalypse.md for full summary
> see factions/great-khans.md for full summary
> see factions/powder-gangers.md for full summary
> see factions/ncr.md for full summary
> see factions/white-glove-society.md for full summary

Faction consequences, offers and deeds (gear pass) are on the faction pages and in `reputation/fame-infamy.md`; the relationship table is in `factions/index.md`.

- Eight factions have fame and infamy tracks (Boomers, Brotherhood of Steel, Caesar's Legion, Followers of the Apocalypse, Great Khans, Powder Gangers, NCR, White Glove Society), plus four settlements (Freeside, Goodsprings, Novac, The Strip).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_reputations 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: fame-infamy · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see reputation/fame-infamy.md for full summary
- Wearing a faction's armor as a disguise resets that faction's reputation to Neutral while it is worn.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_reputations 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · entity: fame-infamy · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see reputation/fame-infamy.md for full summary
- A reputation cannot be removed except by the NCR and Caesar's Legion resets that two named characters can trigger, and by paid rumours from James Garret in Freeside (250 or 500 caps, repeatable; 1,000 caps, once).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_reputations 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: fame-infamy · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see reputation/fame-infamy.md for full summary
- The two characters who can reset the NCR and Legion reputations are Mr. House and Benny (the reset is a consequence of a story choice).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_reputations 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · entity: mr-house, fame-infamy · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see npcs/mr-house.md for full summary
> see reputation/fame-infamy.md for full summary

## Karma

> **Cross-system dependency** -- see `dependencies.md` PON-002.

> **Cross-system dependency** -- see `dependencies.md` DEP-018.

Karma is a scale from -1000 to +1000 that starts at 0: Very Good 750 and up, Good 250 to 749, Neutral -249 to 249, Evil -250 to -749, Very Evil -750 and below. Each level has titles by level range (level 1: Samaritan for good, Drifter for neutral, Grifter for evil; at level 30 and above: Messiah, True Mortal, Devil).
_source: https://fallout.fandom.com/wiki/Karma_(Fallout:_New_Vegas) 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · entity: karma · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see reputation/karma.md for full summary

| Action | Karma | Note |
|---|---|---|
| Theft | -5 per container activation | |
| Hacking an owned terminal | -1 per attempt | |
| Very evil kills | +100 | |

_source: https://fallout.fandom.com/wiki/Karma_(Fallout:_New_Vegas) 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · entity: karma · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see reputation/karma.md for full summary

| Action | Karma | Note |
|---|---|---|
| Giving Med-X to Boxcars | +20 to +50 (up to +100 if he is killed) | |
| Wiping out Vault 19's criminals | gain | amount not captured |
| Killing feral ghouls | +100 | the wiki flags this value as overdue for verification |
| Freeing the Vault 3 prisoners | gain | amount not captured |
| Taking bribes in the quest Medical Mystery | loss | amount not captured |

_source: https://fallout.fandom.com/wiki/Karma_(Fallout:_New_Vegas) 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: karma · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see reputation/karma.md for full summary

| Action | Karma |
|---|---|
| Killing or disabling Mr. House | -50 |
| Crucifying Benny | loss (amount not captured) |
| Ending slides: the slide after the winner changes by Karma (Good, Neutral, Bad) | no point value |

_source: https://fallout.fandom.com/wiki/Karma_(Fallout:_New_Vegas), https://fallout.fandom.com/wiki/Fallout:_New_Vegas_endings 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · entity: karma, mr-house · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see reputation/karma.md for full summary
> see npcs/mr-house.md for full summary

- Cass leaves the party for good over bad Karma, after two warnings: the first at -100, the second at -175, and she goes at -250.
_source: Data/FalloutNV.esm (installed game files), https://fallout.fandom.com/wiki/Karma_(Fallout:_New_Vegas) 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: cass · entity-status: party_ [Single source -- verify · class:datamining]
> see npcs/cass.md for full summary
> see reputation/karma.md for full summary

## Companions

- There are eight base-game companions (Game8's and Gamestegy's counters agree, and the eight companion perks match): Arcade Gannon, Cass, Craig Boone, ED-E, Lily Bowen, Raul Tejada, Rex and Veronica Santangelo. Recruitment places are in `items/abilities.md`.
_source: https://game8.co/games/Fallout-New-Vegas/archives/454153, https://gamestegy.com/fallout-new-vegas/maps/mojave-wasteland, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 3 sources, 1 language]
- Companion Nerve is the player's Charisma x 5 percent bonus to companion damage and defense. In Hardcore mode companions can die. Ferocious Loyalty and Spray and Pray are the perks that touch companions.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_SPECIAL, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

## Economy and barter

- Barter 70 opens two perks; skill books and magazines are sold by merchants; Fortune Finder gives more caps from stockpiles; snow globes sell for 2,000 caps each; implants cost 4,000 to 12,000 caps. The full barter formula was not read.
_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas), https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

## Saves, autosaves and the .fos save format

- Saves are `.fos` files in `%USERPROFILE%\Documents\My Games\FalloutNV\Saves\`; autosaves and quicksaves keep a `.bak` of the previous save. The header (player name, level, location and play time) can be read without parsing the rest of the file. The byte layout is documented in the local-only `save_schema.md`, not in this file.
_source: https://fallout.fandom.com/wiki/FOS_file, https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- Quicksave and quickload exist on PC (console players lack quicksave); after a casino loss, loading a save triggers a 60-second anti-cheat wait. Whether the pause menu allows saving anywhere, or whether any save is tied to resting, is not stated by any page read.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://www.speedrun.com/fallout_nv/guides/6q5d0, https://strategywiki.org/wiki/Fallout:_New_Vegas/Gambling, https://mlwgames.com/news/443/how-to-win-the-who-broke-the-bank-achievement-in-fallout-new-vegas 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- Fast travel needs the destination to be discovered and visited (see `nav/architecture.md`, Fast-travel network). A practice console command, `tmm 1`, marks all locations as discovered; the source does not say whether it affects achievements.
_source: https://fallout.fandom.com/wiki/Fast_travel, https://www.speedrun.com/fallout_nv/guides/6q5d0 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:forum]

## Achievement triggers (counters and flags)

Triggers are paraphrased, never copied from the platform. The quest-named achievements are in `achievements.md`; this section holds the 29 that were resolved here. None has a missable window except Hardcore. Hidden status is unknown for all of them.

- New Kid: reach level 10.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: new-kid · achievement-hidden: unknown · trigger_type: progression_ [Confirmed: 2 sources, 1 language]
- Up and Comer: reach level 20.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: up-and-comer · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- The Boss: reach the base-game level cap, 30.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: the-boss · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Ol' Buddy Ol' Pal: recruit one companion.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: ol-buddy-ol-pal · achievement-hidden: unknown · trigger_type: discovery_ [Confirmed: 2 sources, 1 language]
- The Whole Gang's Here: recruit every companion (the eight base-game companions).
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: the-whole-gangs-here · achievement-hidden: unknown · trigger_type: collection_ [Confirmed: 2 sources, 1 language]
- Crafty: craft 20 items.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: crafty · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Mod Master (some lists call it Mod Machine): install 20 weapon mods.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: mod-machine · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Walker of the Mojave: discover 50 locations.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: walker-of-the-mojave · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Master of the Mojave: discover 125 locations. Whether locations marked by the Explorer perk count as discovered is not stated.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: master-of-the-mojave · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Globe Trotter: find all seven base-game snow globes (selling them to Jane is not required; DLC globes do not count). Locations are in `items/collectibles.md`.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements, https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas) 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: globe-trotter · achievement-hidden: unknown · trigger_type: collection_ [Confirmed: 2 sources, 1 language]
- You Run Barter Town: sell goods worth 10,000 caps in total.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: you-run-barter-town · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Blast Mastery: deal 10,000 damage with energy weapons.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: blast-mastery · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Love the Bomb: deal 10,000 damage with explosives.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: love-the-bomb · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Lead Dealer: deal 10,000 damage with guns.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: lead-dealer · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- No Tumbler Fumbler: pick 25 locks.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: no-tumbler-fumbler · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Stim-ply Amazing: heal 10,000 HP using stimpaks (Hardcore changes stimpaks to heal over time).
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: stim-ply-amazing · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- New Vegas Samurai: deal 10,000 melee damage.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: new-vegas-samurai · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Jury Rigger: repair 30 items.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: jury-rigger · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Hack the Mojave: hack 25 terminals.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: hack-the-mojave · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Artful Pocketer: make 50 successful pickpockets.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: artful-pocketer · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Outstanding Orator: pass 50 speech challenges.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: outstanding-orator · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Desert Survivalist: heal 10,000 HP with food.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: desert-survivalist · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Old-Tyme Brawler: deal 10,000 unarmed damage.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: old-tyme-brawler · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Know When to Fold Them: win 3 Caravan games.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: know-when-to-fold-them · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- One Armed Bandit: make 10 slot-machine spins.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: one-armed-bandit · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Little Wheel: make 10 roulette spins.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: little-wheel · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Double Down: play 10 blackjack hands.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: double-down · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Caravan Master: win 30 Caravan games.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: caravan-master · achievement-hidden: unknown · trigger_type: threshold_ [Confirmed: 2 sources, 1 language]
- Hardcore: finish the game from start to finish in Hardcore mode. Hardcore must be switched on just before leaving Doc Mitchell's house and stay on through the main questline; turning it off makes the achievement unobtainable for that playthrough, and saves moved to another PC may not register it.
_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: hardcore · achievement-hidden: unknown · trigger_type: mastery · missable: yes_ [Confirmed: 3 sources, 1 language]

## VATS, damage, difficulty, Hardcore additions and condition (gear pass, 2026-12-09)

Every statement below is wiki or guide prose; no datamined value (game data, xEdit) was read.

### VATS

- VATS targets six limbs, at the cost of Action Points; the page calls it "mostly unchanged in principle from Fallout 3".
_source: https://fallout.fandom.com/wiki/V.A.T.S., https://fallout.fandom.com/wiki/Fallout:_New_Vegas_combat 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Changes from Fallout 3, as the page states them: every melee weapon can execute a special attack (needs Melee Weapons 50); unarmed weapons gain Uppercut and Stomp at Unarmed 50 and Cross at Unarmed 75, each costing 20 AP regardless of the weapon used.
_source: https://fallout.fandom.com/wiki/V.A.T.S., https://fallout.fandom.com/wiki/Fallout:_New_Vegas_combat 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Base melee and unarmed damage (except thrown melee) is automatically doubled in VATS (the combat formula sets the Power factor to 2 for any non-sneak VATS melee or unarmed attack); the player takes 75% damage in VATS instead of 10% ("Dying in V.A.T.S. is a very real possibility"); the VATS critical-chance bonus is 5% instead of 15%; VATS no longer adds extra weapon degradation (4x in Fallout 3); non-targeted enemies are slowed less.
_source: https://fallout.fandom.com/wiki/V.A.T.S., https://fallout.fandom.com/wiki/Fallout:_New_Vegas_combat 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- SegmentNext adds that the super sledge special attack costs 10 extra AP.
_source: https://segmentnext.com/fallout-new-vegas/items/weapons 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]
- The 95% hit-chance cap ("essentially 100%") sits in the page's Fallout 3 section; for New Vegas the page says only "mostly unchanged", so the cap is assumed, not stated. Distance, visibility of the body part and combat skill set the percentage (Fallout 3 section).
_source: https://fallout.fandom.com/wiki/V.A.T.S. 2026-12-09 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Hypothesis -- unverified]
- Related perks (names only): Action Boy/Girl, Center of Mass, Commando, Concentrated Fire, Enhanced Sensors, Grim Reaper's Sprint, Gunslinger, Math Wrath, Miss Fortune, Mysterious Stranger, Nerves of Steel, Paralyzing Palm, Plasma Spaz, Sniper (two add-on perks that the earlier text listed here are now in `items/abilities_dlc.md`).
_source: https://fallout.fandom.com/wiki/V.A.T.S. 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Mines show 0% in VATS and thrown grenades can be shot in the air (the page's Fallout 3 section; not confirmed for New Vegas). Enemies move slower in VATS.
_source: https://fallout.fandom.com/wiki/V.A.T.S. 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Iron sights reduce weapon sway, and crouching also reduces sway.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_combat 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- A Strength shortfall widens the spread of firearms, with no penalty for melee or unarmed weapons; the Weapon Handling perk lowers Strength requirements by 2.
_source: https://segmentnext.com/fallout-new-vegas/items/weapons, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- A skill below a weapon's requirement has a penalty setting of its own in the game (0.01 per point, next to 0.025 per missing Strength point), so SegmentNext's statement that a shortfall does nothing does not fit the game files. How the game applies it (sway, spread or V.A.T.S.) is not written there.
_source: Data/FalloutNV.esm (installed game files), https://segmentnext.com/fallout-new-vegas/items/weapons 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]
- Not covered by any page read: the AP pool formula, AP regeneration, range and cover effects, crippling numbers, the critical meter and Luck, and the hit-chance cap for this game.

### Damage, Damage Threshold and Damage Resistance

- The wiki formula ("not to be taken as 100% accurate"): Dam = Dmg x Skill x Cond x Power + Bonus, with Skill from 0.5 to 1, Cond from 0.5 to 1 and Power 2 for melee and unarmed power attacks and non-sneak VATS melee and unarmed. Damage after armour: Dam_adj1 = (Dam x Special + isCrit x CritDmg x CritPerks) x DR; DT_adj = max(0, DT x AmmoDTmult - AmmoDT); Dam_adj2 = max(Dam_adj1 x 0.2, Dam_adj1 - DT_adj), so Damage Threshold cannot cut damage below 20%. Final damage = Dam_adj2 x SneakAttack (x2 ranged, x5 melee and unarmed) x location x ammo x difficulty multiplier x perks x chems. DR runs from 1 to 0.15 and stacks multiplicatively with other resistance types. This agrees with the guide's rule that Damage Resistance applies before Damage Threshold (same wiki).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_combat 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

### Difficulty

| Level (menu label as written by the sources) | Damage to the Courier | Damage by the Courier | Source |
|---|---|---|---|
| Very Easy | x0.5 | x2.0 | StrategyWiki; SuperCheats (enemy 50% / player 200%) |
| Easy | x0.75 | x1.5 | |
| Normal | x1 | x1 | |
| Hard | x1.5 | x0.75 | |
| Very Hard | x2 | x0.5 | |

_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Gameplay, https://www.supercheats.com/guides/fallout-new-vegas/game-difficulty-hardcore-mode 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- The multiplier the Courier deals at the ends of the range (x2 on Very Easy, x1 on Normal, x0.5 on Very Hard) also agrees with the Fallout wiki combat page. The setting can be changed at any time, back and forth. The pages read do not say whether it applies to followers, whether it changes experience, barter, enemy health or loot, or whether menu labels differ by platform.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Gameplay, https://www.supercheats.com/guides/fallout-new-vegas/game-difficulty-hardcore-mode, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_combat 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 3 sources, 1 language]

### Hardcore mode: additions

- Hardcore is chosen at the last prompt just before the player leaves Doc Mitchell's house for the first time (PC Gamer calls it a character-creation question).
_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://www.gamerguides.com/fallout-new-vegas/guide/introduction/guide-information/hardcore-mode-blues, https://strategywiki.org/wiki/Fallout:_New_Vegas/Gameplay 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 3 sources, 1 language]
- Turning Hardcore off and on: the game's own message says you may turn Hardcore mode on or off at any time in the Gameplay menu, and that the special reward needs it active from the start through the end of the main storyline.
_source: Data/FalloutNV.esm (installed game files), https://fallout.fandom.com/wiki/Hardcore_mode, https://www.supercheats.com/guides/fallout-new-vegas/game-difficulty-hardcore-mode 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]
- Stimpaks, super stimpaks and RadAway heal over time; stimpaks take several seconds and cannot heal crippled limbs.
_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://www.pcgamer.com/fallout-new-vegas-hardcore-mode-survival-guide/, https://www.gamerguides.com/fallout-new-vegas/guide/introduction/guide-information/hardcore-mode-blues 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 3 sources, 1 language]
- Doctor's bags heal all limbs partially or individual limbs fully. Limbs otherwise heal at a doctor (50 to 100 caps at Goodsprings per PC Gamer; 50 caps for a full healing per Gamer Guides), in an owned bed with the Well Rested perk, with a healing poultice or the weapon binding ritual (expansion items), at the Auto-Doc (expansion) or with Hydra.
_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://www.pcgamer.com/fallout-new-vegas-hardcore-mode-survival-guide/, https://www.gamerguides.com/fallout-new-vegas/guide/introduction/guide-information/hardcore-mode-blues 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 3 sources, 1 language]
- Sleeping in any bed no longer heals limbs.
_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://strategywiki.org/wiki/Fallout:_New_Vegas/Gameplay 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- Companions can die; they still heal without stimpaks after battle.
_source: https://fallout.fandom.com/wiki/Hardcore_mode 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Meter scale: penalties come in steps and death at 1000.
_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://www.gamerguides.com/fallout-new-vegas/guide/introduction/guide-information/hardcore-mode-blues 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- The first meter threshold is 200 (GameStar's mod change list moves it "from 200 to 400").
_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://www.gamestar.de/artikel/fallout_new_vegas,2563454.html 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 2 languages]
- StrategyWiki converts the meters to real time: every 33.3 real minutes without water, 83.3 without food and 2.7 hours without sleep advances the penalty by one step (the page does not state the game-to-real-time ratio it used). The wiki's per-hour rates (water 12, food 4.75, sleep 2.4) are consistent with these at the default timescale of 30; that is this guide's own arithmetic, not a second source.
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Gameplay 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Pip-Boy radiation penalties: 200 -1 END; 400 -2 END, -1 AGL; 600 -3 END, -2 AGL, -1 ST; 800 -3 END, -2 AGL, -2 ST; 1000 death.
_source: https://www.gamerguides.com/fallout-new-vegas/guide/introduction/guide-information/hardcore-mode-blues 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]
- Fast travel is allowed but raises dehydration, starvation and sleep deprivation, as waiting and sleeping do. The game's help text says it stops you if the trip would kill you. Gamer Guides says fast travel also heals hit points.
_source: Data/FalloutNV.esm (installed game files), https://fallout.fandom.com/wiki/Hardcore_mode, https://www.gamerguides.com/fallout-new-vegas/guide/introduction/guide-information/hardcore-mode-blues 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]
- Raw meat applies debuffs; cooking at a campfire removes them; drinking at a water source satisfies thirst; dirty water adds radiation. The electric hot plate is an expansion-area station.
_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_consumables 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Items that change under Hardcore: Them's Good Eatin' (food drops that heal instantly); the Survival skill (food and water effects); Hydra heals limbs over time.
_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://www.gamerguides.com/fallout-new-vegas/guide/introduction/guide-information/hardcore-mode-blues 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- PC Gamer recommends Toughness, Lifegiver, Adamantium Skeleton, Strong Back, Pack Rat, Cannibal, Ghastly Scavenger and Spray & Pray for Hardcore; Gamer Guides recommends tagging Survival and raising it to 80.
_source: https://www.pcgamer.com/fallout-new-vegas-hardcore-mode-survival-guide/, https://www.gamerguides.com/fallout-new-vegas/guide/introduction/guide-information/hardcore-mode-blues 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]
- The only Hardcore achievement is "Hardcore" ("Beat the game on Hardcore mode", Gold, 100); the page says there is no other reward.
_source: https://fallout.fandom.com/wiki/Hardcore_mode 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Known bugs (page): the Hardcore meters sometimes vanish (toggling off and on resets them to 0); transferring a save to a new PC may stop the achievement registering.
_source: https://fallout.fandom.com/wiki/Hardcore_mode 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Hardcore weight per round of ammunition is in `items/ammo.md`.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_ammunition 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

### Weapon condition and repair

- The damage formula has a condition modifier running from 0.5 to 1.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_combat 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- SegmentNext: a weapon does full damage from 100 percent down to 75 percent condition, then loses damage in a straight line to half at zero condition. Weapons jam more while reloading at low condition (Gamer Guides). The effect on spread is not stated.
_source: https://segmentnext.com/fallout-new-vegas/items/weapons, https://www.gamerguides.com/fallout-new-vegas/guide/introduction/guide-information/hardcore-mode-blues 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]
- Damaged armour protects against less damage (stated qualitatively; no numbers on any page read).
_source: https://game8.co/games/Fallout-New-Vegas/archives/456468, https://www.gamerguides.com/fallout-new-vegas/guide/introduction/guide-information/hardcore-mode-blues 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- SegmentNext: each shot takes "a flat 0.2" off the item's condition, changed by the ammo (surplus rounds 3x, max-charge cells 2.5x). VATS adds no extra wear.
_source: https://segmentnext.com/fallout-new-vegas/items/weapons, https://fallout.fandom.com/wiki/V.A.T.S. 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]
- Repairing with a matching item: "You must have a similar item to the one being repaired to be able to salvage the former for parts (consuming it)"; the Repair skill raises efficiency ("You can repair your equipment to its best condition even without investing in Repair, but it takes more materials").
_source: https://www.gamerguides.com/fallout-new-vegas/guide/introduction/guide-information/hardcore-mode-blues, https://game8.co/games/Fallout-New-Vegas/archives/456468 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]
- The Weapon repair kit repairs the equipped weapon based on the Repair skill. Clothing, hats and eyewear cannot be repaired by repair merchants; the Jury Rigging perk (Repair 90, level 14) repairs any item with similar items.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_consumables, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_armor_and_clothing, https://game8.co/games/Fallout-New-Vegas/archives/456468 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- SegmentNext's repairers page names nine people; Mick has a Repair skill of 75.
_source: https://segmentnext.com/fallout-new-vegas/items/weapons 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]
- Not covered by any page read: vendor repair prices, the lists of which weapons share repair stock, and the numeric repair formula.

## Add-on enemies, hazards, mechanics and builds

What the four story add-ons put in the way of the player and what they reward. Entry rules and quest order are in the per-add-on files under `nav/`.

### Enemies and hazards

- Dead Money: ghost people (harvester, seeker and trapper types, and hunters; ghosts revive unless dismembered or disintegrated), security holograms, automated turrets and radroaches. Hazards: the Cloud, the collar signals from radios and speakers, traps and bear traps. A challenge asks for 10 kills each of three ghost-people types. No faction with a tracked reputation.
_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/pl/wiki/Krwawa_Forsa 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:community-wiki]
- Honest Hearts: giant cazadores, green geckos (young and giant), giant spore plants, a White Legs mongrel, yao guai (cub, giant, and a named ghost one) and Zion mantises (nymph, giant). The tribes and their reputation rule are in `factions/zion-tribes.md`.
_source: https://fallout.fandom.com/wiki/Honest_Hearts 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:honest-hearts_ [Single source -- verify · class:community-wiki]
- Old World Blues: lobotomites, robo-scorpions (a giant X-42), cazadores (Specimen 73), cyberdogs, a deathclaw named Stripe, night stalkers, spore plants and carriers, bloatflies, Mister Gutsy Mk3 to Mk5, Mister Orderly, securitrons, a sentry bot named Ultimo, robobrains and X-8 test subjects. Some enemies challenge a level 30 or higher courier. The Think Tank doctors are Doctor 0, Doctor 8, Borous, Dala and Klein; the Sink appliances act as characters.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:community-wiki]
- Old World Blues, story tier: the dome's inhabitant Mobius, a foe called Super-Ego, and Y-17 trauma harness corpses.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:community-wiki]
- Lonesome Road: tunnelers (hulking, venomous, and a queen), Marked Men (hunters, marauders, ravagers and scouts, with irradiated variants), the deathclaw Rawr, sentry bots and eyebots; named characters Royez, Gaius Magnus, Blister, Bonesaw, Beast, Blade and Martin Retslaf (the last one's role is not stated).
_source: https://fallout.fandom.com/wiki/Lonesome_Road_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:lonesome-road_ [Single source -- verify · class:community-wiki]
- Gun Runners' Arsenal: a developer quote says the ammo subtypes are not dropped in the world, so the ammo subsystem stays optional.
_source: https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:gun-runners-arsenal_ [Single source -- verify · class:community-wiki]

### What each add-on rewards (build notes)

- Dead Money rewards skill checks (Speech, Explosives, Science, Barter) and scavenging; ammo and repair material is scarce; stat-boosting items and Endurance matter because healing is mostly snack food. Because weapons are confiscated, character stats (Energy Weapons for the add-on's own rifle) matter more than carried gear.
_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/de/wiki/Dead_Money, https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:dead-money_ [Confirmed: 2 sources, 1 language]
- Honest Hearts rewards Survival (crafting, weather, campfire sleep), Guns (the .45 Auto weapons) and Unarmed or Melee (the war club and gauntlet), and it has a weight limit on the crossing.
_source: https://fallout.fandom.com/wiki/Honest_Hearts 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:honest-hearts_ [Single source -- verify · class:community-wiki]
- Old World Blues: implants and the Brainless, Heartless and Spineless swaps change durability (head, torso, poison); Logan's Loophole trades the add-on's level cap for chem benefits; the recommended level is 15 and up but enemies scale.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues_ [Confirmed: 2 sources, 1 language]
- Lonesome Road has the highest recommended level and wants a high-level character (Explosives 100 for its rocket launcher); the perk for going without a companion rewards the lone courier.
_source: https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:lonesome-road_ [Confirmed: 2 sources, 1 language]
- Lonesome Road's final choices reshape faction fame (see `endings/dlc_endings.md`).
_source: https://fallout.fandom.com/wiki/Lonesome_Road_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:lonesome-road_ [Single source -- verify · class:community-wiki]
- Where mainstream guides disagree: the Honest Hearts recommended level (10 against 16), and the order to play the add-ons (release order, the level-warning order with Honest Hearts first, or an order from a games-finder list). SegmentNext says guides converge on playing Dead Money after Honest Hearts.
_source: https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Contradicted across sources -- see notes]

## Sources

Fallout wiki pages (Hardcore mode, reputations, Karma, skills, SPECIAL, perks), StrategyWiki (perks, achievements), TrueAchievements, Game8, Gamestegy and a Steam Community guide; page addresses are in the claim lines above.
