# Fallout: New Vegas -- Limitations & Blocked Sources

Sources I found that look useful but couldn't fully fetch -- paywalls, Cloudflare, age gates, video-only content, etc. URLs preserved so the player (or another contributor) can open them in a real browser.

## How to read this file
- Each entry: topic, URL, block type, what I could glean, best alternative I did get to.
- Each per-topic file (in `puzzles/`, `[areas]/`, `items/`, `sections/`) also lists its own blocked sources at the bottom -- the player rarely needs to come hunting here.
- This file is the catch-all for sources that didn't fit a specific topic.

## Block types
- **paywall** -- content gated behind a subscription or article limit
- **cloudflare** -- Cloudflare bot challenge / 403 / 503 from WebFetch
- **video-only** -- YouTube or other video where the answer is shown visually; no readable text equivalent
- **age-gate** -- content blocked behind age verification
- **cookie-wall** -- popup or consent flow that broke the fetch
- **search-snippet-only** -- search engine returned a snippet but the page itself wasn't reachable
- **dead-link** -- URL was in another source but no longer resolves

- **robots-restriction** -- the external research runtime reports a robots access restriction
- **terms-restriction** -- a stated retrieval restriction was reported; preserve the actual evidence
- **javascript-dependent** -- useful content requires page execution the available tool did not perform
- **login-required** -- a signed-in session is required
- **access-not-checked** -- no content/access check was performed; never call this robots-blocked

## Scope of this guide (set at setup, 2026-12-08)

- Covers the base game plus all DLC (Dead Money, Honest Hearts, Old World Blues, Lonesome Road) and the small item packs (Gun Runners' Arsenal, Courier's Stash). The add-on research was ingested on 2026-12-09 (one researcher, five publications read); what it left unread is listed below.
- Facts describe the vanilla, unmodded PC game. One topic covers common PC stability fixes (the 4GB patch, NVSE, popular bug-fix mods); nothing else in the guide depends on them.
- No game install files were probed (`file_probe = skip`).
- Three tools are built: a collectible map (dots only for the base-game snow globes and skill books; magazines, unique weapons, unique armour and add-on items are listed without a position), a character planner (SPECIAL, skills, traits, perks, level plan; weapons and armour are not covered) and a save-file reader (`save_watcher.py`, header fields only, every field a candidate). The map and the planner carry their data inside the page and hide rows from view only, so hidden rows are still in the page source.
- The save reader was tested only on a made-up save fixture modelled on the documented layout (`save_schema.md`, `extract_tools/test_save_watcher.py`). No real save has been read, so every field it prints stays a candidate until checked against a real save.
- Achievements: the 25 add-on names were not checked against the live Steam list (16 of 75 names were seen there, all matching). 3 base-game and 5 add-on achievements are deferred (no resolved trigger or quest window yet; see `achievements.md`).
- Open conflict: whether the Ring-a-Ding-Ding reset also clears fame (both page statements are kept below).
- Not covered: support items, quest walkthroughs, build guides, the experience table and add-on gear stats.

## Companion tools

Candidates found by one combined search on 2026-12-08 (Stage 0). None were opened at setup; the first-pass research run opened most of them on the same day and its access results are appended to each line as "first-pass check". Unread coverage is not confirmed game data.

