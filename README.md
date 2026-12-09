# Fallout: New Vegas

![Fallout: New Vegas companion status: coverage, verification, spoiler control, save reader, and tools](assets/readme-status-card.svg)

A free hint guide for Fallout: New Vegas on PC, with spoiler levels you control. Get help with perks and skills, items, factions and reputation, the Mojave's zones, collectibles and what each choice shuts off. The four story add-ons and both item packs are covered. Your AI agent answers only from the guide files, and says so when the guide does not know.

## Use it

Install the [reader](https://github.com/hintforge/reader) in any AI agent that can read files on your computer, then tell it:

> Load the Fallout: New Vegas guide from github.com/hintforge/fallout-new-vegas

Try "which perks are worth taking at level 10", "what do I lose by siding with the NCR" or "where are the skill books near Goodsprings".

The guide uses the [Hintforge](https://github.com/hintforge/builder) format. The agent reads and writes only files you control.

## Spoilers

Two independent dials control how much the guide volunteers about enemies (Tier 0 to 5) and about puzzles (Tier 0 to 3). Both start quiet: no enemy warnings ahead of time, and puzzles named by kind only. Late-game and story details stay folded until you ask or raise a dial. Rows about the add-ons carry the add-on's name as a tag, so the reader can hold them back until you say you play it.

## Collectible map

Fetch the map picture once, then open the page in any browser:

```
python extract_tools/fetch_fnv_map_image.py
```

Then open `artifacts/full_map.html`. It shows the 7 base-game snow globes and 52 base-game skill books as dots on the Mojave map, with filters, search and tick boxes. Skill magazines, unique weapons, unique armour and every add-on item are listed without a position, because the position source has none for them.

The map picture is the game's own artwork, so it is not stored in this repository; the script downloads it onto your machine and checks its hash. Marker positions come from the MIT-licensed [srt4rulez map](https://github.com/srt4rulez/fallout-new-vegas-interactive-map); the location wording is adapted from the Fallout Wiki on Fandom (CC BY-SA 3.0). Credits and licence text: `extract_tools/THIRD_PARTY_NOTICES.md`.

## Character planner

Open `artifacts/character_planner.html` in any browser. Plan SPECIAL, skills, traits, perks and a level-by-level build. Rows tagged late-game or story, and rows naming late-game characters or places, stay behind one switch. With every add-on off, no add-on perk, trait or name appears. Your plan stays in your browser and can be exported as text. Weapons and armour are not covered. Rebuild after editing the guide with `python extract_tools/build_character_planner.py`.

## Save reader (candidate)

`save_watcher.py` reads the header of your newest `.fos` save (save number, name, level, location, play time, plugin list). It was tested only on a made-up save modelled on the documented layout, never on a real one, so every field it prints is a candidate until checked against your game. Run `python save_watcher.py`.

## What the pages hide, and what they do not

The map and the planner hide rows from view only. The data behind a hidden row is still inside the page source, so anyone who opens the file in a text editor can read it. Use the dials in the guide, not the page, if you want to avoid a spoiler.

## What's inside

- Core rules: SPECIAL, skills, traits, perks, level cap, Hardcore mode, karma, fame and infamy.
- Weapons, armour, ammo, consumables, crafting materials and item packs, and add-on gear (without stats).
- Factions, reputation and their consequences, companions and other key characters, endings and the points of no return.
- The Mojave zone graph, locks and keys, and per-zone files for the main towns and the add-on areas.
- All 75 achievements with their triggers.
- Controls and PC stability settings.
- A list of every place where sources disagree, kept with both values instead of guessed.

Lines that rest on one publication say so.

## What is not here

- 25 add-on achievement names were not checked against the live Steam list, and 5 add-on and 3 base-game achievements are deferred (no resolved trigger yet).
- One conflict is open: whether the Ring-a-Ding-Ding reset also clears fame.
- Not covered: support items, quest walkthroughs, build guides, the experience table and add-on gear stats.

Full list of gaps and blocked sources: `limitations.md`.
