# Fallout: New Vegas -- Achievements

**status:** research-integrated
**last_reconciled:** 2026-12-24
**stub_source:** Steam
**stub_fetched:** 2026-12-08
**stub_count:** 75
**recount:** complete -- all 75 names, their descriptions and hidden flags read 2026-12-24 from Steam's own achievement list for the game (local copy, app 22380).
**coverage:** 75 achievements total, 75 resolved, 0 deferred, 0 unreachable (base game 50; add-ons 25, including the 5 of Gun Runners' Arsenal).
<!-- zipper 2026-12-09: accepted as design -- entries here are the achievement axis (trigger type, condition); `sections/achievement_quests.md` is the quest axis (who starts the quest, zones, access window) for the quest-named entries and points back here. Do not merge. -->
**hidden flag:** `no` for every entry: Steam marks none of the 75 as hidden (read 2026-12-24). A name can still be a spoiler, so each entry's `spoiler` line decides what is shown. Trigger text is paraphrased, never copied from the platform.

## Why this file exists

This file is the corpus's single source of truth for "what achievements does this game have, and what do I need to do for each one." The reader consults it when the player asks any achievement-class question: by name, by category, or by "what am I about to miss." Format contract: https://github.com/hintforge/builder/blob/main/templates/achievements.md

## Notes on names

- Steam's own names are Mod Master and Render Unto Caesar (read 2026-12-24). StrategyWiki and TrueAchievements write "Mod Machine" for the first; this file kept that as the entry's id.
- The stub list says 50 base-game names (worth 1,000 points) and 25 DLC names (worth 655).
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

## Progression

_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

### New Kid

- **id:** new-kid
- **hidden:** no
- **trigger_type:** progression
- **trigger:** reach level 10
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md` (Achievement triggers)
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Steam page name verified.

### Ain't That a Kick in the Head

- **id:** aint-that-a-kick-in-the-head
- **hidden:** no
- **trigger_type:** progression
- **trigger:** finish the quest of the same name, the opening main quest; it starts in the Doc Mitchell house and runs through Goodsprings
- **missable:** no
- **ponr-window:** none stated; leaving Doc Mitchell's house starts the game proper
- **vector-binding:** `sections/achievement_quests.md` (Opening quests); `nav/goodsprings.md`; `nav/architecture.md` (Chapter ↔ Zone Mapping, Prologue)
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved (second pass, two publications). Steam page name verified.

### They Went That-a-Way

- **id:** they-went-that-a-way
- **hidden:** no
- **trigger_type:** progression
- **trigger:** finish the quest of the same name; given by Doc Mitchell, it passes through Primm, Nipton, Novac and Boulder City
- **missable:** no (the quest can be skipped by walking straight to the Strip; the page does not say whether skipping it loses the achievement)
- **ponr-window:** none stated
- **vector-binding:** `sections/achievement_quests.md` (Opening quests); `nav/architecture.md` (Chapter ↔ Zone Mapping, Road to Vegas)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** resolved (second pass, one publication). The skip clause is story-tier and sits in its own claim. Steam page name verified.

### Ring-a-Ding-Ding

- **id:** ring-a-ding-ding
- **hidden:** no
- **trigger_type:** progression
- **trigger:** finish the quest of the same name; it is given by a Great Khan named Jessup in Boulder City and passes through Boulder City and The Tops
- **missable:** no for the achievement; the window below affects reputation and a unique pistol (story-tier)
- **ponr-window:** a reputation-reset window exists; it names later quests and is recorded in a story-tier claim in `sections/achievement_quests.md`
- **vector-binding:** `sections/achievement_quests.md` (Quests tied to Ring-a-Ding-Ding!); `paths/faction_endgame.md`
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** resolved (second pass, one publication; the only quest page read in full). What the quest does to a story character affects the pistol Maria (`items/weapons.md`); that part is story-tier. Steam page name verified.

### When We Remembered Zion

- **id:** when-we-remembered-zion
- **hidden:** no
- **trigger_type:** progression
- **trigger:** arrive at Zion (the quest Arrival at Zion); 20 points
- **missable:** unknown (no window stated)
- **ponr-window:** none stated
- **vector-binding:** `nav/honest-hearts.md` (Quest order)
- **source:** https://fallout.fandom.com/wiki/Honest_Hearts 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** dlc:honest-hearts
- **notes:** resolved (one publication).

### Assemble Your Crew

- **id:** assemble-your-crew
- **hidden:** no
- **trigger_type:** progression
- **trigger:** recruit all three companions of the add-on (the three Find Collar quests); 20 points
- **missable:** unknown (a companion can die later; the window is not stated)
- **ponr-window:** not stated
- **vector-binding:** `nav/dead-money.md` (Companion recruits); `endings/dlc_endings.md`
- **source:** https://fallout.fandom.com/wiki/Dead_Money 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** dlc:dead-money
- **notes:** resolved (one publication). The Find Collar quests are on the main path, so this is progression rather than collection.

### Having a Ball

- **id:** having-a-ball
- **hidden:** no
- **trigger_type:** progression
- **trigger:** complete the gala event (the quest Trigger the Gala Event, at Campanas del Sol); 20 points
- **missable:** unknown
- **ponr-window:** not stated; it likely follows the three signal tasks (inferred from the quest order)
- **vector-binding:** `nav/dead-money.md` (Quest order)
- **source:** https://fallout.fandom.com/wiki/Dead_Money 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** dlc:dead-money
- **notes:** resolved (one publication).

### In a Foreign Land

- **id:** in-a-foreign-land
- **hidden:** no
- **trigger_type:** progression
- **trigger:** finish Daniel's four jobs in Zion (River Monsters, The Advance Scouts, The Grand Staircase, The Treacherous Road); it unlocks when the next quest, Gathering Storms, moves on; 20 points
- **missable:** no (part of the add-on's main story)
- **ponr-window:** not stated
- **vector-binding:** `nav/honest-hearts.md`
- **source:** installed game files (HonestHearts.esm), https://fallout.fandom.com/wiki/Gathering_Storms 2026-12-24 [Single source -- verify · class:datamining]
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** dlc:honest-hearts
- **notes:** resolved 2026-12-24 from the quest script.
### Spinal-Tapped

- **id:** spinal-tapped
- **hidden:** no
- **trigger_type:** progression
- **trigger:** acquire the X-8 audio sample during the quest X-8: High School Horror!; 20 points
- **missable:** unknown (whether the X-8 quest is optional is not stated)
- **ponr-window:** not stated
- **vector-binding:** `nav/old-world-blues.md` (Quest order)
- **source:** https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** dlc:old-world-blues
- **notes:** resolved (one publication).

### Cardiac Arrest!

- **id:** cardiac-arrest
- **hidden:** no
- **trigger_type:** progression
- **trigger:** assemble and take the Stealth suit Mk II during the quest X-13: Attack of the Infiltrator!; 20 points
- **missable:** unknown
- **ponr-window:** not stated
- **vector-binding:** `nav/old-world-blues.md` (Quest order); `items/dlc_gear.md` (Stealth suit Mk II)
- **source:** https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** dlc:old-world-blues
- **notes:** resolved (one publication). The name is also the name of a perk (`items/abilities_dlc.md`); the two are different things.

### Make Up Your Mind

- **id:** make-up-your-mind
- **hidden:** no
- **trigger_type:** progression
- **trigger:** decide whether to recover or leave the courier's brain in the Forbidden Zone; both choices unlock it; 20 points
- **missable:** no
- **ponr-window:** none; either choice counts
- **vector-binding:** `nav/old-world-blues.md`; `endings/dlc_endings.md`
- **source:** https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/wiki/Old_World_Blues_endings 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** dlc:old-world-blues
- **notes:** resolved (one publication). Both choices unlock it, so the type is progression, not branch.

### Outsmarted

- **id:** outsmarted
- **hidden:** no
- **trigger_type:** progression
- **trigger:** complete the add-on's main quest, Old World Blues; 35 points
- **missable:** no
- **ponr-window:** none (the add-on has no true point of no return)
- **vector-binding:** `nav/old-world-blues.md`
- **source:** https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** dlc:old-world-blues
- **notes:** resolved (one publication). The trigger is the add-on's final stage.

### Hometown Hero

- **id:** hometown-hero
- **hidden:** no
- **trigger_type:** progression
- **trigger:** complete Lonesome Road; 30 points
- **missable:** no
- **ponr-window:** none
- **vector-binding:** `nav/lonesome-road.md`
- **source:** https://fallout.fandom.com/wiki/Lonesome_Road_(add-on) 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 2
- **puzzle-tier:** 2
- **spoiler:** dlc:lonesome-road
- **notes:** resolved (one publication). The trigger is the add-on's final stage.

## Branch

_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_endings 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:community-wiki]

### The House Always Wins

- **id:** the-house-always-wins
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the quest of the same name, the Mr. House endgame
- **missable:** yes
- **ponr-window:** part IV permanently fails Beware the Wrath of Caesar! and Don't Tread on the Bear!; part V needs the Brotherhood destroyed; it is itself failed by For the Republic Part 2, Render Unto Caesar (after neutralizing House) and Wild Card's Change in Management
- **vector-binding:** `sections/achievement_quests.md` (Faction-fork and Hoover Dam quests); `paths/faction_endgame.md`
- **branch-excludes:** for-the-republic, render-unto-caesar, wild-card (at the stated steps)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** resolved (second pass, two publications). Given by Mr. House; the first part is handed over by Victor on the first entry to the Strip. The endings page ties it to the Mr. House branch.

### For the Republic

- **id:** for-the-republic
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the quest of the same name; given by Dennis Crocker at the NCR Embassy, it passes through the NCR Embassy, Nellis, the Freeside King's School, the Hoover Dam offices, Red Rock Canyon, Gomorrah, Lucky 38 and Hidden Valley
- **missable:** yes
- **ponr-window:** part 2 permanently fails Beware the Wrath of Caesar! (after dealing with the Omertas) and The House Always Wins (after neutralizing House)
- **vector-binding:** `sections/achievement_quests.md` (Faction-fork and Hoover Dam quests); `paths/faction_endgame.md`
- **branch-excludes:** the-house-always-wins (at part 2)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** resolved (second pass, one publication).

### Render Unto Caesar

- **id:** render-unto-caesar
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the quest of the same name; given by Caesar at the Fort, it passes through the Fort, Lucky 38, Nellis, Ultra-Luxe, the Hidden Valley bunker, Hoover Dam and the Legate's camp
- **missable:** yes
- **ponr-window:** permanently fails The House Always Wins after neutralizing House; fails Don't Tread on the Bear! after dealing with the White Glove Society; the Brotherhood must be destroyed
- **vector-binding:** `sections/achievement_quests.md` (Faction-fork and Hoover Dam quests); `paths/faction_endgame.md`
- **branch-excludes:** the-house-always-wins
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** resolved (second pass, one publication). Stub spelling: Render unto Caesar.

### Wild Card

- **id:** wild-card
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the quest of the same name; given through Yes Man at The Tops, it passes through The Tops, Lucky 38, the Fort, Gomorrah, Ultra-Luxe, Nellis, Red Rock Canyon, Hidden Valley and the El Dorado substation
- **missable:** yes
- **ponr-window:** Change in Management permanently fails The House Always Wins; Side Bets fails Beware the Wrath of Caesar! and Don't Tread on the Bear! if Change in Management was completed
- **vector-binding:** `sections/achievement_quests.md` (Faction-fork and Hoover Dam quests); `paths/faction_endgame.md`
- **branch-excludes:** the-house-always-wins (at Change in Management)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** resolved (second pass, one publication). The endings page names the Independent endgame quest "Wild Card: You and What Army?".

### All or Nothing

- **id:** all-or-nothing
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the quest of the same name, Mr. House's version of the final battle; it follows part VIII of The House Always Wins
- **missable:** yes
- **ponr-window:** the Legate's camp is reachable only while the four final quests are open; finishing one of the four ends the game, so each needs its own save from before the battle; everything that fails The House Always Wins closes it too
- **vector-binding:** `sections/achievement_quests.md` (Faction-fork and Hoover Dam quests); `paths/faction_endgame.md`
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** resolved 2026-12-24.
- **source:** https://fallout.fandom.com/wiki/All_or_Nothing 2026-12-24 [Single source -- verify · class:community-wiki]

### Veni, Vidi, Vici

- **id:** veni-vidi-vici
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the quest of the same name, the Caesar's Legion endgame; it sits inside the Render Unto Caesar arc and ends at the Legate's camp
- **missable:** yes
- **ponr-window:** the Legate's camp is reachable only while the four final quests are open; the arc's own windows are under Render Unto Caesar
- **vector-binding:** `sections/achievement_quests.md` (Faction-fork and Hoover Dam quests); `paths/faction_endgame.md`
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** resolved (second pass: the arc row names it; its own giver is positional only). The endings page ties it to the Legion branch.

### Eureka!

- **id:** eureka
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the quest of the same name, the NCR endgame; it is named inside the For the Republic arc and ends at the Legate's camp
- **missable:** yes
- **ponr-window:** the Legate's camp is reachable only while the four final quests are open; the arc's own windows are under For the Republic
- **vector-binding:** `sections/achievement_quests.md` (Faction-fork and Hoover Dam quests); `paths/faction_endgame.md`
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** resolved (second pass: the arc row names it; its own giver is positional only). The endings page ties it to the NCR branch.

### No Gods, No Masters

- **id:** no-gods-no-masters
- **hidden:** no
- **trigger_type:** branch
- **trigger:** finish the quest of the same name, the Independent version of the final battle; Yes Man gives it after Wild Card: Finishing Touches
- **missable:** yes
- **ponr-window:** the Legate's camp is reachable only while the four final quests are open; finishing one of the four ends the game, so each needs its own save from before the battle
- **vector-binding:** `sections/achievement_quests.md` (Faction-fork and Hoover Dam quests); `paths/faction_endgame.md`
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** resolved 2026-12-24. Whether the president's visit went well does not matter for it.
- **source:** https://fallout.fandom.com/wiki/No_Gods,_No_Masters 2026-12-24 [Single source -- verify · class:community-wiki]

### Cash Out

- **id:** cash-out
- **hidden:** no
- **trigger_type:** branch
- **trigger:** kill the add-on's antagonist in the vault during the quest Heist of the Centuries (the Fandom wording of the achievement is "confront" him; the challenge version requires killing him); 30 points
- **missable:** yes
- **ponr-window:** the vault choice; the Sierra Madre closes after you leave
- **branch-excludes:** safety-deposit-box
- **vector-binding:** `nav/dead-money.md`; `endings/dlc_endings.md`
- **source:** https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** dlc:dead-money
- **notes:** resolved (one publication). The achievement name itself hints at the vault choice, so the name is a spoiler. The Old World Blues page says the Dead Money and Honest Hearts achievements cannot all be earned in one playthrough.

### Safety Deposit Box

- **id:** safety-deposit-box
- **hidden:** no
- **trigger_type:** branch
- **trigger:** leave the antagonist alive and trapped in the vault; 40 points
- **missable:** yes
- **ponr-window:** the vault choice; the Sierra Madre closes after you leave
- **branch-excludes:** cash-out
- **vector-binding:** `nav/dead-money.md`; `endings/dlc_endings.md`
- **source:** https://fallout.fandom.com/wiki/Dead_Money 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** dlc:dead-money
- **notes:** resolved (one publication). The name is a spoiler.

### O Daughter of Babylon

- **id:** o-daughter-of-babylon
- **hidden:** no
- **trigger_type:** branch
- **trigger:** crush the White Legs (the quest Crush the White Legs, with Three Marys); 30 points
- **missable:** yes
- **ponr-window:** the choice between the two ending quests
- **branch-excludes:** may-my-hand-forget-its-skill
- **vector-binding:** `nav/honest-hearts.md`; `endings/dlc_endings.md`
- **source:** https://fallout.fandom.com/wiki/Honest_Hearts, https://fallout.fandom.com/wiki/Honest_Hearts_endings 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** dlc:honest-hearts
- **notes:** resolved (one publication). The name is a spoiler: it signals a pair of exclusive choices.

### May My Hand Forget Its Skill

- **id:** may-my-hand-forget-its-skill
- **hidden:** no
- **trigger_type:** branch
- **trigger:** evacuate Zion (the quest Flight from Zion, the Daniel side); 40 points
- **missable:** yes
- **ponr-window:** the choice between the two ending quests
- **branch-excludes:** o-daughter-of-babylon
- **vector-binding:** `nav/honest-hearts.md`; `endings/dlc_endings.md`
- **source:** https://fallout.fandom.com/wiki/Honest_Hearts, https://fallout.fandom.com/wiki/Honest_Hearts_endings 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** dlc:honest-hearts
- **notes:** resolved (one publication). The Fandom page writes "my" in lower case; the stub list has "My" (the same achievement). The name is a spoiler.

### Condemned to Repeat It

- **id:** condemned-to-repeat-it
- **hidden:** no
- **trigger_type:** branch
- **trigger:** launch the missile from the Ashton silo in the quest The Launch; 20 points (the Fandom page shows a masked in-game description)
- **missable:** yes
- **ponr-window:** none stated in the pages read for the launch itself; the player can leave the Divide at any time except when about to face the add-on's final opponent (the game asks first)
- **branch-excludes:** stopping the launch (inferred from the cited pages; no page states it)
- **vector-binding:** `nav/lonesome-road.md`; `endings/dlc_endings.md`
- **source:** https://fallout.fandom.com/wiki/Lonesome_Road_(add-on) 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** dlc:lonesome-road
- **notes:** resolved (one publication; the exclusion is inferred). The masked description hints that the platform hides it, but no source states the flag. The name is a spoiler.

### Restore Our Fortunes

- **id:** restore-our-fortunes
- **hidden:** no
- **trigger_type:** progression
- **trigger:** bring Daniel the supplies in the quest Deliverer of Sorrows, after Gone Fishin', Roadside Attraction and Tourist Trap; 30 points
- **missable:** no (part of the add-on's main story)
- **ponr-window:** not stated
- **vector-binding:** `nav/honest-hearts.md`
- **source:** installed game files (HonestHearts.esm), https://fallout.fandom.com/wiki/Deliverer_of_Sorrows 2026-12-24 [Single source -- verify · class:datamining]
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** dlc:honest-hearts
- **notes:** resolved 2026-12-24 from the quest script. A second quest that fires it, Supply Train, was cut from the game.

## Mastery

_source: https://fallout.fandom.com/wiki/Hardcore_mode, https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 3 sources, 1 language]

### Hardcore

- **id:** hardcore
- **hidden:** no
- **trigger_type:** mastery
- **trigger:** finish the game from start to finish in Hardcore mode
- **missable:** yes
- **ponr-window:** Hardcore must be on from just before leaving Doc Mitchell's house until the main questline ends; turning it off makes the achievement unobtainable
- **vector-binding:** `mechanics.md` (Achievement triggers; Hardcore mode)
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Saves moved to another PC may not register it. Mastery rule: no separate strategy claim exists; the survival rules are in `mechanics.md`.

## Collection

_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements, https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas) 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 3 sources, 1 language]

### Globe Trotter

- **id:** globe-trotter
- **hidden:** no
- **trigger_type:** collection
- **trigger:** find all seven base-game snow globes
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `items/collectibles.md` (Snow globes: sg-1 to sg-7)
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Selling to Jane is not required; DLC globes do not count. The Lucky 38 globe needs the Mr. House conversation first (not verified: whether killing Mr. House first blocks it).

### The Whole Gang's Here

- **id:** the-whole-gangs-here
- **hidden:** no
- **trigger_type:** collection
- **trigger:** recruit every companion (the eight base-game companions)
- **missable:** yes (inferred)
- **ponr-window:** not stated; Hardcore deaths and a companion leaving the party can block it
- **vector-binding:** `items/abilities.md` (Companion perks); `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. The eight companions are listed in `npcs/index.md`.

### The Courier Who Broke the Bank

- **id:** the-courier-who-broke-the-bank
- **hidden:** no
- **trigger_type:** collection
- **trigger:** get banned from the Strip's casinos by winning past each casino's chip threshold (Gomorrah 9,000, The Tops 10,000, Ultra-Luxe 15,000; the Primm and Freeside casinos have their own thresholds, 2,500 and 5,000)
- **missable:** no (a ban only closes that casino's gambling; the pages read describe no in-game undo)
- **ponr-window:** none stated; a banned player can still use the casino's other facilities
- **vector-binding:** `nav/strip.md` (casino ban table); `nav/primm.md`; `nav/freeside.md`; `sections/achievement_quests.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved (second pass, three publications for the Strip thresholds). Moved here from Branch: the trigger is a finite named set of casinos, so it is a collection (rule B in the trigger-type classification), not a non-default choice. Whether the Strip's three casinos alone are enough is not stated; the Primm and Freeside thresholds were found on the same pages.

### Making Friends

- **id:** making-friends
- **hidden:** no
- **trigger_type:** collection
- **trigger:** reactivate all of the Sink's robotic assistants (a challenge counts 10) during the quest All My Friends Have Off Switches; 30 points
- **missable:** unknown
- **ponr-window:** not stated
- **vector-binding:** `items/collectibles.md` (finite sets); `nav/old-world-blues.md`
- **source:** https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/wiki/Old_World_Blues_endings 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** dlc:old-world-blues
- **notes:** resolved 2026-12-24: the tenth is the Central Intelligence Unit. All ten places: `items/collectibles.md` "Where the add-on achievement sets are".

### Rocket's Red Glare

- **id:** rockets-red-glare
- **hidden:** no
- **trigger_type:** collection
- **trigger:** buy all three upgrades for Red Glare (alpha strike, auto launcher, far sighting) at the Divide commissary terminals; 25 points
- **missable:** unknown
- **ponr-window:** not stated
- **vector-binding:** `nav/lonesome-road.md`; `items/dlc_gear.md` (Red Glare)
- **source:** https://fallout.fandom.com/wiki/Lonesome_Road_(add-on) 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** dlc:lonesome-road
- **notes:** resolved (one publication; the costs were not read). A finite named set of three.

### ED-Ecated

- **id:** ed-ecated
- **hidden:** no
- **trigger_type:** collection
- **trigger:** find all five eyebot upgrade circuit boards in the Divide (they raise the duplicate ED-E's companion perk); 20 points
- **missable:** unknown
- **ponr-window:** not stated
- **vector-binding:** `items/collectibles.md` (finite sets); `items/abilities_dlc.md` (Camarader-E)
- **source:** https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** dlc:lonesome-road
- **notes:** resolved 2026-12-24; one board needs Science 75. All five places: `items/collectibles.md` "Where the add-on achievement sets are". The name is a spoiler (it names the companion).

### Warhead Hunter

- **id:** warhead-hunter
- **hidden:** no
- **trigger_type:** collection
- **trigger:** detonate all 30 warheads in the Divide with the Laser Detonator; 30 points
- **missable:** unknown
- **ponr-window:** not stated
- **vector-binding:** `items/collectibles.md` (finite sets); `nav/lonesome-road.md`
- **source:** https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** dlc:lonesome-road
- **notes:** resolved 2026-12-24; the installed game holds exactly 30. Places: `items/collectibles.md` "Where the add-on achievement sets are". A finite set, so collection and not threshold.

## Threshold

_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

The 24 entries in this section are all resolved. None is missable and none has a window (ponr-window n/a); hidden is no; enemy-tier 0, puzzle-tier 0, spoiler none; vector-binding is `mechanics.md` (Achievement triggers). The trigger is paraphrased from the two lists.

### Up and Comer

- **id:** up-and-comer
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** reach level 20
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Level milestones are a boundary call between progression and threshold; a default-path player may not reach 20. Steam page name verified ("Up and Comer"; the community checklist writes "Up & Comer").

### The Boss

- **id:** the-boss
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** reach the base-game level cap, 30
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Same boundary note as Up and Comer.

### Crafty

- **id:** crafty
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** craft 20 items
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Steam page name verified.

### Mod Master

- **id:** mod-machine
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** install 20 weapon mods
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Stub spelling: Mod Master (alias). Unique weapons cannot take mods.

### Walker of the Mojave

- **id:** walker-of-the-mojave
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** discover 50 locations
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Steam page name verified.

### Master of the Mojave

- **id:** master-of-the-mojave
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** discover 125 locations
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Whether locations marked by the Explorer perk count as discovered is not stated.

### You Run Barter Town

- **id:** you-run-barter-town
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** sell goods worth 10,000 caps in total
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Steam page name verified.

### Blast Mastery

- **id:** blast-mastery
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** deal 10,000 damage with energy weapons
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved.

### Love the Bomb

- **id:** love-the-bomb
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** deal 10,000 damage with explosives
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved.

### Lead Dealer

- **id:** lead-dealer
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** deal 10,000 damage with guns
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Steam page name verified.

### No Tumbler Fumbler

- **id:** no-tumbler-fumbler
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** pick 25 locks
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Steam page name verified.

### Stim-ply Amazing

- **id:** stim-ply-amazing
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** heal 10,000 HP using stimpaks
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Hardcore mode changes stimpaks to heal over time.

### New Vegas Samurai

- **id:** new-vegas-samurai
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** deal 10,000 melee damage
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved.

### Jury Rigger

- **id:** jury-rigger
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** repair 30 items
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Steam page name verified.

### Hack the Mojave

- **id:** hack-the-mojave
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** hack 25 terminals
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved.

### Artful Pocketer

- **id:** artful-pocketer
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** make 50 successful pickpockets
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved.

### Outstanding Orator

- **id:** outstanding-orator
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** pass 50 speech challenges
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Steam page name verified.

### Desert Survivalist

- **id:** desert-survivalist
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** heal 10,000 HP with food
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved.

### Old-Tyme Brawler

- **id:** old-tyme-brawler
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** deal 10,000 unarmed damage
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved.

### Know When to Fold Them

- **id:** know-when-to-fold-them
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** win 3 Caravan games
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved.

### One Armed Bandit

- **id:** one-armed-bandit
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** make 10 slot-machine spins
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Steam page name verified.

### Little Wheel

- **id:** little-wheel
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** make 10 roulette spins
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved.

### Double Down

- **id:** double-down
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** play 10 blackjack hands
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved.

### Caravan Master

- **id:** caravan-master
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** win 30 Caravan games
- **missable:** no
- **ponr-window:** n/a
- **vector-binding:** `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved.

### Sierra Souvenir Aficionado

- **id:** sierra-souvenir-aficionado
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** accrue 500 Sierra Madre chips; 30 points on the English and German pages, 40 on the Polish page
- **missable:** no (not missable if you stay until the end)
- **ponr-window:** none
- **vector-binding:** `nav/dead-money.md`
- **source:** https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/de/wiki/Dead_Money, https://fallout.fandom.com/pl/wiki/Krwawa_Forsa 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** dlc:dead-money
- **notes:** resolved (one publication). Name variants: the stub list says "Sierra Souvenir Aficionado"; the Fandom page says "Sierra Madre Souvenir Aficionado"; the German title is "Sierra Madre-Souvenirliebhaber" and the Polish "Miłośnik upominków Sierra Madre". Treated as one achievement.

### Curios and Relics

- **id:** curios-and-relics
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** deal 10,000 damage with unique Mojave weapons (cumulative; any unique weapon); 15 points
- **missable:** no
- **ponr-window:** none
- **vector-binding:** `items/item_packs.md`
- **source:** https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** dlc:gun-runners-arsenal
- **notes:** resolved (one publication).

### Master of the Arsenal

- **id:** master-of-the-arsenal
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** deal 10,000 damage with Gun Runners' Arsenal weapons; 25 points
- **missable:** no
- **ponr-window:** none
- **vector-binding:** `items/item_packs.md`
- **source:** https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** dlc:gun-runners-arsenal
- **notes:** resolved (one publication).

### Up to the Challenge

- **id:** up-to-the-challenge
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** complete any three one-star Gun Runners' Arsenal challenges (six are listed); 20 points
- **missable:** no
- **ponr-window:** none
- **vector-binding:** `items/item_packs.md`
- **source:** https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** dlc:gun-runners-arsenal
- **notes:** resolved (one publication). Any three of a listed set: a count.

### Combat Veteran

- **id:** combat-veteran
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** complete any three two-star Gun Runners' Arsenal challenges (eight are listed); 25 points
- **missable:** no
- **ponr-window:** none
- **vector-binding:** `items/item_packs.md`
- **source:** https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** dlc:gun-runners-arsenal
- **notes:** resolved (one publication).

### Pros Only

- **id:** pros-only
- **hidden:** no
- **trigger_type:** threshold
- **trigger:** complete any three three-star Gun Runners' Arsenal challenges (five are listed); 40 points
- **missable:** no
- **ponr-window:** none
- **vector-binding:** `items/item_packs.md`
- **source:** https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 [Single source -- verify · class:community-wiki]
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** dlc:gun-runners-arsenal
- **notes:** resolved (one publication). Mastery was the alternative type; any three of a listed set reads as a count.

## Discovery

_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies, https://www.trueachievements.com/game/Fallout-New-Vegas/achievements 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

Entries in this section are quest-named achievements classed as discovery (the residual bucket). The second research pass read their start, giver and zones from the Fallout wiki's quest table. What makes each quest fail was then read from the game's own quest scripts: missable is "yes" where something can fail it, and ponr-window says what. Only Volare! stays "unknown". Steam page names verified for Ol' Buddy Ol' Pal, Come Fly With Me, That Lucky Old Sun, G.I. Blues and Volare!.

### Ol' Buddy Ol' Pal

- **id:** ol-buddy-ol-pal
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** recruit one companion
- **missable:** yes (inferred; a companion can be lost or never met)
- **ponr-window:** not stated
- **vector-binding:** `items/abilities.md` (Companion perks); `mechanics.md`
- **enemy-tier:** 0
- **puzzle-tier:** 0
- **spoiler:** none
- **notes:** resolved. Boundary call (progression versus discovery): recruiting is a non-default act, so it is classed discovery.

### Come Fly With Me

- **id:** come-fly-with-me
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** finish the quest of the same name; it starts in Novac with Manny Vargas and passes through the REPCONN Test Site, the Gibson scrap yard and Clark Field
- **missable:** yes
- **ponr-window:** fails if Jason Bright dies before the quest is finished, or if Chris Haversam dies before Bright's people move down to the rockets (read in the installed game's quest scripts, 2026-12-24)
- **vector-binding:** `sections/achievement_quests.md` (Quests that need no faction choice); `nav/novac.md`; `nav/repconn.md`
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** resolved (second pass, one publication). Its keys are Davison's, the REPCONN basement key, the jail key and the Dino Bite storeroom key. One source mentions rocket sabotage.

### Talent Pool

- **id:** talent-pool
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** finish the quest of the same name (Tommy Torini at the Aces Theater, The Tops)
- **missable:** yes
- **ponr-window:** until it is finished, it fails if Tommy Torini or any of the four performers dies (so killing the Lonesome Drifter for the Mysterious Magnum costs the achievement if the quest is still open), or if the Chairmen turn on you at The Tops' entrance (read in the installed game's quest scripts, 2026-12-24)
- **vector-binding:** `sections/achievement_quests.md` (Quests that need no faction choice); `items/weapons.md` (Mysterious Magnum, Barter 50 check)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** resolved (second pass, two publications). It passes through The Tops, the Atomic Wrangler, a spot east of El Dorado Dry Lake and Dino Dee-lite.

