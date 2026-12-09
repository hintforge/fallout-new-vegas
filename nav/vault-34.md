# Nav -- Vault 34

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-09
**research_run:** second pass 2026-12-08 (single researcher; the gates rest on one site, GameBanshee, with a Steam guide for the passwords)

**Type:** optional zone (vault)
**Linear?:** yes (with optional branches)
**Chapter:** none (optional)

Zone ids covered: vault-34, vault-34.overseer-office, vault-34.armory, vault-34.security-office, vault-34.utility-room, vault-34.reactor-room, vault-34.systems-room. The vault is highly radioactive with many feral ghouls.

## Entry

From the wasteland into the first floor (E26 start). The vault's levels are flooded; a hole in the middle level drops to the systems room.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/vault34.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]

## Exit

Back to the wasteland by the first floor. **Point of no return:** none stated.

## Outgoing edges

- `(vault-34.overseer-office, vault-34.armory)` -- optional, one-way, the Overseer's office terminal opens the armory door (E07).
- `(vault-34 first floor, vault-34.reactor-room)` -- optional, the door is unlocked from the Security Office terminal (E26).
_source: https://www.gamebanshee.com/falloutnewvegas/locations/vault34.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

## Entry tips (3 max)

1. Bring radiation protection: the vault is highly radioactive and holds many feral ghouls.
2. The first terminal passwords are on technicians' bodies under the first and second submerged staircases, so look there before hacking.
3. The armory's best chest has a second way in: Lockpick 100 or a key carried from another base.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/vault34.php, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

## Sequential gates

> **Cross-system dependency** -- see `dependencies.md` DEP-008.

| # | Gate | tier |
|---|---|---|
| 1 | Descend the flooded levels; a hole in the middle level drops to the systems room. | none |
| 2 | The Security-terminal password is on a technician under the first submerged staircase; the Utility terminal password is under the second. | progression |
| 3 | The Utility Room "very hard" terminal drains the submerged staircase (a dry doorway appears). | none |
| 4 | The Security Office "very hard" terminal opens the way to the reactor; the Overseer's Office terminal (Overseer's Password from the Overseer, or hack "very hard") opens the armory door. | progression |
| 5 | Armory: the unique rifle All-American lies on a table; the Pulse Gun is in a "very hard" gun case that opens with Lockpick 100 or Colonel Blackwell's Key from Pearl's barracks at Nellis. | progression |
| 6 | The Reactor Room terminal needs the Overseer's Password and completes the quest Hard Luck Blues. | progression |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/vault34.php, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

- Pulse Gun case: Lockpick 100 or Colonel Blackwell's Key (Fallout wiki keys page, a Steam guide, a speedrun route and GameBanshee agree).
_source: https://www.gamebanshee.com/falloutnewvegas/locations/vault34.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325, https://www.speedrun.com/fallout_nv/guides/40hhg 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 4 sources, 1 language]
- The vault is highly radioactive and holds many feral ghouls.
_source: https://steamcommunity.com/sharedfiles/filedetails/?id=200499325 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:forum]

## Optional branches / shortcuts

- The Pulse Gun case opens either by Lockpick 100 or by Colonel Blackwell's Key, so a character without the lockpick skill can fetch the key at Nellis (`nav/nellis-afb.md`).

## Common confusions

- Vault 34 (north-east, near Nellis) is not Vault 3 (west). GameBanshee's own pin text for Vault 34 says "refer to our Vault 23 section", which is a typo on that page.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-w.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]

Save and rest: not stated for this zone.

## Sources

- https://www.gamebanshee.com/falloutnewvegas/locations/vault34.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php (English, 2026-12-08)
- https://steamcommunity.com/sharedfiles/filedetails/?id=200499325, https://www.speedrun.com/fallout_nv/guides/40hhg, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys (English, 2026-12-08)
