# Fallout: New Vegas -- save-file layout (local tooling file)

Tooling file for the save reader (`save_watcher.py`). It records how `.fos` save files are laid out, not facts about the game. Every field mapping below is marked `candidate` (read from public code or notes, meaning not yet checked against a real save and the game screen). Written from the first-pass research result on 2026-12-08; pages and repositories read are listed at the end. A game fact learned from saves goes into a corpus file as a normal claim.

## Location and names

- Saves: `%USERPROFILE%\Documents\My Games\FalloutNV\Saves\*.fos` (Fallout 3 and Fallout 4 use their own folders; the Epic copy uses `FalloutNV_Epic`). Autosaves and quicksaves keep a `.bak` of the previous save. An xNVSE co-save such as `autosave.nvse` sits beside the saves. `candidate`
- Observed samples: Steam build 1.4.0.525; sizes from 1.7 MB to 8.05 MB (a level-50 save, 292 saves in the sample set). `candidate`

## Byte layout

Little-endian. Most header fields are followed by a `0x7C` ('|') separator byte that carries no data. Four independent public code or note sources agree on this structure (xEdit definitions, Wrye Bash source, the Mod Organizer 2 plugin source and the NVForever notes).

| Order | Field | Type | Notes | Status |
|---|---|---|---|---|
| 1 | Magic `FO3SAVEGAME` | 11 bytes ASCII, no terminator | at offset 0; Fallout 3 and New Vegas share it; Fallout 4 uses `FO4_SAVEGAME` | candidate |
| 2 | Header size | u32 at 0x0B | bytes from 0x0F to the screenshot start; varies with strings (137 or 141 in samples) | candidate |
| 3 | Version | u32 | 0x30 in all NVForever samples | candidate |
| 4 | Language | 64 bytes NUL-padded ASCII | "ENGLISH" in samples; the Fallout 3 header lacks it | candidate |
| 5 | Screenshot width, height | u32, u32 | 512 and 288 in samples | candidate |
| 6 | Save number | u32 | increments per save | candidate |
| 7 | Player name | u16 length + 0x7C + bytes | empty on a brand-new game until set | candidate |
| 8 | Player status / karma title | u16 length string | xEdit "Player Status", Wrye Bash "pcNick", NVForever "karma title" (for example "Drifter") | candidate |
| 9 | Player level | u32 | | candidate |
| 10 | Location | u16 length string | xEdit "Player Cell": display name of the cell or worldspace region | candidate |
| 11 | Play time | u16 length string | xEdit "Save Duration"; NVForever ASCII `HHH.MM.SS`, for example `000.11.50`; Wrye Bash names the same slot gameDate (naming conflict; the value format comes from NVForever only) | candidate |
| 12 | Screenshot | W x H x 3 bytes, RGB | uncompressed, no padding | candidate |
| 13 | Form version | u8 | 0x1B (27) in NVForever and Wrye Bash for New Vegas (Fallout 3 uses 0x15) | candidate |
| 14 | Plugin block | u32 size, u8 count, then u16-length names | the load order the save was made with (10 official masters in the sample) | candidate |
| 15 | File location table | 9 u32 offsets and counts plus unused bytes to 110 bytes | offsets to Global Data 1, Changed Forms, Global Data 2 and the form ID array | candidate |
| 16 | Global data 1, changed forms, global data 2, form IDs, worldspace array, 9-byte tail | typed records | misc stats, player location, weather and so on; details only partly documented | candidate |

- Compression: Skyrim's documented header has a second length (uncompressed size); New Vegas has only one and no compression (NVForever notes only). `candidate`
- Player name, level, location and play time are all in the header (items 7 to 11) and readable without parsing the rest. `candidate`
- Gaps: the meaning of the Version field, the internals of the file location table and the changed-form record layouts are only partly documented; no page states a version-field table for 1.0.

## Reader status

Built 2026-12-09, fixture-only. No real save has been read.

- What exists: `save_watcher.py` (guide root) reads items 1 to 14 of the table above (magic, header size, version, language, screenshot size, save number, player name, karma title, level, location, play time, screenshot, form version, plugin list). It does not read item 15 or 16 (location table and the typed records). Every output field carries `status: candidate`. It is read-only, stdlib only, finds the newest `*.fos` in the Saves folder (`FNV_SAVE_DIR` overrides; the Epic folder is also checked), prints one plain line and exits 0 when there are no saves yet, and gives a plain error on a non-`.fos` file or a Fallout 4 / Skyrim / unknown magic. `--screenshot` writes the save's picture as a PNG into the gitignored `save_state/screenshots/`.
- Tolerance: the schema says only that "most" fields are followed by `0x7C`, so each separator position is optional in the reader; the reading must end exactly where the header-size field says the screenshot starts (otherwise a note says so). A Fallout 3 header (no language field) is refused with a plain message, not guessed at.
- The test fixture is MODELLED ON THIS FILE (`extract_tools/build_fos_fixture.py`, a made-up save with a `0x7C` after every field, and variants with none and with some). Passing `extract_tools/test_save_watcher.py` proves the reader agrees with this schema and with itself, and that truncated and wrong-magic files are rejected. It does NOT prove a real save parses.
- What a real save must confirm, each against the game screen (load the save, open the Pip-Boy and the load-game list): save number against the "Save N" in the list; player name; karma title against the Pip-Boy karma line; level; location against the cell name shown on the load screen; play time against the Pip-Boy or load-screen play time (and its `HHH.MM.SS` text format); header size (137 or 141 in the samples, 141 for the fixture's sample strings); version `0x30`; language `ENGLISH`; screenshot 512 x 288 and its RGB (not BGR) byte order, by opening the extracted PNG; form version `0x1B`; the plugin list against the load order; and where the `0x7C` separators really sit, including between a string's length and its bytes and after the plugin-size field. A note in the output means a real file departed from the schema.
- Run it: `python save_watcher.py` (from the guide folder).

## Existing parsers and tools

- xEdit / FNVEdit save definitions: https://github.com/TES5Edit/TES5Edit, file `Core/wbDefinitionsFNVSaves.pas`
- Wrye Bash header reader: https://github.com/wrye-bash/wrye-bash, file `Mopy/bash/bosh/save_headers.py`
- Mod Organizer 2 Fallout NV plugin (saves list: name, level, location, save number), here the Fluorine-Manager port: https://github.com/SulfurNitride/Fluorine-Manager, file `libs/game_bethesda/src/games/falloutnv/falloutnvsavegame.cpp`
- NVForever: `fnvtool save inspect-fos` and a Python parser `tools/capture/fos/parser.py` (clean-room), https://github.com/LootJunkieAzza/NVForever, notes in `docs/spec-notes/save-files.md`
- Named only, not opened: Vortex gamebryo-savegame-management, Amethyst Mod Manager save-header readers, slaterain/nv-rs.
- Related but different formats: Fallout 4 save format gist (https://gist.github.com/luckydonald/5428cc9348f1b410823165f8cfe00bdd); Hidden Palace's Xbox 360 devkit FNV saves with a screenshot extraction script (https://hiddenpalace.org/Assets/Fallout:_New_Vegas/Original_Save_Files).
- Existence and folder only: https://fallout.fandom.com/wiki/FOS_file and https://fileinfo.com/extension/fos
