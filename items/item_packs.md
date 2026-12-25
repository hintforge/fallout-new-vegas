# Fallout: New Vegas -- Item packs (Gun Runners' Arsenal, Courier's Stash) and what Steam includes

**status:** research-integrated
**last_reconciled:** 2026-12-09
**research_run:** 2026-12-09 (one researcher; Steam's public store data, the Fallout wiki family, PCGamingWiki and SegmentNext; the contents of every pack were readable)
<!-- zipper 2026-12-09: accepted as design -- store packaging and pack contents here; PC patch, language, launcher and stability notes for the add-ons in `settings.md`; per-item sellers and unlock chains in `items/dlc_gear.md`. Different axes, pointers both ways. Do not merge. -->

The two small paid packs, how a PC player gets each, and what is in them. Prices and package contents are as the Steam store data showed them on 2026-12-09 and can change.

## How a PC player gets each add-on

- The base game on Steam (package 6442, $9.99) includes no add-on.
_source: https://store.steampowered.com/api/appdetails?appids=22380&cc=us&l=english, https://store.steampowered.com/api/packagedetails?packageids=13435&cc=us 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:official-pr]
- "Fallout New Vegas Ultimate" (package 13435, $19.99) includes the base game, Courier's Stash, Dead Money, Honest Hearts, Old World Blues, Gun Runners' Arsenal and Lonesome Road (six paid items). Bought separately they total $32.93 with the base game.
_source: https://store.steampowered.com/api/packagedetails?packageids=13435&cc=us 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:official-pr]
- Separate prices: Dead Money, Honest Hearts, Old World Blues and Lonesome Road $4.99 each; Gun Runners' Arsenal $1.99; Courier's Stash $0.99. A soundtrack (app 461160, $11.99) is also listed as downloadable content; it is music, not game content.
_source: https://store.steampowered.com/api/appdetails?appids=72730 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:official-pr]
- The Caravan, Classic, Mercenary and Tribal packs are not separate Steam items; they exist inside Courier's Stash. Courier's Stash is also in the Ultimate Edition (Steam package and the Fandom page agree).
_source: https://store.steampowered.com/api/appdetails?appids=22470, https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://fallout.fandom.com/wiki/Courier's_Stash 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:item-packs_ [Confirmed: 3 sources, 1 language]
- The Ultimate Edition was released on February 7, 2012 in North America (February 10 in Europe), per PCGamingWiki and SegmentNext.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Confirmed: 2 sources, 1 language]
- PCGamingWiki says the add-ons may need to be enabled manually in the launcher (see `settings.md`).
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:community-wiki]

## Courier's Stash

- Activation is automatic on install: on a new game the items appear as you wake in Doc Mitchell's house; SegmentNext says old saves get them too. Total weight is 89.5 lb (103.75 lb in Hardcore). Courier's Stash adds no perk, trait, recipe or level change.
_source: https://fallout.fandom.com/wiki/Courier's_Stash, https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:item-packs_ [Confirmed: 2 sources, 1 language]

| Pack | Contents | tier |
|---|---|---|
| Caravan | Lightweight leather armor, Sturdy caravan shotgun, 40 20-gauge shells, 4 weapon repair kits, binoculars | dlc:item-packs |
| Classic | Armored Vault 13 jumpsuit, Weathered 10mm pistol, 50 10mm rounds, Vault 13 canteen, 5 stimpaks | dlc:item-packs |
| Mercenary | Lightweight metal armor, Mercenary's grenade rifle, 20 40mm grenades, 3 super stimpaks, 3 doctor's bags | dlc:item-packs |
| Tribal | Tribal raiding armor, Broad machete, 5 bleak venoms, 10 throwing spears | dlc:item-packs |

_source: https://fallout.fandom.com/wiki/Courier's_Stash, https://store.steampowered.com/api/appdetails?appids=22470 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: easter-egg · spoiler: dlc:item-packs_ [Confirmed: 2 sources, 1 language]

