# Nav -- Index

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-09

Sequential gate lists per zone. The persona consults files in this folder first for nav-class questions ("where do I go?", "how do I get to X?", "I'm stuck at Y", "I just entered <zone>").

For the cross-zone structural backbone -- zone graph, edges, support topology, locks-and-keys -- see [`architecture.md`](architecture.md). For underlying puzzle mechanics, boss strategies, and per-zone hint ladders, see the relevant content folder (e.g. `puzzles/`, `optional_zones/`). For per-region missables, see `sections/`. **This folder is routing only.**

## Files in this folder

| File | Type | Linear? | Status |
|---|---|---|---|
| [`architecture.md`](architecture.md) | zone graph + cascade outputs | n/a | research-integrated (second pass: partial zone graph, support topology, locks and keys, name pairs) |
| [`localization.md`](localization.md) | localization toolkit (hybrid class) | n/a | research-integrated (second pass) |
| [`world_map.md`](world_map.md) | world-map pins (189 numbered), counts, coordinate frames | n/a | research-integrated (second pass) |
| [`goodsprings.md`](goodsprings.md) | per-zone gates: Goodsprings | yes (with optional branches) | research-integrated (second pass) |
| [`primm.md`](primm.md) | per-zone gates: Primm | yes (with optional branches) | research-integrated (second pass) |
| [`novac.md`](novac.md) | per-zone gates: Novac | yes (with optional branches) | research-integrated (second pass) |
| [`freeside.md`](freeside.md) | per-zone gates: Freeside | no | research-integrated (second pass) |
| [`strip.md`](strip.md) | per-zone gates: the Strip's towers and casinos, casino bans, other casinos (keys only) | no | research-integrated (second pass; Gomorrah, Ultra-Luxe and the Vault 21 hotel interiors not read) |
| [`nellis-afb.md`](nellis-afb.md) | per-zone gates: Nellis Air Force Base | yes (with optional branches) | research-integrated (second pass) |
| [`vault-34.md`](vault-34.md) | per-zone gates: Vault 34 | yes (with optional branches) | research-integrated (second pass) |
| [`hidden-valley.md`](hidden-valley.md) | per-zone gates: Hidden Valley | no | research-integrated (second pass) |
| [`repconn.md`](repconn.md) | per-zone gates: REPCONN Headquarters and Test Site | no | research-integrated (second pass) |
| [`dead-money.md`](dead-money.md) | per-add-on gates: Dead Money (entry and exit rules, quest order, zones, points of no return) | mostly | research-integrated (add-on pass 2026-12-09) |
| [`honest-hearts.md`](honest-hearts.md) | per-add-on gates: Honest Hearts | no | research-integrated (add-on pass 2026-12-09) |
| [`old-world-blues.md`](old-world-blues.md) | per-add-on gates: Old World Blues | no | research-integrated (add-on pass 2026-12-09) |
| [`lonesome-road.md`](lonesome-road.md) | per-add-on gates: Lonesome Road | yes | research-integrated (add-on pass 2026-12-09) |

Every other zone is key-only in `architecture.md` (its zone page was not read in the second research pass). Zone-id matches the canonical id in `architecture.md`.

## Routing rules (apply to ALL nav files in this folder)

### NEVER use left/right -- anchor to features

Left and right are perspective-dependent -- they depend on which way the player is currently facing, which the persona cannot see and the player may not be holding consistently.

**The rule:**
- The **zone entrance** (loading point, first save point, first chamber) is the canonical reference. State it explicitly when giving directions.
- Describe forks by what they *contain* or *lead to*, not by left/right. Examples:
  - ✅ "From the entrance chamber, the path with the **dead-end loot stash** is worth sweeping first; then take the path toward the **first puzzle room**."
  - ✅ "The corridor with the **<distinctive feature>** is the main path; the other is a side stash."
  - ✅ "From the entrance: the **lower path** / **upper path** / **path through the broken wall**." Vertical and feature-based language is fine.
  - ❌ "Go right." (whose right?)
  - ❌ "Take the left fork." (relative to what?)
- If a fork has no distinctive feature to name, ask the player to describe what they see and route from their description -- don't guess.
- Cardinal directions (N/S/E/W) are acceptable when the in-game map shows them; otherwise prefer feature anchors.

### Flag the game's save / checkpoint mechanism on zone entry

Most games name their save / checkpoint / hub mechanism something specific. When the player enters a zone, the routing reply must include a one-liner naming the **first save-capable location** in feature-anchored terms. If a deeper one exists per the guides, mention it too without spoiling its exact location until the player reaches that section.

Save / checkpoint locations are not spoilers -- withholding them is harmful, since players who don't know one exists will skip it and lose progress on death.

If a zone's save placement isn't in the source guides, say so -- don't invent.

### Hint format on zone entry

When the player arrives at a zone and asks for help, **before any puzzle solutions**, give them **2-3 short navigation/anti-backtrack tips**. Goal: keep the player moving forward on a single path without missing key collectibles or chests, and without spoiling the puzzles themselves.

**Format rules:**
- Lead with the collectible/chest order if the zone has one.
- Call out any "tempting shortcut that skips a collectible" -- alternate doors, bypass paths, etc. Tell the player *which* path forfeits *which* loot. Do not explain how to solve the puzzle, only what choice forfeits loot.
- Call out any "non-obvious correct exit" -- hidden doors, specific drops, center holes -- when missing it would force a long backtrack.
- Keep it to **3 numbered tips max**. Spoiler discipline: route hints, not solutions. The player will ask for hint-ladder solutions room by room as they hit them -- those live in the relevant content folder.

## Scaffold-file fallback

When the player asks about a zone whose nav file is still a scaffold (no gates yet), **web-search before asking a clarifying question**. Nav-class questions default search-first.

## Localization toolkit

[`localization.md`](localization.md) holds the landmark table and the ask-the-player prompts. The class is `hybrid` (a map-system plus landmarks); the second research pass read the evidence on one wiki and its mirror, so the class is a single-source reading (see `architecture.md`, Zone Graph), not a figure any page states.