- **Game8 interactive map** -- https://game8.co/games/Fallout-New-Vegas -- search snippet says snow globes, skill books and fast-travel points; says 7 base-game snow globes and 4 more in DLC. Access: not checked (a free-account feature gate is suspected, unconfirmed). Checked 2026-12-08. First-pass check (2026-12-08): page readable; its counters (39 unique weapons, 51 skill books, 7 snow globes, 23 unique armor, 13 power armor, 8 companions, 5 vaults, 184 fast-travel points, 46 side quests) are readable as text but the pin data is not. Second-pass check (2026-12-08): the legend counters were read again (the same numbers); two Game8 pages on unique armor and power armor were read whole through the local browser fetch, but the pin positions are not in the page text. Game8's "All Unique Weapon Locations" page (https://game8.co/games/Fallout-New-Vegas/archives/454153) answered HTTP 403 to a plain fetch in the second research pass and was not retried.
- **Gamer Guides map** -- https://gamerguides.com/fallout-new-vegas/maps -- skill books, unique weapons and armor, snow globes per snippet. Access: not checked. Checked 2026-12-08. First-pass check (2026-12-08): the page says "Coming Soon!" with 0 maps and 0 markers, so no map exists there; recheck later. Second-pass check (2026-12-08): the map page was not opened again; the site's trophy page for The Courier Who Broke the Bank was read.
- **Gamestegy map** -- https://gamestegy.com/fallout-new-vegas/maps/mojave-wasteland -- filterable categories per snippet. Access: not checked; likely javascript-dependent. Checked 2026-12-08. First-pass check (2026-12-08): only the legend is readable (7 snow globes, 60 unique weapons, 53 skill books, 8 companions, 18 vendors, 5 vaults; 195 pins in all); the markers themselves were not readable. Second-pass check (2026-12-08): the legend text was read again (942 characters, same counts); the pin coordinates are not in the page text, so the map's coordinate frame stays unrecorded.
- **srt4rulez interactive map (GitHub)** -- https://github.com/srt4rulez/fallout-new-vegas-interactive-map -- skill books and snow globes with browser-stored found-progress per snippet. Access: not checked. Checked 2026-12-08. First-pass check (2026-12-08): readable through the GitHub API; the marker file holds 53 skill books and 7 snow globes with coordinates (pixel positions on its map image, frame undocumented); last push 2024-06-17. The live map at https://srt4rulez.github.io/fallout-new-vegas-interactive-map was not opened. The README also names gamemapscout (http://www.gamemapscout.com/falloutnewvegas_interactive.html), not opened. Second-pass check (2026-12-08): README, the map component and the marker file were read through the GitHub API; the map is a Leaflet map with bounds (0, 0) to (1024, 1024) over an image named `mojave-wasteland-map.jpg` (pixel size not read), so a marker's top-left pixel on a 1024-square image is x = lng, y = 1024 - lat (details in `items/collectibles.md`, "World-map tool data"). The second research pass gave the last commit as 2022-12-09, which differs from the first pass's "last push 2024-06-17"; the two dates may measure different things (commit date versus push date) and were not reconciled. gamemapscout still not opened.
- **Nexus Mods fan map** -- https://www.nexusmods.com/newvegas/mods/57245/ -- unique items, skill books, snow globes per snippet. Access: not checked (Nexus pages often require a browser session). Checked 2026-12-08. First-pass check (2026-12-08): page readable; it describes annotated map images (uniques, skill books, snow globes and the DLC maps); the images were not opened. Second-pass check (2026-12-08): not retried (Cloudflare per the first research pass); not read.
- **Completionist checklist mod** -- https://www.nexusmods.com/newvegas/mods/70427 -- collectible checklist, mod-based so outside vanilla scope. Access: not checked. First-pass check: not opened.
- **GamesRadar snow globe guide** -- https://gamesradar.com/fallout-new-vegas-snow-globe-guide -- snow globe locations per snippet. Access: not checked. First-pass check (2026-12-08): readable but cut off at 7,000 characters; it lists all 7 globes with directions.
- **Wand interactive map and checklists** -- https://wand.com/maps/fallout-new-vegas-ultimate-edition -- found in the second research pass. Second-pass check (2026-12-08): checklist pages read in German, Polish and English (counts and name lists; the map is for the Ultimate Edition, so it includes DLC). Its English star-bottle-cap checklist has 50 pins totalling 55 caps. Pin coordinates are not in the page text.
- **GameBanshee location pages** -- https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php and five sibling sector pages -- found in the second research pass. Second-pass check (2026-12-08): readable, a location-organized inventory (the fourth source class for location topics): 189 numbered pins over six compass sectors, plus ten per-zone pages. No coordinates. All GameBanshee pages count as one publication.
- **Fallout wiki world-map page and maps** -- https://fallout.fandom.com/wiki/Fallout:_New_Vegas_world_map -- found in the second research pass. Second-pass check (2026-12-08): the text was read; the map images were not fetched. The SuperCheats Mojave map image (http://www.supercheats.com/guides/files/guid/fallout-new-vegas/mojave-wasteland-map.gif) is named on that page and was not fetched.
- **GamePressure maps** -- https://www.gamepressure.com/falloutnewvegas/world-map/z129bd and https://www.gamepressure.com/falloutnewvegas/maps/z329c5 -- found in the second research pass search results; not read.
- **Official Game Guide transcript (zone-numbered inventory)** -- https://fallout-archive.fandom.com/wiki/Fallout:_New_Vegas_Official_Game_Guide_Collector%27s_Edition_Tour_of_the_Mojave_Wasteland -- Second-pass check (2026-12-08): readable (82,135 characters saved); only the contents list, the zone list and the Zone 2 overview paragraph were read. The same text on https://fallout.wiki/wiki/Fallout:_New_Vegas_Official_Game_Guide/Tour_of_the_Mojave_Wasteland met a Cloudflare challenge and was not bypassed.