- Which pack holds which gun, from the pack files themselves: Caravan = Sturdy caravan shotgun, Classic = Weathered 10mm pistol, Mercenary = Mercenary's grenade rifle, Tribal = Broad machete (as the table above). The Fallout wiki's unique-weapons page gives a different split; it does not match the game.
_source: Data/CaravanPack.esm, ClassicPack.esm, MercenaryPack.esm, TribalPack.esm (installed game files), https://fallout.fandom.com/wiki/Courier's_Stash, https://store.steampowered.com/api/appdetails?appids=22470, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: easter-egg · spoiler: dlc:item-packs_ [Single source -- verify · class:datamining]
- The Weathered 10mm pistol takes the generic 10mm pistol's mods; the Mercenary's grenade rifle takes only the long-barrel mod.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_weapons 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: easter-egg · spoiler: dlc:item-packs_ [Single source -- verify · class:community-wiki]

## Gun Runners' Arsenal

> **Cross-system dependency** -- see `dependencies.md` DEP-011.

- No quest and no entry rules: the pack adds weapons to vendor stock at Mick & Ralph's and the Silver Rush (Freeside), the Dino Bite gift shop (Novac) and Hidden Valley, with the Gun Runners Vendortron as a fallback and a seller of some exclusives. It changes no level cap and adds one perk (see `items/abilities_dlc.md`). PC patch requirement: 1.4.0.525.
_source: https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal, https://segmentnext.com/fallout-new-vegas/dlc-guide, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:gun-runners-arsenal_ [Confirmed: 2 sources, 1 language]
- Per-item sellers and unlock chains are in `items/dlc_gear.md` ("Unique weapons and armor: unlock chains"). The unique list there carries the Arsenal's named weapons.
_source: https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:gun-runners-arsenal_ [Single source -- verify · class:community-wiki]
- Bugs: Arsenal items can appear at the wrong shops, a second purchase can crash, and the Vendortron's stock updates on every fast travel.
_source: https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:gun-runners-arsenal_ [Single source -- verify · class:community-wiki]
- A named seller turning hostile after the base quest Heartache by the Number blocks three Arsenal weapons from the Vendortron (the fix is to uninstall the pack, kill her, and reinstall). Missable (bug).
_source: https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:gun-runners-arsenal · missable: yes_ [Single source -- verify · class:community-wiki]
- Arsenal weapon mods require the Arsenal version of the weapon.
_source: https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:gun-runners-arsenal_ [Single source -- verify · class:community-wiki]

### Counts that differ between pages

| Measure | Game files | Steam | Fallout wiki | SegmentNext |
|---|---|---|---|
| new weapons | 38 named (12 of them versions of base weapons, 26 new) | 27 | 38 weapon entries, of which 12 are variants of base weapons (38 minus 12 is 26) | not stated |
| weapon mods | not counted | 40 | 40 | not stated |
| ammo types | 27 | 29 | 27 | not stated |
| recipes | 18 | 18 | not read | not stated |
| challenges | 21 | "over twenty" | 21 | 25 |
| achievements | not counted | 5 | 5 | not stated |

_source: Data/GunRunnersArsenal.esm (installed game files), https://store.steampowered.com/api/appdetails?appids=72840, https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal, https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:gun-runners-arsenal_ [Single source -- verify · class:datamining]

### Arsenal ammunition (the Fandom page lists 27 entries)

- .50 MG explosive; 12 gauge 4/0 buck, 4/0 buck magnum (hand load), Dragon's Breath, flechette, pulse slug; 12.7mm (hand load); 20 gauge 3/0 buck, 3/0 buck magnum (hand load), pulse slug; 25mm grenade plasma, pulse and timed; 40mm grenade plasma and pulse; 5.56mm match (hand load); 5mm JSP (hand load); 9mm JHP (hand load); optimized electron charge pack, energy cell, flamer fuel and microfusion cell; mini nukes (Big Kid, low yield, timed, Tiny Tots); hive missile. The page lists a 9mm JHP hand load and no 10mm JHP, so the 10mm JHP hand load an earlier page showed with an add-on ID is probably this 9mm load (unverified). Vendors, recipes, bench and component lists, and Hardcore effects were not read. The developer is quoted saying the ammo subtypes are not dropped in the world, so the subsystem stays optional.
_source: https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:gun-runners-arsenal_ [Single source -- verify · class:community-wiki]
- What the Arsenal changes in the base game: new vendor stock, 18 recipes, one perk (Mad Bomber) and 21 challenges.
_source: Data/GunRunnersArsenal.esm (installed game files), https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal, https://store.steampowered.com/api/appdetails?appids=72840 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:gun-runners-arsenal_ [Single source -- verify · class:datamining]

The five Arsenal achievements are in `achievements.md`.