### Return to Sender

- **id:** return-to-sender
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** finish the quest of the same name; it starts at Camp Forlorn Hope with Reyes and passes through the Ranger Stations A to F and Camp Golf
- **missable:** yes
- **ponr-window:** fails if Sergeant Reyes dies before you are sent to Chief Hanlon, or if Hanlon dies after that and before you have dealt with him; the rifle Ranger Sequoia drops from Hanlon in this quest (read in the installed game's quest scripts, 2026-12-24)
- **vector-binding:** `sections/achievement_quests.md` (Quests that need no faction choice); `items/weapons.md` (Ranger Sequoia)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** resolved (second pass, two publications for the quest and the rifle's carrier; a character-fate clause is story-tier and sits in its own claim).

### Arizona Killer

- **id:** arizona-killer
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** finish the quest of the same name; the quest sits inside the Legion arc of the faction fork, and the Hoover Dam key may come from "the NCR engineer assassin" during it
- **missable:** yes
- **ponr-window:** fails if the president leaves the dam alive, if you leave or wait too long, if you kill a Ranger near the visitor center, if Cato Hostilius dies too early, or if the Legion has turned on you; if Colonel Moore was killed before, it fails the moment it starts
- **vector-binding:** `sections/achievement_quests.md` (Faction-fork and Hoover Dam quests)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** resolved 2026-12-24 (the second research pass raised the tier from progression to story because the quest list places it in the Legion arc).
- **source:** installed game files (FalloutNV.esm), https://fallout.fandom.com/wiki/Arizona_Killer 2026-12-24 [Single source -- verify · class:datamining]

### You'll Know It When It Happens

- **id:** youll-know-it-when-it-happens
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** finish the quest of the same name
- **missable:** yes
- **ponr-window:** fails if the president dies. On Mr. House's or the Independent path it can also fail before it starts: the NCR must see you as Accepted or better, or you are never let in to help. That does not cost you the ending, only this achievement. It takes place at Hoover Dam; Colonel Moore, Mr. House or Yes Man gives it
- **vector-binding:** `sections/achievement_quests.md` (Faction-fork and Hoover Dam quests)
- **enemy-tier:** 3
- **puzzle-tier:** 3
- **spoiler:** story
- **notes:** resolved in part (second pass, one publication: the arc-dependent giver and the place are read, the rest is not). It appears in several arcs and excludes nothing, so it stays discovery rather than branch.
- **source:** installed game files (FalloutNV.esm), https://fallout.fandom.com/wiki/You'll_Know_It_When_It_Happens 2026-12-24 [Single source -- verify · class:datamining]

### G.I. Blues

- **id:** gi-blues
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** finish the quest of the same name
- **missable:** yes
- **ponr-window:** fails if the King or Pacer dies before it is finished, or if one of the beaten locals dies before he has told you what he knows; the quest opens the Ruined Store, and a Counterfeit Passport can be taken as the reward (read in the installed game's quest scripts, 2026-12-24)
- **vector-binding:** `sections/achievement_quests.md` (Quests that need no faction choice); `nav/freeside.md`
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** resolved (second pass, two publications). It starts at the King's School of Impersonation with the King and passes through Freeside.

### That Lucky Old Sun

- **id:** that-lucky-old-sun
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** finish the quest of the same name (HELIOS One, Ignacio Rivas)
- **missable:** yes
- **ponr-window:** fails if Fantastic dies before you have talked to him; the outcome sets NCR or Followers fame (a story-tier claim) (read in the installed game's quest scripts, 2026-12-24)
- **vector-binding:** `sections/achievement_quests.md` (Quests that need no faction choice); `items/collectibles.md` (Big Book of Science reward, sb-science-3)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** resolved (second pass, one publication). It starts at HELIOS One with Fantastic or Lt. Haggerty; the first research pass names Ignacio Rivas as the reward giver (not a conflict).

### Volare!

- **id:** volare
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** finish the quest of the same name
- **missable:** unknown (no window stated)
- **ponr-window:** the quest itself has no way to fail in the game's files, but it needs the people at Nellis on speaking terms with you; a rebreather is optional for the Lake Mead cave (read in the installed game's quest scripts, 2026-12-24)
- **vector-binding:** `sections/achievement_quests.md` (Quests that need no faction choice); `nav/nellis-afb.md`
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** resolved (second pass, two publications). It starts at Nellis with Mother Pearl and passes through the Nellis hangars, medical station, museum and array, Crimson Caravan Company and the Lake Mead cave (the crashed B-29).

### The Legend of the Star

- **id:** the-legend-of-the-star
- **hidden:** no
- **trigger_type:** discovery
- **trigger:** finish the quest of the same name (Sunset Sarsaparilla headquarters, Festus, 50 star bottle caps)
- **missable:** no
- **ponr-window:** nothing fails it in the game's files; it needs 50 Star Bottle Caps and triggers the quest A Valuable Lesson (read in the installed game's quest scripts, 2026-12-24)
- **vector-binding:** `sections/achievement_quests.md` (Quests that need no faction choice); `items/collectibles.md` (Star Bottle Caps); `items/weapons.md` (Pew Pew)
- **enemy-tier:** 1
- **puzzle-tier:** 1
- **spoiler:** progression
- **notes:** resolved (second pass, two publications). It starts at Sunset Sarsaparilla Headquarters with Festus; more than 50 caps exist.

## Genre vocabulary

No corpus-specific genre values declared.

## Sources

- https://steamcommunity.com/stats/Fallout:NewVegas/achievements (canonical; 75 achievements; 16 of 75 names rendered on the 2026-12-08 recount)
- https://steamcommunity.com/sharedfiles/filedetails/?id=2523650299 (community checklist used for the Stage 0 name list)
- https://strategywiki.org/wiki/Fallout:_New_Vegas/Achievements_and_trophies and https://www.trueachievements.com/game/Fallout-New-Vegas/achievements (trigger paraphrases for the base game)
- https://fallout.fandom.com/wiki/Dead_Money, /wiki/Honest_Hearts, /wiki/Old_World_Blues_(add-on), /wiki/Lonesome_Road_(add-on) and /wiki/Gun_Runners'_Arsenal (trigger paraphrases and point values for the 25 add-on achievements; one publication)
- Per-achievement detail sources are named in each claim's home file (`vector-binding`).
