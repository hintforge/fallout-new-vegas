# Fallout: New Vegas -- Reputation

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-08
**class:** reputation

## Why this file exists

This file is the corpus's roster for reputation tracks and alignment surfaces: per-faction standing (fame and infamy) and karma. Per-track detail lives in `reputation/<entity-id>.md`; the groups themselves live in `factions/`.

## Roster

| entity-id | display name | entity-status | status | first-encounter zone | missable |
|---|---|---|---|---|---|
| karma | Karma | unspecified | research-integrated | whole game | no |
| fame-infamy | Fame and infamy (per faction and town) | unspecified | research-integrated | whole game | no |

## Pointer rules

- Per-entity detail lives in `reputation/<entity-id>.md`. This file is the index, not the answer surface.
- Claims about a track continue to route to their primary-vector destination. The entity overlay aggregates the claim into the per-entity file in parallel.

## Sources

- Per-entity source citations live in the per-entity files, not here.
