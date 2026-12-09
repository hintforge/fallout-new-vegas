# Nav -- Freeside

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-09
**research_run:** second pass 2026-12-08 (single researcher; most gates rest on one site, GameBanshee)

**Type:** hub (the gateway town to the Strip)
**Linear?:** no
**Chapter:** Road to Vegas and the Strip (see `architecture.md`, Chapter and Zone Mapping)

Zone ids covered: freeside (outer and inner halves), freeside.east-gate, freeside.north-gate, freeside.kings-school, freeside.mick-and-ralphs, old-mormon-fort (with old-mormon-fort.tower), freeside.atomic-wrangler, freeside.silver-rush, freeside.cerulean-robotics. The gate onto the Strip is the id strip.north-gate, written up in `nav/strip.md`.

## Entry

From the wasteland through the east gate or the north gate (E19); `(freeside outer, freeside inner)` is a second gate inside the town (E21).
_source: https://www.gamebanshee.com/falloutnewvegas/locations/freeside.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]

## Exit

> **Cross-system dependency** -- see `dependencies.md` DEP-005.

To `strip.north-gate` through the Securitron gate (E03). **Type:** story-gate / conditional. **Point of no return:** none stated. A second way onto the Strip skips Freeside: the monorail from Camp McCarran, "assuming the NCR approves of you" (E23); a liked-or-better NCR reputation or a faction disguise also lets the player bypass Freeside.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php, https://fallout.fandom.com/wiki/Ring-a-Ding-Ding! 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: ncr · entity-status: unspecified_ [Confirmed: 2 sources, 1 language]
> see factions/ncr.md for full summary

## Outgoing edges

- `(freeside, strip.north-gate)` -- story-gate, the Securitron gate (E03).
- `(freeside, old-mormon-fort)` -- optional (E22).
- `(camp-mccarran, strip)` -- conditional, monorail needing NCR approval (E23).

## Entry tips (3 max)

1. The Securitron gate to the Strip has four ways through (below); the cheapest is usually the Science 80 check or a passport, not the 2,000 caps.
2. Silver Rush takes weapons at every entry until a quest advances; leave weapons you want to keep out of reach of that shop's door.
3. A bed is for rent at the Atomic Wrangler for 10 caps.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/freeside.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

## Sequential gates

> **Cross-system dependency** -- see `dependencies.md` DEP-006.

> **Cross-system dependency** -- see `dependencies.md` DEP-007: winning past a casino's chip threshold bans the player from that casino's gambling.

| # | Gate | tier |
|---|---|---|
| 1 | Freeside is two map zones: an outer half entered from the wasteland and an inner half behind a second gate. | none |
| 2 | The Securitron gate to the Strip: pass a credit check (2,000 caps carried), or carry a Counterfeit Passport, or pass Science 80, or kill a Securitron and take the Vegas Gate Key. | progression |
| 3 | Counterfeit Passport: Ralph at Mick & Ralph's sells it after Speech 50; 500 caps, 375 with Barter 50, or free as a reward for the quest G.I. Blues. | progression |
| 4 | King's School of Impersonation: Pacer asks at least 50 caps or Speech 60. | progression |
| 5 | The ruined store can be entered only during the quest G.I. Blues. | progression |
| 6 | Silver Rush: weapons are taken at every entry until the quest Birds of a Feather advances; killing the front guard turns the shop hostile. | progression |
| 7 | Atomic Wrangler: gambling needs its own chips; a player who has won 5,000 chips is banned. | none |
| 8 | Cerulean Robotics: a key and a tool cabinet. | none |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/freeside.php, https://fallout.fandom.com/wiki/Ring-a-Ding-Ding!, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://strategywiki.org/wiki/Fallout:_New_Vegas/Gambling 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · achievement: gi-blues · achievement-hidden: unknown · trigger_type: discovery_ [Single source -- verify · class:editorial-en]

- The Securitron gate: the credit check, the Counterfeit Passport, Science 80 and the Vegas Gate Key are all stated by GameBanshee and the Fallout wiki; the passport prices and the Silver Rush frisk are GameBanshee only.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/freeside.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]
- The Atomic Wrangler casino ban at 5,000 chips counts toward the casino-ban achievement.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/freeside.php, https://strategywiki.org/wiki/Fallout:_New_Vegas/Gambling 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: the-courier-who-broke-the-bank · achievement-hidden: unknown · trigger_type: collection · missable: yes_ [Confirmed: 2 sources, 1 language]

## Optional branches / shortcuts

- Skipping Freeside: monorail from Camp McCarran with NCR approval, or a liked-or-better NCR reputation / a faction disguise (see Exit).

## Common confusions

- Freeside's east and north gates are wasteland gates into Freeside; the Strip's own entrance is the Securitron gate (id strip.north-gate). The speedrun route fast travels to "Strip North Gate" for that reason.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations, https://www.speedrun.com/fallout_nv/guides/6q5d0 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

Point of no return: none stated. Save and rest: the Atomic Wrangler corner room costs 10 caps, free after the quest Debt Collector, or after killing the man who holds its key; it has no safe storage.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/freeside.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

## Sources

- https://www.gamebanshee.com/falloutnewvegas/locations/freeside.php, https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php (English, 2026-12-08)
- https://fallout.fandom.com/wiki/Ring-a-Ding-Ding!, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_keys, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_player_character_housing (English, 2026-12-08)
- https://strategywiki.org/wiki/Fallout:_New_Vegas/Gambling (English, 2026-12-08)
- https://www.speedrun.com/fallout_nv/guides/6q5d0 (English, 2026-12-08)
