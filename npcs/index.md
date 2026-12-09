# Fallout: New Vegas -- NPCs

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-09
**class:** npcs

## Why this file exists

This file is the corpus's roster for named individual NPCs regardless of `entity-status` (hostile, friendly, convertible, party, neutral); hostility is a state, not a class identity. The reader consults this file when the player asks roster-shaped questions ("who can I recruit"); per-entity detail lives in `npcs/<entity-id>.md`.

## Roster

The first research pass gave the eight base-game companions and six story characters. Other named vendors and quest-givers seen in the first research pass (Jane, James Garret, Julie Farkas, Cliff Briscoe, Torres, Festus, Red Lucy, Gloria Van Graff, Tommy Torini, Cassandra Moore, Carrie Boyd, Mother Pearl and others) stay as inline mentions in the files where they appear; they have no page. Per-entity pages for later phases are added as claims accumulate.

| entity-id | display name | entity-status | status | first-encounter zone | missable | tier |
|---|---|---|---|---|---|---|
| arcade-gannon | Arcade Gannon | party | research-integrated | old-mormon-fort | no | progression |
| cass | Cass | party | research-integrated | mojave-outpost | yes (leaves at Evil Karma) | progression |
| craig-boone | Craig Boone | party | research-integrated | novac | no | progression |
| ed-e | ED-E | party | research-integrated | primm | no | progression |
| lily-bowen | Lily Bowen | party | research-integrated | jacobstown | no | progression |
| raul-tejada | Raul Tejada | party | research-integrated | black-mountain | no | progression |
| rex | Rex | party | research-integrated | freeside.kings-school | no | progression |
| veronica-santangelo | Veronica Santangelo | party | research-integrated | 188-trading-post | no | progression |
| benny | Benny | hostile | research-integrated | strip.the-tops | yes (a unique weapon) | story |
| mr-house | Mr. House | unspecified | research-integrated | strip.lucky-38 | yes (snow-globe sales) | story |
| victor | Victor | friendly | research-integrated | goodsprings.town | no | progression |
| doctor-usanagi | Doctor Usanagi | neutral | research-integrated | new-vegas-medical-clinic | no | progression |
| caesar | Caesar | unspecified | research-integrated | the-fort | yes (point of no return) | story |
| legate-lanius | Legate Lanius | hostile | research-integrated | hoover-dam | yes (a unique weapon) | story |

## Add-on characters

Companions and key figures of the paid add-ons (see `nav/dead-money.md`, `nav/honest-hearts.md`, `nav/old-world-blues.md`, `nav/lonesome-road.md`). The `tier` column carries the spoiler tier of the row.

| entity-id | display name | entity-status | status | first-encounter zone | missable | tier |
|---|---|---|---|---|---|---|
| christine-royce | Christine Royce | party | research-integrated | dead-money.villa | yes (can die) | dlc:dead-money |
| dean-domino | Dean Domino | party | research-integrated | dead-money.villa | yes (can die) | dlc:dead-money |
| follows-chalk | Follows-Chalk | party | research-integrated | honest-hearts.zion-canyon | yes (leaves the party) | story |
| waking-cloud | Waking Cloud | party | research-integrated | honest-hearts.zion-canyon | yes (leaves the party) | story |
| roxie | Roxie | party | research-integrated | old-world-blues.research-sites | no | dlc:old-world-blues |
| dog-god | Dog and God | party | research-integrated | dead-money.villa | yes (can die) | story |
| elijah | Elijah | hostile | research-integrated | dead-money.villa | yes (a vault choice) | story |
| joshua-graham | Joshua Graham | friendly | research-integrated | honest-hearts.zion-canyon | yes (a branch choice) | story |
| ulysses | Ulysses | neutral | research-integrated | lonesome-road.ulysses-temple | yes (kill or spare) | story |

_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Honest_Hearts, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/wiki/Lonesome_Road_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:community-wiki]

The Lonesome Road duplicate ED-E and its companion perk are in `ed-e.md`.

## Pointer rules

- Per-entity detail lives in `npcs/<entity-id>.md`. This file is the index, not the answer surface.
- Claims about an entity continue to route to their primary-vector destination. The entity overlay aggregates the claim into the per-entity file in parallel.
- Hidden entities (`entity-hidden: yes`) are among the rows marked story in the tier column of the tables above. They keep their full content in the per-entity file; read-time tier gating handles concealment.

## Sources

- Per-entity source citations live in the per-entity files, not here.
