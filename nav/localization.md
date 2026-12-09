# Localization toolkit -- Fallout: New Vegas

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-09
**research_run:** second pass 2026-12-08 (single researcher; the class itself rests on one wiki, see `nav/architecture.md`)

The persona reads this file when the saved `player_position.confidence` is below high. It tells the persona how to ask the player where they are, and how to map their answer to a `current_zone` in `architecture.md`.

The localization class is hybrid: the Pip-Boy world map shows markers and the player fast travels on it, and the world is also oriented by real landmarks. This file therefore holds both a landmark table and map-element prompts.

## Landmark → zone resolution

| Landmark / feature | Resolves to zone-id | Notes | tier |
|---|---|---|---|
| a water tower beside the cemetery | goodsprings.cemetery | the start town; the cemetery is on the northern edge | none |
| a tall tower on the Strip skyline | strip.lucky-38 | visible from the Strip; do not confuse with The Tops | none |
| a securitron-guarded gate between a walled town and the casino strip | strip.north-gate | the Securitron gate; Freeside's own gates lead in from the wasteland | none |
| a sunset-sarsaparilla billboard in the open desert | el-dorado-dry-lake | the billboard is not the company's headquarters (a different map entry) | progression |
| two huge statues at a road entrance | mojave-outpost | a German guide's photo caption | progression |
| a dam with a visitor center | hoover-dam.visitor-center | the dam is also an endgame hub | progression |

_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas), https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations, https://www.pcgames.de/Fallout-New-Vegas-Spiel-23097/Tipps/Fallout-New-Vegas-Komplettloesung-zum-Rollenspiel-inklusive-Tipps-und-Tricks-794799/ 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]

A Polish checklist of landmark-type map entries exists (Wand, Polish page) but its list was not mapped to zone ids; see `nav/world_map.md` for the numbered pin inventory.
_source: https://wand.com/pl/maps/fallout-new-vegas-ultimate-edition/mojave-wasteland/checklist/locations/landmark 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]

## Ask-the-player prompts

When `confidence < high` and the player asks a nav-class question, ask one of these before answering. Pick the prompt that fits what the player has volunteered.

- "What's the last big landmark you remember? A tower, a gate, a billboard, a dam?" (tier: none)
- "Which bed or rented room did you last sleep in?" (tier: none)
- "Which town did you last fast travel to?" (tier: none)
- "Roughly which area or stage are you in? If you're not sure, what was the last named place on your map?" (tier: none)

Match the player's response against the table above to resolve `current_zone`. If multiple landmarks could match, ask one disambiguating follow-up -- don't guess.

## Map-element prompts (`hybrid` games only)

For zones that carry an in-game map: the Pip-Boy map follows USGS data at 1/25 scale and is drawn so each grid space has about three visible landmark locations; it has no marked edge of the playable area.

- "Open your map: which marked location is nearest to where you are standing?" (tier: none)
- "Is the nearest marked location a town, a vault, a camp or a cave?" (tier: none)
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_world_map 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