- **Gear and system data tools found in the gear research pass** (access check 2026-12-09): Fallout wiki item pages (weapons, armour and clothing, consumables, crafting, weapon mods, ammunition with Form IDs; read whole; plain fetch answers 403, browser fetch reads them); StrategyWiki (gameplay and reputation, stub-thin, readable); Game8 weapon list (https://game8.co/games/Fallout-New-Vegas/archives/453933) and Repair page (https://game8.co/games/Fallout-New-Vegas/archives/456468), readable by browser fetch; SuperCheats armour, recipes and difficulty tables (2010-era ASCII tables, user-submitted, readable); Gamer Guides "Hardcore Mode Blues" (readable; item databases exist, not read); SegmentNext weapons by class with vendors (readable; says it copies the Fallout wiki and Game8 damage); GECK wiki and xEdit for exact game settings (not read); the Game8 "IDs and Item Codes" list (not read). GameBanshee, GameFAQs, IGN and Gamestegy gear pages were not accessed in the gear research pass.

- **Tools checked in the add-on pass** (access check 2026-12-09): the Fallout wiki snow-globe table gives all four add-on globes as text locations (read); Wand's Ultimate Edition checklist includes add-on content but gives counts only, with no split per add-on (read; it also lists a Sierra Madre vending-machine tool); the Game8, Gamer Guides, Gamestegy, srt4rulez, Nexus fan-map and GamesRadar entries above were not re-checked (their earlier results stand: no add-on pins with coordinates were found); Steam Community guides, GameBanshee's add-on pages and StrategyWiki were not tried. No add-on map with pin coordinates is held, so add-on collectibles have no map positions.

This list is not an exhaustive discovery; absence of other tools does not mean none exist.

## Entries

### Fallout Wiki (fallout.wiki) -- achievements page
- Source: https://fallout.wiki/wiki/Fallout:_New_Vegas_achievements_and_trophies
- Block type: cloudflare (HTTP 403 from WebFetch; Cloudflare "Just a moment" challenge from the headless browser fetch, 2026-12-08)
- Why I think it has the answer: community wiki with a per-achievement page layout.
- What I could glean before the block: nothing.
- Best alternative I did get to: Steam Community checklist guide https://steamcommunity.com/sharedfiles/filedetails/?id=2523650299 (names only).

### Steam Community achievements page -- partial render
- Source: https://steamcommunity.com/stats/Fallout:NewVegas/achievements
- Block type: javascript-dependent / partial (only 26 of 75 names reached the fetcher; the page header reports 75)
- What I could glean before the block: 26 names with global completion percentages and the total of 75.
- Best alternative I did get to: the checklist guide above for the other 49 names.
- Recount at first-pass ingestion (2026-12-08): a fresh fetch rendered a different partial list, 16 of 75 names, all matching the corpus.

### Reddit (r/falloutnewvegas, r/FalloutMods)
- Source: https://www.reddit.com/r/falloutnewvegas/ [Reddit source unreachable -- canonical URL: https://www.reddit.com/r/falloutnewvegas/]
- Block type: login-required (the reader tool reported "unavailable"; old.reddit.com redirected to a login page; the ladder stopped, no bypass; 2026-12-08)
- Why I think it has the answer: build advice and stability threads.
- What I could glean before the block: nothing.
- Best alternative I did get to: none; open the subreddit signed in and save the top threads by hand.

### Yukichigai Unofficial Patch and the independent Fallout wiki
- Sources: https://www.nexusmods.com/newvegas/mods/58277 (YUP change list) and https://fallout.wiki/wiki/Fallout:_New_Vegas_Perks (perks and unique weapons pages seen in search results)
- Block type: cloudflare (a challenge page from the local browser fetch; not bypassed; 2026-12-08)
- Best alternative I did get to: the Fallout wiki on fandom.com (read through the local browser fetch) and PCGamingWiki one-line summaries.

### Viva New Vegas guide
- Source: https://vivanewvegas.moddinglinked.com/
- Block type: partial (landing page only; `/stability.html` returned 404 on 2026-12-08)
- Best alternative I did get to: PCGamingWiki and the mod pages.

### Not read in the first research pass (names kept so a later pass can open them)
- Perk, skill and build pages on GameFAQs, IGN, Gamer Guides, SegmentNext, GameSkinny, Supercheats, TheGamer and Game8's perks list (https://game8.co/games/Fallout-New-Vegas/archives/455491): not opened (call budget); use to cross-check perks and builds.
- GamesRadar's unique-weapons guide, videogamesblogger's guide and aelgames (one search summary flagged aelgames as containing errors): not opened.
- Polish and German guides (for example gry-online.pl, https://www.gry-online.pl/S024.asp?ID=1064): not opened; no German or Polish table surfaced in search.
- YouTube and speedrun route videos: nothing was transcribed.
- Fallout wiki pages for weapons, armor and clothing, chems, locations, quests, companions, factions and weapon mods: not fetched.
- TrueSteamAchievements, Exophase and Epic achievement pages (hidden flags and rarity): not opened.
- Save parsers: GitHub NVForever `crates/fnv-save/src/fos.rs` and `tools/capture/fos/parser.py`, Vortex `GamebryoSaveGame.ts`, Amethyst Mod Manager `header.py`, slaterain/nv-rs `save_out.rs`; UESP Oblivion and Skyrim save pages; libnvs / libfos; a 2010 gamesas.com forum thread on `.fos` files (certificate error from the browser fetch; unreadable). See `save_schema.md`.

### Not read in the second research pass (names kept so a later pass can open them; 2026-12-08)
- Official guide tour on the independent Fallout wiki -- https://fallout.wiki/wiki/Fallout:_New_Vegas_Official_Game_Guide/Tour_of_the_Mojave_Wasteland -- block type: cloudflare (challenge page from the local browser fetch, verdict blocked; no bypass tried). A person can open it in a normal browser.
- Game8 "All Unique Weapon Locations" -- https://game8.co/games/Fallout-New-Vegas/archives/454153 (and /454523) -- plain fetch answered HTTP 403; the first research pass read it through the local browser fetch; not retried in the second research pass. Would settle the Dinner Bell and Lucky disagreements from Game8's own text.
- Not attempted for lack of time in the second research pass: GamesRadar's unique-weapons guide (https://www.gamesradar.com/fallout-new-vegas-unique-weapons-guide), SegmentNext's unique-weapons guide and skill-books page, IMFDB and TheGamer weapon pages (a search summary put Lucky in the Bison Steve hotel), the gry-online.pl world atlas (Polish), PC Games walkthrough chapter pages 2 to 47 (German), the Shazoo walkthrough parts (Russian), and Nukapedia quest pages for every quest except Ring-a-Ding-Ding!. The last gap is why 18 of the 21 quest-named achievements have no stated point-of-no-return window. The Nukapedia endings page (https://fallout.fandom.com/wiki/Fallout:_New_Vegas_endings) was not fetched in the second research pass.
- Reddit (r/fnv, r/falloutnewvegas) -- https://www.reddit.com/r/fnv/ [Reddit source unreachable -- canonical URL: https://www.reddit.com/r/fnv/] -- the reader tool reported "unavailable" once; no thread URL was found, so the ladder (old.reddit.com, .json, archive.ph) was not tried; 2026-12-08.
- Video walkthroughs -- no video was transcribed in the second research pass (a speedrun glitch-guide video is linked from https://www.speedrun.com/fallout_nv/guides/6q5d0: https://www.speedrun.com/fallout_nv/guide/1k53e).
- Yukichigai patch page and the Nexus fan map (https://www.nexusmods.com/newvegas/mods/57245/) -- Cloudflare per the first research pass; not retried.

### Pages cut off by the fetch size limit
- These Fallout wiki pages were read only in part in the first two research passes: skills (16,000 characters), skill magazines, ammunition, reputations, endings, Karma, consumables and crafting (gear pass re-read consumables, crafting, ammunition and weapon mods in full and the reputations page to 80,000 of 83,489 characters; its Bugs section is unread); also the Nexus page for NVAC. Parts not read are not claimed.
- The second research pass partial reads: the official guide transcript (82,135 characters saved; only the contents list, the zone list and one overview were read), the Fallout wiki quests page (the whole 50,491-character page was saved, but only the tutorial, main-quest, faction-arc and eight named side-quest rows were used), and one achievement news page read through a summarizing extract (MLW Games, not the full text). Parts not read are not claimed.

### Not read in the gear research pass, and what the gear research pass could not fill (2026-12-09; names kept so a later pass can open them)
- Access results (gear pass check, 2026-12-09): the Fallout wiki Hardcore page under its old title (https://fallout.fandom.com/wiki/Hardcore_mode_(Fallout:_New_Vegas)) does not exist (404, no text); Game8 pages answer HTTP 403 to a plain fetch and are readable through the local browser fetch; Gamer Guides, SuperCheats, SegmentNext, PC Gamer, StrategyWiki and GameStar read normally; the independent Fallout wiki (fallout.wiki) was blocked by a Cloudflare challenge in the first two research passes and was not retried. GameBanshee gear pages were not tried in the gear research pass (the first two research passes read its location pages).
- Not read (names kept): other Game8 weapon, armour and chem pages (https://game8.co/games/Fallout-New-Vegas/archives/454158, 454154, 454134, 454133); Gamer Guides item database pages; SuperCheats weapons and food pages (a search snippet flags the weapons page as under construction); the GECK wiki (https://geck.uesp.net) and Nexus Mods documentation for exact game settings (difficulty, repair, ammo weights), seen only as search snippets; the Game8 "IDs and Item Codes" list; GameFAQs, IGN and Gamestegy gear pages. No reddit thread was read (the reader answered "unavailable"; [Reddit source unreachable -- canonical URL: none found]). No video was found or transcribed; one German article (GameStar, a mod article) was the only non-English source.
- Unverified search-result snippets, never page reads and not used as facts: a Nexus Mods post (a Fallout 3 port of a mod) listing player damage 3 / 2.25 / 1.5 / 1.125 / 0.75 and damage taken 1 / 1.5 / 2 / 3 / 4 for Very Easy to Very Hard; another Nexus snippet putting Very Hard player damage at 0.75x (both conflict with the StrategyWiki and SuperCheats table); a Nexus page naming the game settings fRepairMin, fRepairMax and fRepairScavengeMult; a Giant Bomb table for the weapon repair kit (+10% at Repair 0-24, +15% at 25-49, +20% at 50-74, +25% at 75-99); Game8 snippets on a 75% condition rule (0.67% of damage and DT lost per condition point). Page addresses were not recorded.
- Gaps (not on the pages read): where first sold, other placements, leveled-list level and internal item name for every weapon, armour and consumable row; mod prices, the vendor-to-tier mapping of mods (the tick grid did not survive the capture) and the first-sold vendor of each mod; where each campfire "Recipe" item is found and recipe yields; the AP pool formula, AP regeneration, range and cover effects, crippling numbers, critical meter, Luck and the hit-chance cap in VATS; difficulty effects on followers, experience, barter and loot, and menu labels by platform; vendor repair prices, repair-stock lists and the numeric repair formula; armour equipment-slot effects (hides hair, covers head and body); the in-game cures for addiction (doctor, Addictol, time); karma by faction; the faction relationship matrix in published form; the "Forgiving" marks of the NPC groups; the last 6,000 characters of the reputations page (its Bugs section); the White Glove Society's Consequences section is empty on the page; the page's Primm entry is unused.
- Source floor: no fact reached the 5-source floor; the Hardcore and difficulty topics have 3 to 5 publications, weapon, armour, consumable, crafting and mod tables rest on the Fallout wiki with 1 to 2 spot checks (SuperCheats and Game8 spot checks compared only some columns, so only those columns are Confirmed).
- The gear research's row counts do not match the printed tables in several places (clothing, light and medium armour, helmets; mods 29 weapons and 52 mods against 30 rows and 50 mods; hand loads 11 against 13 named; production recipes 33 against 37 lines; the weapon spot check's 49 agreed of 62 against 47 named); no row was dropped and totals should be recounted against the Fallout wiki pages before they are quoted.

### Not read in the add-on pass, and what it could not fill (2026-12-09; names kept so a later pass can open them)
- Run mode: one agent, no sub-agents, the free fetch ladder only. WebFetch on fallout.fandom.com answered HTTP 402 (three pages), so the Fandom pages went through the local browser fetch; one curl at the Fandom API was refused by the permission layer and was not retried or worked around. No paid scraping service was used.
- Not done: no video segment was transcribed for any add-on; the Reddit reader answered "unavailable" once and no thread was read (no canonical thread was identified, so none is listed); no Steam Community guide, GameBanshee page, independent fallout.wiki page or Russian page was read; the German pages for three of the four story add-ons were fetched truncated (the fourth whole) and the Polish page was read for one add-on only. The human Steam store page is an age gate, so Steam's public JSON was read instead (2026-12-09).
- Item stats (damage, DT, weight, value, skill and strength requirements) were not read for any add-on item except two requirement lines (`items/dlc_gear.md`).
- Sources found by search and not read: the independent fallout.wiki pages on the Papa Khan armor and on Dead Money creatures (https://fallout.wiki/wiki/Papa_Khan_armor; a Cloudflare challenge answered the independent wiki on 2026-12-08, not re-tested); an AlteredGamer Dead Money walkthrough (https://www.alteredgamer.com/fallout-new-vegas/118208-dead-money-robbing-the-vault); two Steam Community discussion threads on add-on order and gear (https://steamcommunity.com/app/22380/discussions/0/2763442118824964645 and https://steamcommunity.com/app/22380/discussions/0/3174449951067190798/?ctp=5), a usable class (b) forum source; Nexus Mods pages 40725, 60910 and 72139 and one Nexus forum thread about modifying a Dead Money sequence (datamining class). Fandom pages not fetched: skill books, skill magazines, challenges, implants, crafting, the per-quest pages for each add-on's ending quests, and the Sierra Madre location page.
- Not covered: whether the Dean's Electronics skill book at the abandoned Brotherhood bunker belongs to the base game or to Dead Money (no add-on page lists it); GRA recipes, benches and vendor stock; Hardcore ammo effects; the effect of Gun Runners' Arsenal's one perk; per-add-on skill-book and skill-magazine lists and totals; the positions of the Divide's eyebot boards, warheads and posters, Dead Money's stashes and cards, and the tenth Sink appliance; whether the Skilled trait stacks and whether the Wild Wasteland trait can be re-assigned at the Auto-Doc; level-50 .fos save fields; rest and save points per add-on zone; the trigger quests of two Honest Hearts achievements; the load order of the add-ons.
- Source floor: no fact reached the 5-source floor; the best-supported facts (the level-cap rows of three add-ons) have 3 publications; most rest on the Fallout wiki family alone (every page of it, in English, German and Polish, counts as one publication).
- The add-on research result labelled many facts "Confirmed: 2 or 3 sources, 2 or 3 languages" where all references were Fandom pages; those were relabelled Single source at ingestion (25 relabels in the first half of the result and 11 in the second).

### Logged at add-on ingestion (2026-12-09): conflicts kept with both values
- Dead Money point of no return: the radio room at the end of the bunker hall (Fandom, German page) against the vault terminal that seals the doors (SegmentNext); they are read here as two different points (`nav/dead-money.md`).
- Which Courier's Stash pack holds which gun: the Stash page and Steam give one map; the Fandom unique-weapons page says three of the four guns come "with Courier's Stash or the Classic Pack" (`items/item_packs.md`).
- Gun Runners' Arsenal counts: weapons 27 (Steam) against 38 entries including 12 base variants (Fandom); ammo 29 against 27; challenges "over twenty" against 21 (Fandom) against 25 (SegmentNext); recipes 18 (Steam only) (`items/item_packs.md`).
- Papa Khan helmet: "unused" and "obtainable" in the same search snippet; the Fandom wiki has no helmet page.
- Honest Hearts recommended level: 10 and up (guides and forums, per SegmentNext) against about 16 (one wiki, per SegmentNext); a quest's giver on the quest page against the endings page; a perk's effect (+10% against +25% per limb, English against German).
- Old World Blues: the German page (fetched truncated, read only as far as its challenges heading) claims a companion exception that the English page does not mention, so the conflict stays open; the number of votes needed for the peaceful route (3 needed, 4 quests marked) against SegmentNext's "finish the four side quests"; 35 locations (challenge table) against 36 named places; nine named Sink appliances against ten needed.
- Lonesome Road: the final choice makes two Mojave sites "appear" and also "destroys" one of them (the verb for the second site is missing); ED-E repairs weapons once per 13 hours (SegmentNext) against once a day (Fandom perk text).
- Companion perks: one effect is +50% on the English page and +25% on the Polish page; the English value of one Dead Money recipe perk was not captured (only the German page's value is held); another perk's effect is +50% (English) against +150% (German), and the in-game text is wrong.
- Gun Runners' Arsenal: a hostile seller "blocks three weapons from the Vendortron" although the seller and the Vendortron are listed as separate vendors.
- Achievement wording: one trigger is worded "confront" on the Fandom page and "kill" in the challenge version; one achievement's points are 30 (English, German) against 40 (Polish) and its name has three spellings; one name differs in letter case between the stub list and the Fandom page.
- Skilled trait: `items/abilities.md` states that it stacks its +5 when picked again; the add-on research could not verify that and marked it unverified.
- Wand's whole-game counts (skill books 32, skill magazines 24, unique armor 4) against the held totals (`items/collectibles.md`).
- The add-on research's own summary said all 25 achievements have a resolution, but its table gave 20 resolved, 3 partial and 2 deferred.

## Unresolved source conflicts (logged at first-pass ingestion, 2026-12-08)

Each is kept with both values in the corpus and tagged `[Contradicted across sources -- see notes]`. A later phase with a second independent publication should settle them.
- Comprehension perk: the Fallout wiki says +1 point per skill book and double for magazines; StrategyWiki says double for both (`items/abilities.md`).
- Lead Belly requirements: Endurance 5 or Survival 40 (Fallout wiki) versus Endurance 5 (StrategyWiki). Slayer requirements: Agility 7 and Unarmed 90 versus Strength 7, Agility 7 and Unarmed 90. Paralyzing Palm and Laser Commander effect details also differ between sources (`items/abilities.md`).
- Black Widow / Lady Killer and Cherchez La Femme / Confirmed Bachelor: StrategyWiki cross-assigns which perk belongs to which sex; the Fallout wiki pairing is used.
- Skill-book total: 52 (Fallout wiki), 53 (two maps), 51 (Game8); the 52 versus 53 gap in the first research pass's reading is one Dean's Electronics copy that the Fallout wiki counts as Dead Money content. The second research pass added: a 2010 Russian list shows only three Duck and Cover! copies, which explains 51 versus 52; the 53 needs a fifth Big Book of Science that no page read identifies (`items/collectibles.md`).
- Skill-magazine totals: 236 permanent placements (Fallout wiki) versus a 213 headline on SegmentNext whose own sections add to about 284; per-type counts differ between the two; the rows listed in the corpus add to about 260 against 236, so the located total is unreconciled (`items/collectibles.md`).
- Unique weapon locations: Lucky (Bison Steve hotel gift shop per the Fallout wiki, GameBanshee, the Steam guide and a speedrun route; Vikki and Vance casino cashier safe per Game8, StrategyWiki and the official guide transcript), Dinner Bell (The Thorn reward per the Fallout wiki, the Steam guide, StrategyWiki and a speedrun route versus a shack at the old nuclear test site per Game8, whose page could not be re-read in the second research pass), Gobi Campaign rifle (gun case, footlocker or weapon box; all agree on Very Hard), YCS/186 (camp east of versus north of Brooks tumbleweed ranch), Ranger Sequoia (the Fallout wiki has a page for it as a normal weapon; the Steam guide lists it as unique; StrategyWiki's list and the Fallout wiki's unique list do not) (`items/weapons.md`).
- Location totals: 184 fast-travel points (Game8), 189 numbered pins (GameBanshee), 190 marked locations (Fallout wiki), 195 legend pins (Gamestegy); the Fallout wiki's 545 named locations are the sum of components that add to 538 (`nav/world_map.md`).
- Region partitions: the official guide's six zones and GameBanshee's six sectors disagree on membership (`nav/architecture.md`).
- Unique armor and power armor counts: Game8's legend says 23 and 13; its tables list 25 entries (29 pieces) and about 20 power-armor location mentions (`items/armor.md`).
- Localization class (hybrid): one wiki and its mirror; no page states a class. The second-pass result's "Confirmed: 3 sources" label counted three pages of that one publication, and second-pass ingestion relabelled it single-source (`nav/architecture.md`). Several other second-pass labels were relabelled the same way (34 labels in all).
- Mormon Fort snow globe container: tower shelf (Fallout wiki) versus bookcase in Julie Farkas' room (GamesRadar) (`items/collectibles.md`).
- Cass and Evil Karma: "no grace period" in one passage versus warnings at -100 and -150 on the Karma page (`mechanics.md`).
- Unique weapon totals (36 StrategyWiki, 39 Game8, 40 a speedrun route with item packs, 57 Wand, 60 Gamestegy and the Fallout wiki list) are kept side by side; scope (expansion and item-pack content included or not) is a likely cause but is not proven (`items/weapons.md`).
- Unverified figure carried as a hypothesis: the 2 GB address-space cap behind the 4GB patcher (`settings.md`).

### Logged at gear ingestion (2026-12-09)

Both values are kept in the corpus and tagged `[Contradicted across sources -- see notes]` unless noted.
- Hardcore turn-back-on: the Fallout wiki says it can be turned back on (the achievement becomes unobtainable); SuperCheats says it cannot (`mechanics.md`).
- Powder Gangers level 3: 50 points (summary table) against 30 (per-group table) on the same Fallout wiki page; the guide holds 50 and keeps 30 (`factions/powder-gangers.md`).
- Novac motel key: Smiling Troublemaker or better (Fallout wiki reputations page, the gear research pass) against Accepted (held from the first two research passes) (`reputation/fame-infamy.md`).
- NCR Ranger safehouse key and monorail: Good-Natured Rascal or better (gear pass) against Liked (held from the second research pass) (`factions/ncr.md`).
- Followers lab coat: a reward at Idolized (gear pass armour page) against "when the Followers like you" (held, Game8) (`items/armor.md`).
- Recipe components and skills, Fallout wiki against SuperCheats (16 rows in `items/materials.md`), including Stimpak and Super stimpak (Science 70 and 90 against "MED" 70 and 90), Rocket, Party Time Mentats and Slasher (Science 50 against Survival 50) and the Nuka-Cola recipes.
- About 20 weapon rows, Fallout wiki against Game8 (damage or critical multiplier; `items/weapons.md`), 9 armour rows against SuperCheats (`items/armor.md`), Nuka-Cola Quartz and Victory values and the stimpak HP values against SuperCheats (`items/consumables.md`), the Chainsaw, Ripper and Thermic lance damage cells read from a footnote, and the Gauss rifle cells per shot.
- Hardcore fast travel: the Fallout wiki says it costs needs, Gamer Guides says it also heals (both can hold); the PC Gamer "rockets weigh three pounds" against the wiki's Missile 1.5 and Mini nuke 3 (`items/ammo.md`).
- Skill shortfall: the guide's earlier text says skill minimums penalize VATS accuracy and sway; SegmentNext says a skill shortfall does nothing in the unmodified game (`mechanics.md`).
- Scope of seven unique weapons the guide listed as base-game although their Form IDs marked them as add-on: settled on 2026-12-09 in the add-on pass (six belong to add-ons and one to the Gun Runners' Arsenal pack; the table is in `items/dlc_gear.md`, and the rows in `items/weapons.md` now carry the add-on name). Which Lonesome Road launch target locks out which grenade rifle stays an inference from the cited pages. The Papa Khan helmet is still unsettled: one search snippet of an unread page calls the armor and helmet unused, and the printed guide lists the helmet as obtainable (`items/armor.md`).
- Ring-a-Ding-Ding reset: the quest page's bug note says the NCR fame is reset and stuck at Neutral if Things That Go Boom is started first (the Legion case "may persist"), while the reputations page says the intended resets (Mr. House's or Benny's invitation, Benny's chip) clear the negative (infamy) pool. Neither page says whether the intended reset also clears fame; both statements are kept (`sections/achievement_quests.md`, `reputation/fame-infamy.md`).
- Superseded by the gear research pass (rewritten in place): the claim that the electric hot plate is a base-game cooking station (it is found only in expansion areas); the "weapon mod skill requirement unknown" line (none is needed).

## Always-blocked categories

- Randomized content per save (loot tables, random encounters) cannot be given as fixed fact. Research should state the mechanism or drop-table rule, not a single result.
- Visual-only information (screenshot-only maps, video-only demonstrations) has no text equivalent; flag it rather than guess.
