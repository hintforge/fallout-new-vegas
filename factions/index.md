# Fallout: New Vegas -- Factions

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-09
**class:** factions

## Why this file exists

This file is the corpus's roster for group entities the player has a relationship with. The reader consults it for roster-shaped questions ("what factions are there"); per-entity detail lives in `factions/<entity-id>.md`. Reputation mechanics live in `reputation/`.

## Roster

Each page holds the fame and infamy thresholds, a few links and (from the gear research pass) the consequences, offers and deeds per reputation level; the relationship table and the NPC groups with no reputation pool are at the end of this file. Karma by faction and the published relationship matrix were not found. The four settlements with reputation tracks (Freeside, Goodsprings, Novac, The Strip; Primm is listed but unused) are rows in `reputation/fame-infamy.md`, not faction pages.

| entity-id | display name | entity-status | status | first-encounter zone | missable |
|---|---|---|---|---|---|
| boomers | Boomers | unspecified | research-integrated | nellis-afb | no |
| brotherhood-of-steel | Brotherhood of Steel | unspecified | research-integrated | unknown | no |
| caesars-legion | Caesar's Legion | unspecified | research-integrated | unknown | no |
| followers-of-the-apocalypse | Followers of the Apocalypse | unspecified | research-integrated | old-mormon-fort | no |
| great-khans | Great Khans | unspecified | research-integrated | unknown | no |
| powder-gangers | Powder Gangers | unspecified | research-integrated | unknown | no |
| ncr | NCR | unspecified | research-integrated | unknown | no |
| white-glove-society | White Glove Society | unspecified | research-integrated | unknown | no |
| zion-tribes | The Zion tribes (Honest Hearts) | unspecified | research-integrated | honest-hearts.zion-canyon | yes (a permanent-hostility rule) |

## Pointer rules

- Per-entity detail lives in `factions/<entity-id>.md`. This file is the index, not the answer surface.
- Claims about an entity continue to route to their primary-vector destination. The entity overlay aggregates the claim into the per-entity file in parallel.
- Hidden entities (`entity-hidden: yes`) keep their full content in the per-entity file; read-time tier gating handles concealment. None of the factions above is hidden.

## Sources

- Per-entity source citations live in the per-entity files, not here.

## NPC groups with no reputation pool (gear pass)

- The Kings, Omertas, Chairmen, Van Graffs, Fiends, Jackals, Vipers, Scorpions, Gun Runners, Crimson Caravan and Mr. House's organisation are NPC groups with hostility on the factions page but have no fame or infamy pool; the five settlement groups (Freeside, Goodsprings, Novac, The Strip, Primm) are reputation groups held in `reputation/fame-infamy.md`.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_reputations, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_factions 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]

## Relationships (gear pass)

| Pair | Relationship (page statement) | Irreversible? | tier |
|---|---|---|---|
| NCR vs Legion | "if they have sided with the NCR, then Caesar's Legion will be hostile and send hit squads after them, and vice versa" even at neutral reputation | yes once sided; Render Unto Caesar / Don't Tread on the Bear! gates | story |
| NCR vs Mr. House / Yes Man | working with Yes Man or House fails Don't Tread on the Bear! with trivial NCR infamy; NCR quests all fail and no further NCR quests (NCR stays friendly) | yes (quest failures) | story |
| NCR vs Brotherhood of Steel | forming an NCR-BoS alliance in For the Republic, Part 2 costs -4 NCR; Veronica and Boone wear their own faction armour | choice | story |
| NCR vs Great Khans / Powder Gangers | NCR fights both in Boulder City and Primm; fame with one often gives infamy with the other | choices | progression |
| Legion vs Boone, Arcade | Boone refuses at Smiling Troublemaker or better; Arcade confronts and leaves | reversible by neutral reputation or NCR-armour disguise | progression |
| Strip vs Legion (How Little We Know) | siding with Big Sal lowers Strip reputation and raises Legion infamy-related outcomes | choice | story |
| Boomers vs others | Boomers bombard the opposition at the Second Battle | consequence | late-game |
| Kings, Omertas, Chairmen, Van Graffs etc. | listed as NPC groups with "forgiving" hostility; the Forgiving column marks are not in the capture | unknown | progression |

The page publishes no faction relationship matrix: these are page statements arranged as a table, and the last column is this guide's reading of whether a choice can be undone. No second publication states them.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_reputations, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_factions 2026-12-09 · capture: browser_fetch · confidence: low · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Hypothesis -- unverified]
