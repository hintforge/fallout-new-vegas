# Fallout: New Vegas -- Settings

**status:** research-integrated
**last_reconciled:** 2026-12-09
**research_run:** first pass 2026-12-08, add-on pass 2026-12-09 (single researcher each)
<!-- zipper 2026-12-09: accepted as design -- the add-on notes here are PC patch, language, launcher and stability facts; `items/item_packs.md` holds the store packaging and pack contents. Different axes, pointers both ways. Do not merge. -->

Settings that affect difficulty, perception or comfort, plus one self-contained optional topic on PC stability fixes. Source for the settings: PCGamingWiki ([9]). Difficulty-level multipliers (gear pass) are in `mechanics.md`; difficulty effects on followers, experience and loot are not covered. Menu tab names are not verified: the page's launcher screenshot labels show "Display settings" and "Gameplay settings", but no exact in-game menu paths were confirmed, so no menu path is given.

## In-game and launcher settings

- Most graphics options are on the launcher's main screen. Anisotropic filtering goes up to 15 samples and anti-aliasing (MSAA) to 8x. Vertical sync is always on even if unticked; it can be forced off with `iPresentInterval=0` in `Fallout.ini`, but then the game runs at the wrong speed above 60 FPS.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Field of view is set in `Fallout.ini` with `fDefaultFOV` and `fDefaultWorldFOV`. The page suggests 105.3 for 16:9, 79.9 for 4:3, 95.2 for 16:10 and 80.0 for 21:9 (its own recommendation); high values break scope overlays. Related values: `fDefault1stPersonFOV=65` (arms and weapon), `fPipboy1stPersonFOV=47` and `fRenderedTerminalFOV=0.15`. Using the `fov` console command disables achievements for the session.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Windowed mode: set `iSize W` and `iSize H` and `bFull Screen=0` in `FalloutPrefs.ini`. The game has no borderless-window option of its own.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Audio has separate volume controls (music, footsteps, voice, effects, radio), supports up to 7.1 and has subtitles; it does not mute on focus loss. Setting Actor Fade to its maximum fixes NPCs whose heads rotate.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- To skip the intro videos, set `SMainMenuMovieIntro=` and `SIntroSequence=` in `Fallout.ini` (the page says set them to 0).
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- The ini files and saves live under `%USERPROFILE%\Documents\My Games\FalloutNV\`.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://fallout.fandom.com/wiki/FOS_file 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

## Add-ons (DLC): PC notes

- Patch and release data (PC): the last official PC patch is 1.4.0.525, released July 7, 2011, and the Fallout wiki says it adds compatibility for Old World Blues. The add-ons came out on PC as: Dead Money February 22, 2011 (the wiki's infobox names a 1.2.0.31x patch; the patch list shows 1.2.0.314 on December 14, 2010); Honest Hearts May 18, 2011 (no patch row); Old World Blues July 19, 2011; Lonesome Road September 20, 2011 (no patch row); Gun Runners' Arsenal and Courier's Stash September 27, 2011 (the Arsenal page names patch 1.4.0.525, the Stash page none). The patch pages also list console patches, which do not apply to this PC guide.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_patches, https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Honest_Hearts, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:community-wiki]
- Steam lists English, French, German, Italian and Spanish for every add-on; PCGamingWiki says Polish and Russian text is absent from some releases.
_source: https://store.steampowered.com/api/appdetails?appids=72730, https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Confirmed: 2 sources, 1 language]
- The add-ons may need to be enabled manually in the launcher (PCGamingWiki). The load order of the add-ons was not read.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:community-wiki]
- Dead Money has one unavoidable piece of licensed music (an audio and royalty-free note).
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:community-wiki]
- Known issues from the German Dead Money page: removing the add-on before level 30 leaves the level cap at 30; the add-on overwrites some grenade-launcher patch changes; gold left in the casino lobby cash room vanishes. The Gun Runners' Arsenal bugs are in `items/item_packs.md`.
_source: https://fallout.fandom.com/de/wiki/Dead_Money 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:community-wiki]
- Controls: key remapping works on PC, there is a mouse-acceleration quirk in menus, and the controller works for player 1 only; no add-on-specific control remaps were found. No add-on-specific difficulty setting was found; Hardcore's sleep meter behaves differently in Dead Money and Old World Blues (see their nav files).
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://fallout.fandom.com/wiki/Dead_Money 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:community-wiki]
- Optional community fixes the PCGamingWiki page names for the add-on set (nothing in this guide depends on them): DXVK 2.3 d3d9.dll for stability, the Viva New Vegas guide, the Yukichigai Unofficial Patch (fixes vanilla and add-on bugs), Ultimate Edition ESM Fixes Remastered, xNVSE, NVTF, the 4GB patcher and a field-of-view slider mod. The stability topic below covers the ones already read.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:community-wiki]

## PC stability and fixes (self-contained topic)

Everything in this topic is **optional** and outside the vanilla baseline; nothing else in the guide depends on it, and the rest of the guide describes the unmodded game. The facts under "Vanilla" need no extra software.

### Vanilla (no mods)

- The latest official PC patch is 1.4.0.525, released July 7, 2011; it "fixes numerous issues and adds compatibility for Old World Blues". Earlier PC patches ran from 1.1.0.268 (October 20, 2010) to 1.3.0.452 (April 25, 2011).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_patches, https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://github.com/LootJunkieAzza/NVForever 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 3 sources, 1 language]
- The engine is Gamebryo on Direct3D 9.0c with a 32-bit executable (it may need the large-address-aware flag on modern systems). The 2010 launch was widely called buggy, and the patches helped.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Fixes that need no extra software: skip the intros, set the FOV, switch off mouse acceleration, windowed mode, Actor Fade, repair the launcher registry entries, and repair an `advlevel` aftermath with `rewardxp` (the ini lines are above and in `controls.md`).
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Caveats: Hardcore meters can vanish and the unpatched game can stop leveling; autosaves and quicksaves keep a `.bak` of the previous save; Steam Cloud holds up to 200 MB or 1,000 files; very large Saves folders slow the menus, so move old saves out.
_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://fallout.fandom.com/wiki/FOS_file 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Epic, Bethesda.net and Game Pass builds are not covered by the common patchers; the Bethesda.net build's recompiled executable is incompatible with most mods.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://www.nexusmods.com/newvegas/mods/62552, https://github.com/xNVSE/NVSE 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 3 sources, 1 language]

### FNV 4GB Patcher (optional)

- The problem it addresses: the 32-bit game is capped at 2 GB of address space and can crash with "out of memory" in heavy scenes, mostly with mods. The 2 GB figure comes from recall, not from a page, and was not confirmed from a page.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Hypothesis -- unverified]
- What it does: makes `FalloutNV.exe` "4GB aware" (the large-address-aware flag), backs up the original executable, and auto-loads NVSE / xNVSE when `FalloutNV.exe` is run. Run it as administrator once, then launch from Steam, the launcher or a mod manager.
_source: https://www.nexusmods.com/newvegas/mods/62552, https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- Limits: Steam and GOG only (Epic has a separate Epic Games Patcher; Bethesda.net and Game Pass are unsupported); needs the Visual C++ 2013 x86 runtime; it changes the executable. Version 1.5 is dated 2021-09-05.
_source: https://www.nexusmods.com/newvegas/mods/62552, https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://github.com/xNVSE/NVSE 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 3 sources, 1 language]

### NVSE / xNVSE, the New Vegas Script Extender (optional)

- It is an engine and scripting extension that works "without modifying the executable files on disk, so there are no permanent side effects". The original authors are Ian Patterson, Stephen Abel, Paul Connelly and Hugues LE PORS; xNVSE is maintained by korri123, cnf13, jazzisparis and Demorome; the latest version read is 6.4.9.
_source: https://github.com/xNVSE/NVSE 2026-12-08 · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:official-pr]
- Most mods depend on it, as do the plugins JIP LN NVSE, JohnnyGuitar, lStewieAl's Tweaks / Engine Fixes / Optimizations, NVTF, NVAC, ShowOff, MCM, UIO and FNV Mod Limit Fix.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas, https://www.nexusmods.com/newvegas/mods/66537, https://www.nexusmods.com/newvegas/mods/53635 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- Install: copy the .dll and .exe files into the game folder (not the Data folder, and not as a mod-manager mod) and launch through `nvse_loader.exe`, or through `FalloutNV.exe` if the game is 4GB-patched. If it crashes on start, run `nvse_loader` as administrator.
_source: https://github.com/xNVSE/NVSE, https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- Not supported: German No Gore, Xbox Game Pass / Microsoft Store and Bethesda.net builds.
_source: https://github.com/xNVSE/NVSE, https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

### Most-cited bug-fix and performance mods (optional)

| Mod | Problem solved | What it changes | Downsides | Documented at |
|---|---|---|---|---|
| NVTF, New Vegas Tick Fix (v10.61, August 2025) | micro-stutter from a tick-count bug, slow hashtable code, physics and lip-sync trouble above 60 FPS | NVSE plugin: tick fix, hashtable optimization, high-FPS fix; ini toggles | must remove NVSR (an older stutter remover) or they clash | Nexus mod 66537; PCGamingWiki |
| NVAC, New Vegas Anti Crash (v7.5.1.0, 2016) | access-violation crashes at known addresses | NVSE plugin with structured exception handling and sanity checks; runtime only | "not a cure-all"; German No Gore not fully supported | Nexus mod 53635 |
| DXVK (`d3d9.dll` next to the exe) | performance and crash reduction | Direct3D 9 to Vulkan wrapper | no official support; version 2.3 tested | PCGamingWiki |

_source: https://www.nexusmods.com/newvegas/mods/66537, https://www.nexusmods.com/newvegas/mods/53635, https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:official-pr]

Data and engine patches, described only by one-line summaries on PCGamingWiki (their own pages were not readable; the Yukichigai Unofficial Patch page was blocked by Cloudflare): Yukichigai Unofficial Patch (YUP), Unofficial Patch NVSE Plus and Ultimate Edition ESM Fixes Remastered fix quest, script and data bugs in the base game and DLC and change game data; lStewieAl's Tweaks and Engine Fixes, Engine Optimizations, JIP LN NVSE, JohnnyGuitar NVSE, Mod Limit Fix (255 plugins) and BSA Decompressor address engine bugs, load times, plugin limits and audio stutter and need NVSE. The Viva New Vegas guide (https://vivanewvegas.moddinglinked.com/) is a full modding guide; only its landing page was read.
_source: https://www.pcgamingwiki.com/wiki/Fallout:_New_Vegas 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
