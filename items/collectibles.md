# Fallout: New Vegas -- Collectibles

**status:** research-integrated
**last_reconciled:** 2026-12-09
**research_run:** first pass 2026-12-08, second pass 2026-12-08, add-on pass 2026-12-09 (one researcher each)

Skill books, skill magazines, snow globes and other found items, each with an expected total, a container-level location and its access conditions. A later interactive-map tool will read these rows: every book and globe has a stable id, a named in-game location and map coordinates where a source gave them. Add-on collectibles are in the sections "Add-on snow globes", "Skill books and magazines placed by the add-ons" and "Other finite sets the add-ons track". Unique weapons are in `items/weapons.md`.

**Coverage at the end of the second research pass:** skill books 53 rows (52 plus one disputed copy) located; snow globes 7 of 7 located; skill magazines: all 14 titles read (about 260 rows against 236 permanent placements, not reconciled; the row-level data for eight titles is below, for the other six in the raw capture); unique armor and power armor are in `items/armor.md`; star bottle caps partly located (counts below), hollowed-out rocks 41 listed with 14 named, caps stashes not located. Expected totals and counts are in the claims below. Map positions exist only for skill books and snow globes (frame in `nav/world_map.md`).

## Skill books

Each skill has one book title (names in `items/abilities.md`). Reading a book permanently raises that skill by 3 (4 with the Comprehension perk; sources disagree on Comprehension, see `items/abilities.md`).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_books, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skills 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

**Expected total (sources disagree):** the Fallout wiki says 52 books in the base game, two maps (srt4rulez and Gamestegy) count 53, and Game8's map counter shows 51. The 52-versus-53 gap is one Dean's Electronics copy at the Abandoned Brotherhood of Steel bunker, which the Fallout wiki counts as locked behind Dead Money (sealed by a keyless lock, but open on an unpatched game); Game8's 51 is partly explained by the second research pass (next claim). This file lists 52 undisputed rows plus that one disputed copy.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_books, https://github.com/srt4rulez/fallout-new-vegas-interactive-map, https://gamestegy.com/fallout-new-vegas/maps/mojave-wasteland, https://game8.co/games/Fallout-New-Vegas/archives/454153 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Contradicted across sources -- see notes]

Second-pass count notes. Duck and Cover! has four copies in the srt4rulez marker file and the Fallout wiki list (the fourth at Ranger Station Foxtrot), while a 2010 Russian list (Shazoo) shows only three (Mojave Outpost, Nellis, Sloan); that explains 51 versus 52. The 53 in Gamestegy's legend and the srt4rulez file needs a fifth Big Book of Science that no page read identifies (the srt4rulez file holds only four such marker names, while this file's first-pass table lists five Big Book of Science rows), so the 53 is not explained. The quote that a Foxtrot copy is "only obtainable by disabling the table" belongs to the Lad's Life magazine copy there (below), not to the book.
_source: https://github.com/srt4rulez/fallout-new-vegas-interactive-map, https://shazoo.ru/2010/10/24/2790/fallout-new-vegas-skill-books-knigi-umenij, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_books 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Contradicted across sources -- see notes]

The map columns (lat, lng) are pixel positions on the image used by the srt4rulez map; the second research pass recorded that image's frame (Leaflet bounds 0 to 1024 in both axes, lat measured up from the bottom edge; conversion in `nav/world_map.md`). The srt4rulez repository copies the Fallout wiki's container text, so the two do not count as independent sources.

### Rows with no quest, character, faction or foe named

| id | Book (skill) | Location: container and access | lat | lng |
|---|---|---|---|---|
| sb-barter-1 | Tales of a Junktown Jerky Vendor (Barter) | Allied Technologies offices: floor of the largest west room, in front of the Nuka-Cola machine | 612.5 | 533 |
| sb-barter-2 | Tales of a Junktown Jerky Vendor (Barter) | Cap counterfeiting shack: suitcase by the bed, small back cellar | 686.25 | 748.5 |
| sb-barter-3 | Tales of a Junktown Jerky Vendor (Barter) | Primm: Bison Steve Hotel gift shop, floor behind the counter | 264 | 386.25 |
| sb-barter-4 | Tales of a Junktown Jerky Vendor (Barter) | Vault 22: lab room up the stairs from the pest-control elevator, table with bubbling vials | 789 | 371.25 |
| sb-energy-2 | Nikola Tesla and You (Energy Weapons) | Old nuclear test site: test shack, small table opposite the exit | 52.25 | 547.75 |
| sb-energy-3 | Nikola Tesla and You (Energy Weapons) | REPCONN HQ 1st floor: on top of the safe behind the Very Hard door (key in the 3rd-floor suitcase by a skeleton; or through the hole in a west 2nd-floor room past a Hard lock) | 571 | 575.75 |
| sb-energy-4 | Nikola Tesla and You (Energy Weapons) | REPCONN HQ 2nd floor: first left door, desk with a very easy locked terminal | 575.06 | 579.5 |
| sb-explosives-4 | Duck and Cover! (Explosives) | Sloan: worker barracks, back left shelf under a first aid box | 467.5 | 478 |
| sb-guns-2 | Guns and Bullets (Guns) | Nevada Highway Patrol station: desk without the computer, by the cells door | 197.75 | 361.5 |
| sb-lockpick-1 | Tumblers Today (Lockpick) | Bitter Springs recreation area: west office shack, desk in the smaller room | 683.75 | 800 |
| sb-lockpick-2 | Tumblers Today (Lockpick) | The Prospector's Den: caves, large barracks room, floor in the far right corner | 233 | 447.5 |
| sb-lockpick-3 | Tumblers Today (Lockpick) | Silver Peak mine: shack, open locker right of the entrance | 794.5 | 296.75 |
| sb-lockpick-4 | Tumblers Today (Lockpick) | Wolfhorn Ranch farmhouse: partly under the doorless fridge | 155.75 | 553.5 |
| sb-medicine-3 | D.C. Journal of Internal Medicine (Medicine) | Hell's Motel (Mesquite Mountains crater shack): table with radio and repair kit | 232.25 | 283.75 |
| sb-melee-3 | Grognak the Barbarian (Melee Weapons) | Hidden supply cave: on a metal crate (cave behind an Average lock) | 183.25 | 499.5 |
| sb-repair-2 | Dean's Electronics (Repair) | Sloan: worker barracks, top shelf left of the entrance | 459 | 471 |
| sb-repair-3 | Dean's Electronics (Repair) | Southern Nevada wind farm: shack table with a clipboard and scrap metal | 375.25 | 710.75 |
| sb-science-1 | Big Book of Science (Science) | Brewer's beer bootlegging: cellar back room, table left of the chemistry set | 731.5 | 403.5 |
| sb-science-5 | Big Book of Science (Science) | REPCONN HQ: first floor shelf past the Hard locked door, next to the radioactive barrel display | 576.63 | 572.06 |
| sb-sneak-1 | Chinese Army: Special Ops Training Manual (Sneak) | Camp Searchlight: east church basement, floor by the east wall at the foot of the metal shelves | 124.38 | 658.88 |
| sb-sneak-2 | Chinese Army: Special Ops Training Manual (Sneak) | Goodsprings: house of Trudy and Sunny Smiles, bookshelf | 428.25 | 344.75 |
| sb-speech-1 | Lying, Congressional Style (Speech) | Brooks tumbleweed ranch: open locker, upstairs chessboard room | 897.75 | 375 |
| sb-speech-2 | Lying, Congressional Style (Speech) | Cerulean Robotics: floor among the office desks | 802.13 | 540.38 |
| sb-speech-3 | Lying, Congressional Style (Speech) | Lucky Jim Mine: house, bottom shelf below a varmint rifle | 242 | 749 |
| sb-survival-1 | The Wasteland Survival Guide (Survival) | Lone Wolf Radio trailer, near the mattress | 338 | 339.5 |
| sb-survival-2 | The Wasteland Survival Guide (Survival) | Matthews Animal Husbandry Farm: top balcony of the north barn, near a barrel crate | 94.25 | 596.5 |
| sb-survival-3 | The Wasteland Survival Guide (Survival) | Mesquite Mountains camp site: west tent behind bedding and a toolbox (may glitch into the ground) | 165.13 | 305.13 |
| sb-survival-4 | The Wasteland Survival Guide (Survival) | Scavenger platform: books under a fallen bookshelf, north platform | 617.75 | 763.5 |
| sb-unarmed-1 | Pugilism Illustrated (Unarmed) | Fisherman's Pride shack: bedside table | 648.25 | 740.75 |
| sb-unarmed-2 | Pugilism Illustrated (Unarmed) | Nipton Road reststop: store, wooden shelf left of the entrance | 155.75 | 342.25 |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_books, https://github.com/srt4rulez/fallout-new-vegas-interactive-map 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

The Hell's Motel, Mesquite Mountains and Jacobstown rows have wording differences between the wiki page and the map data, so their container detail is lower confidence.

### Rows in a faction base, a named character's home or a quest-linked place

| id | Book (skill) | Location: container and access | lat | lng |
|---|---|---|---|---|
| sb-energy-1 | Nikola Tesla and You (Energy Weapons) | Hidden Valley: first floor of the bunker building, white bin by the desk in Schuler's office | 425 | 517.5 |
| sb-explosives-1 | Duck and Cover! (Explosives) | Mojave Outpost barracks: bottom shelf below the bar counter | 105.5 | 302 |
| sb-explosives-2 | Duck and Cover! (Explosives) | Nellis AFB, Pearl's barracks: shelf above the grenade rifle | 896.81 | 668.94 |
| sb-explosives-3 | Duck and Cover! (Explosives) | Ranger Station Foxtrot: table next to Comm Officer Lenk | 732.5 | 346.25 |
| sb-guns-1 | Guns and Bullets (Guns) | Gomorrah: Big Sal's office past a Hard lock, upstairs from Brimstone, first low left bookshelf | 754 | 498 |
| sb-guns-3 | Guns and Bullets (Guns) | Raul's shack: wooden crate by the door | 772 | 663.25 |
| sb-guns-4 | Guns and Bullets (Guns) | Vault 34: armory common room, small table between the sofas by the pool table | 703.75 | 637.25 |
| sb-medicine-1 | D.C. Journal of Internal Medicine (Medicine) | Followers safehouse: bedside shelf in the second room (needs a key) | 827 | 339 |
| sb-medicine-2 | D.C. Journal of Internal Medicine (Medicine) | HELIOS One: upstairs of the main building, bed in the room with the east terminal password | 415.75 | 646.75 |
| sb-medicine-4 | D.C. Journal of Internal Medicine (Medicine) | Novac: Ranger Andy's bungalow, middle of the queen bed | 332.25 | 641.5 |
| sb-melee-1 | Grognak the Barbarian (Melee Weapons) | Cannibal Johnson's cave: mattress near the radio | 685.75 | 629 |
| sb-melee-2 | Grognak the Barbarian (Melee Weapons) | Cottonwood Cove: Aurelius of Phoenix's office, nightstand by the bed | 140 | 769.5 |
| sb-melee-4 | Grognak the Barbarian (Melee Weapons) | Jacobstown: in front of the oven in a bungalow (the wiki says the southernmost bungalow, the map data says the first to the north) | 750.5 | 219.25 |
| sb-repair-1 | Dean's Electronics (Repair) | Nellis AFB: Loyal's house, counter by the ruined terminal | 907 | 658.25 |
| sb-science-2 | Big Book of Science (Science) | Camp Forlorn Hope: command center, south-east corner desk | 403.25 | 766.25 |
| sb-science-3 | Big Book of Science (Science) | HELIOS One: reward from Ignacio Rivas for powering the whole grid in the quest That Lucky Old Sun | 410.5 | 638.5 |
| sb-science-4 | Big Book of Science (Science) | Nipton: Mayor Steyn's office desk, top floor of the Town Hall | 134.5 | 463.5 |
| sb-sneak-3 | Chinese Army: Special Ops Training Manual (Sneak) | NCR sharecropper farms: papers by the corner desk in the barracks near four water towers (north-east corner) | 714.5 | 538.25 |
| sb-sneak-4 | Chinese Army: Special Ops Training Manual (Sneak) | Vault 3: living quarters shelf, down the stairs from the recreation area behind an Average lock | 648.94 | 452.5 |
| sb-speech-4 | Lying, Congressional Style (Speech) | NCR Correctional Facility: administration, 2nd floor desk | 351 | 463 |
| sb-unarmed-3 | Pugilism Illustrated (Unarmed) | The Tops: presidential suite pool room, tiny corner table | 766 | 507.5 |
| sb-unarmed-4 | Pugilism Illustrated (Unarmed) | Vault 11: living quarters, first female dorm by a fallen dresser | 518.5 | 663.38 |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_books, https://github.com/srt4rulez/fallout-new-vegas-interactive-map 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]

### Disputed copy (touches Dead Money content)

| id | Book (skill) | Location: container and access | lat | lng |
|---|---|---|---|---|
| sb-repair-4 | Dean's Electronics (Repair) | Abandoned Brotherhood of Steel bunker: metal sill opposite the reloading bench; sealed by a keyless lock in the base game, open on an unpatched game | 365 | 794.25 |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_books, https://github.com/srt4rulez/fallout-new-vegas-interactive-map 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:community-wiki]

A workbench-crate rule that places random books in Honest Hearts is add-on content (the four crates are listed under "Skill books and magazines placed by the add-ons"). Whether this copy belongs to the base game or to Dead Money is still unsettled: no add-on page lists it.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_books 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:honest-hearts_ [Single source -- verify · class:community-wiki]

## Skill magazines

- Skill magazines give a temporary +10 to their skill (+20 with the Comprehension perk) for 1 minute (3 minutes with the Retention perk); they do not stack. True Police Stories gives +5% critical chance (+10% with Comprehension). They weigh 0 and are worth 20 caps. Combat magazines raise damage 5% (+10 for 10%) of base.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_magazines 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- 236 magazines are placed in permanent locations in the base game (63 more in the DLC); merchants also sell them, and the nine red magazine boxes on the Strip give random magazines. SegmentNext's headline says 213 instead, and its own numbered sections add to about 284 entries once add-on copies are counted; its per-type totals (Boxing Times 8, Fixin' Things 35, Future Weapons Today 13, Lad's Life 38, La Fantoma! 16, Locksmith's Reader 16, Meeting People 16, Milsurp Review 16, Patriot's Cookbook 19, Programmer's Digest 31, Salesman Weekly 20, Tales of Chivalrie 12, Today's Physician 28, True Police Stories 16, add-on copies included) also differ from the Fallout wiki's, and scope does not explain every difference. Both totals are kept.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_magazines, https://segmentnext.com/fallout-new-vegas/items/skill-magazines 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Contradicted across sources -- see notes]
- Random sources: three magazine vending machines on the Strip each give one random magazine the first time they are opened, nine red magazine boxes on the Strip and the mailboxes give random magazines, and merchants sell them. Magazines will not raise a skill past 100.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_magazines, https://www.gamebanshee.com/falloutnewvegas/locations/newvegasstrip.php 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- Located so far: all 14 titles were read in full. For six titles (Boxing Times 11 rows, Fixin' Things about 40, Future Weapons Today 14, Lad's Life about 45, La Fantoma! 16 base-area rows, Locksmith's Reader 12) the row-level locations stay on the Fallout wiki's skill-magazine page and are not copied here. The other eight titles are listed row by row below. The rows add to about 260 against the Fallout wiki's 236 permanent placements; the rows may include sold, quest-reward, vending and add-on copies, so the located total is unreconciled. [location inventory incomplete]
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_magazines 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Contradicted across sources -- see notes]

| Magazine | Location and container | tier |
|---|---|---|
| Salesman Weekly | aerotech.suite-300: reception desk, a planner | none |
| Salesman Weekly | bitter-springs: a mattress in the north-east shack; a table in a named man's tent | progression |
| Salesman Weekly | broc-flower-cave: floor at the entrance | none |
| Salesman Weekly | camp-mccarran: a small tent, table | progression |
| Salesman Weekly | casa-madrid: lobby table (under a Locksmith's Reader) | none |
| Salesman Weekly | gomorrah: the mezzanine bookcase in a casino manager's suite | progression |
| Salesman Weekly | goodsprings: general store shelf; schoolhouse back wall; Prospector Saloon office crate | none |
| Salesman Weekly | grub-n-gulp: picnic table | none |
| Salesman Weekly | nipton: general-store counter | none |
| Salesman Weekly | old-mormon-fort: sold by the Followers' lead doctor after the Friend of the Followers rank | progression |
| Salesman Weekly | primm: Vikki and Vance Casino, west room table | none |
| Salesman Weekly | the-tops: room 1301 dresser | progression |
| Salesman Weekly | the-tops: a bookcase in a suite named for the figure at the centre of the Strip's central quest | story |
| Salesman Weekly | westside-co-op: counter | none |
| Milsurp Review | camp-mccarran: a tent's shelves counter (steal); a tent, under a bunk; a bench in the concourse (the source names the bench by a side; no side-free anchor was given) | progression |
| Milsurp Review | gomorrah: a manager's nightstand | progression |
| Milsurp Review | nipton: general store second floor, a rug | none |
| Milsurp Review | primm: a ruined building, a bedframe (sometimes cannot be picked up) | none |
| Milsurp Review | ranger-station-delta: cellar generator | progression |
| Milsurp Review | red-rock-canyon: a tent in the north-west | progression |
| Milsurp Review | vault-3: a flooded bed | progression |
| Milsurp Review | vault-34: first floor table; a desk in the reactor level's security room | none |
| Patriot's Cookbook | camp-golf: the Misfits' tent | progression |
| Patriot's Cookbook | camp-mccarran: the MP trunk (reward for The White Wash) | progression |
| Patriot's Cookbook | gomorrah: a suite's table | progression |
| Patriot's Cookbook | gun-runners: south-west bathroom | none |
| Patriot's Cookbook | horowitz-farmstead: house bedroom | none |
| Patriot's Cookbook | mole-rat-ranch: a locked storage room | progression |
| Patriot's Cookbook | ncr-correctional-facility: cell block A, a closed cell door | progression |
| Patriot's Cookbook | nellis-afb: a museum shelf; a schoolhouse desk ("very easy" lock); shelves in the men's barracks | progression |
| Patriot's Cookbook | new-vegas-steel: first-room desk | none |
| Patriot's Cookbook | nipton: a safe in the bark-scorpion house | progression |
| Patriot's Cookbook | techatticup-mine: supply cage shelf | none |
| Patriot's Cookbook | nellis-afb.train-tunnel: a corpse | progression |
| Patriot's Cookbook | vault-34: a collapsed north-west room; the clinic school desk | none |
| Programmer's Digest | broc-flower-cave: two copies | none |
| Programmer's Digest | camp-golf: two copies (House Resort table; a desk in a sergeant's tent) | progression |
| Programmer's Digest | followers-safehouse: the middle bed | progression |
| Programmer's Digest | goodsprings: two copies at the schoolhouse | none |
| Programmer's Digest | hoover-dam.offices: a desk; the second copy is in a clipped ladies' room stall | late-game |
| Programmer's Digest | jacobstown: lodge | none |
| Programmer's Digest | mesquite-mountains: a lean-to | none |
| Programmer's Digest | freeside.mick-and-ralphs: second floor | none |
| Programmer's Digest | nellis-afb.schoolhouse | progression |
| Programmer's Digest | new-vegas-steel: a bin | none |
| Programmer's Digest | nipton.town-hall: two copies on the mayor's desk | none |
| Programmer's Digest | old-mormon-fort: sold | progression |
| Programmer's Digest | primm.nash-residence | none |
| Programmer's Digest | red-rock-canyon: a tent in the north-west | progression |
| Programmer's Digest | red-rock-drug-lab: a trailer bench | progression |
| Programmer's Digest | sunset-sarsaparilla-hq: a table | none |
| Programmer's Digest | the-tops: 13th floor, an "average"-locked room | progression |
| Programmer's Digest | vault-19: under the first-room desk (Blue Sector) | progression |
| Programmer's Digest | vault-22: a mattress | progression |
| Programmer's Digest | violet-and-violetta compound: a shelf | progression |
| Tales of Chivalrie | allied-technologies: a bookshelf | none |
| Tales of Chivalrie | basincreek-building: back room shelf, "easy" lock | none |
| Tales of Chivalrie | camp-golf: first bedroom off the north stairs | progression |
| Tales of Chivalrie | freeside.mick-and-ralphs: a table | none |
| Tales of Chivalrie | ncr-correctional-facility: visitors center shelf | progression |
| Tales of Chivalrie | nellis-afb: museum shelf | progression |
| Tales of Chivalrie | new-vegas-steel: a bin | none |
| Tales of Chivalrie | the-tops: a small table in the main casino (steal); the presidential suite kitchen counter | progression |
| Today's Physician | aerotech.suite-300 | none |
| Today's Physician | broc-flower-cave | none |
| Today's Physician | camp-mccarran: storage tent | progression |
| Today's Physician | charleston-cave | none |
| Today's Physician | followers-safehouse | progression |
| Today's Physician | goodsprings: the desk in front of the player's bed in Doc Mitchell's house | none |
| Today's Physician | gun-runners | none |
| Today's Physician | jean-sky-diving: camper | none |
| Today's Physician | strip.lucky-38: two copies in the suite | progression |
| Today's Physician | mountain-shadows-campground: picnic table | none |
| Today's Physician | nellis-afb: children's barracks table; schoolhouse desk ("very easy" lock) | progression |
| Today's Physician | new-vegas-medical-clinic: desk | none |
| Today's Physician | strip: a reward for the quest The Moon Comes Over the Tower (and a vending machine, per SegmentNext) | progression |
| Today's Physician | old-mormon-fort: tower room (sold) | progression |
| Today's Physician | red-rock-drug-lab | progression |
| Today's Physician | vault-3: two copies | progression |
| Today's Physician | vault-19: clinic desk | progression |
| True Police Stories | allied-technologies: foyer table | none |
| True Police Stories | basincreek-building: reception table | none |
| True Police Stories | boulder-city: ruins, upper bookcase | none |
| True Police Stories | california-sunset-drive-in: picnic table | none |
| True Police Stories | crimson-caravan-company: main office, a restroom stall | none |
| True Police Stories | followers-safehouse: a bed | progression |
| True Police Stories | gomorrah: a manager's suite table | progression |
| True Police Stories | strip.lucky-38: cocktail lounge table | progression |
| True Police Stories | mole-rat-ranch: locked storage | progression |
| True Police Stories | poseidon-gas-station: a patrol car (may fall through if not taken first) | none |
| True Police Stories | the-tops: presidential suite bedside table | progression |
| True Police Stories | vault-34: rubble in the reactor level's security room (a doctor's bag) | none |
| Meeting People | camp-golf: House Resort bathroom (steal) | progression |
| Meeting People | camp-searchlight: a private's dresser (steal) | progression |
| Meeting People | casa-madrid: a named woman's room, table | progression |
| Meeting People | gomorrah: a manager's suite kitchen | progression |
| Meeting People | goodsprings: saloon crate (steal); camper shelf; schoolhouse floor | none |
| Meeting People | new-vegas-medical-clinic (sold or steal) | none |
| Meeting People | old-mormon-fort: sold | progression |
| Meeting People | sunset-sarsaparilla-hq: a bench at the southern end | none |
| Meeting People | the-tops: presidential suite coffee table | progression |
| Meeting People | vault-3: nightstand in a locked room | progression |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_magazines 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:community-wiki]

- SegmentNext adds copies the Fallout wiki list lacks: Salesman Weekly in a sergeant's tent at Camp Golf (pickpocket), Patriot's Cookbook on the second floor of the NCR Correctional Facility's administration building, Tales of Chivalrie in a Goodsprings mailbox south of Doc's house, Fixin' Things at the California Sunset Drive-In and in a duffle bag in the Colorado River bed.
_source: https://segmentnext.com/fallout-new-vegas/items/skill-magazines 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]
- Access conditions already read: the Camp McCarran copies are in the MP trunk given by Carrie Boyd as the reward for the quest The White Wash; the Lucky 38's La Fantoma! is in a Hard-locked briefcase; Locksmith's Reader is given by Cassandra Moore at Hoover Dam when the player agrees to assassinate Papa Khan, and by Sunny Smiles at the Prospector Saloon; the Ranger Station Foxtrot Lad's Life copy is only obtainable by disabling the table; at Old Mormon Fort Julie Farkas sells Lad's Life once the player has given enough supplies (Friend of the Followers).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_magazines 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]

## Snow globes

> **Cross-system dependency** -- see `dependencies.md` DEP-002.

> **Cross-system dependency** -- see `dependencies.md` DEP-003.

> **Cross-system dependency** -- see `dependencies.md` DEP-009.

Seven snow globes are in the base game (five sources agree on the count; three agree on the locations). The four add-on globes (Sierra Madre, Zion, Big MT, Lonesome Road) are DLC and do not count for the Globe Trotter achievement.
_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas), https://www.gamesradar.com/fallout-new-vegas-snow-globe-guide/, https://github.com/srt4rulez/fallout-new-vegas-interactive-map, https://gamestegy.com/fallout-new-vegas/maps/mojave-wasteland, https://game8.co/games/Fallout-New-Vegas/archives/454153 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none · achievement: globe-trotter · achievement-hidden: unknown · trigger_type: collection_ [Confirmed: 5 sources, 1 language]

| id | Globe | Container and access | Nearest town or landmark | lat | lng |
|---|---|---|---|---|---|
| sg-1 | Goodsprings | cemetery on the northern edge near the water tower, in front of the grave marker (the only grave with rubble) | Goodsprings | 472 | 365.5 |

_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas), https://github.com/srt4rulez/fallout-new-vegas-interactive-map, https://www.gamesradar.com/fallout-new-vegas-snow-globe-guide/, https://www.gamebanshee.com/falloutnewvegas/locations/goodsprings.php 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 4 sources, 1 language]

The Goodsprings grave is the second grave west of the open grave seen at the start of the game.
_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas) 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: lore · spoiler: none_ [Single source -- verify · class:community-wiki]

| id | Globe | Container and access | Nearest town or landmark | lat | lng |
|---|---|---|---|---|---|
| sg-2 | Hoover Dam | visitor center welcome desk (one of two large curved desks) | Hoover Dam | 519 | 820 |
| sg-3 | Mormon Fort | upstairs in the western-corner tower, on a shelf (GamesRadar: on top of a bookcase in Julie Farkas' room) | Old Mormon Fort, Freeside | 804.75 | 540.25 |
| sg-4 | Mt. Charleston | Jacobstown lodge reception desk | Jacobstown | 749.69 | 223.13 |
| sg-5 | Nellis AFB | Boomer Museum, table to the right immediately inside (reach it by crossing artillery fire, then speak to Mother Pearl) | Nellis Air Force Base | 916.63 | 662.75 |
| sg-6 | Test Site (Lucky 38) | cocktail lounge, counter behind the middle cash register with the green lamp; needs the conversation with Mr. House first | Lucky 38, The Strip | 753.5 | 509.25 |
| sg-7 | The Strip (Vault 21) | Vault 21 Hotel, nightstand in Sarah's Average-locked north-east room beside the room for purchase; Sarah can be pickpocketed for the key | Vault 21, The Strip | 716.5 | 498.63 |

_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas), https://github.com/srt4rulez/fallout-new-vegas-interactive-map, https://www.gamesradar.com/fallout-new-vegas-snow-globe-guide/ 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 3 sources, 1 language]

The sources disagree on the Mormon Fort globe's exact container (tower shelf versus bookcase), so that detail is low confidence.
_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas), https://www.gamesradar.com/fallout-new-vegas-snow-globe-guide/ 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Contradicted across sources -- see notes]

- Jane (Mr. House's staff, in the Lucky 38 presidential suite) pays 2,000 caps for each globe; she buys only while Mr. House is alive.
_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas) 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · missable: yes_ [Single source -- verify · class:community-wiki]
- If Mr. House dies, Jane disappears and the globes cannot be removed from the inventory (a console workaround exists on PC).
_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas) 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · entity: mr-house · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see npcs/mr-house.md for full summary

### Add-on snow globes (4)

> **Cross-system dependency** -- see `dependencies.md` PON-016.

The four add-on globes (one in each story add-on) do not count for the Globe Trotter achievement. The Fallout wiki's snow-globe page gives text locations only; the srt4rulez map has no add-on markers, so no map coordinates are held for them. Reward and container text:

| id | Globe | Container and access | Parent zone | Reward | Form ID | Missable | tier |
|---|---|---|---|---|---|---|---|
| sg-dm | Sierra Madre | on the rooftop route above the street near Dean's Secret Stash: from the southernmost entrance to Salida del Sol South (inside a house in Salida del Sol North) go down the stairs, out to the street, turn 180 degrees to the entrance hole in the wall above; reached by the stairs south-east of the corner and the rooftops | dead-money.villa (Salida del Sol North, upper levels) | 2,000 Sierra Madre chips (about 20 stimpaks' worth, an inference from the cited pages), not caps | xx00FE80 | yes (the add-on closes after you leave) | dlc:dead-money |
| sg-hh | Zion National Park | the Zion General Store, north-west Zion: bottom shelf of a broken cabinet behind the counter | honest-hearts.zion-canyon | 2,000 caps | xx00EDF5 | no | dlc:honest-hearts |
| sg-owb | Big MT | the X-17 meteorological station: a room on the catwalk next to the model houses | old-world-blues.research-sites | 2,000 caps | xx00CDC6 | no | dlc:old-world-blues |
| sg-lr | Lonesome Road | the Junction 7 rest stop past the High Road: upstairs inside a fallen bookshelf (leaving the High Road take a right; the shop is at the bottom of the hill) | lonesome-road.divide-sites | 2,000 caps | xx004687 | no | dlc:lonesome-road |

_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:unspecified · missable: yes_ [Single source -- verify · class:community-wiki]

- The four add-on globes are the whole add-on set (the count rests on the Fandom page alone). Add-on globes sit on a shelf above the display in the Lucky 38 suite.
_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:community-wiki]
- Add-on globes can be placed there even without a living Mr. House.
_source: https://fallout.fandom.com/wiki/Snow_globe_(Fallout:_New_Vegas) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:unspecified · entity: mr-house · entity-status: unspecified_ [Single source -- verify · class:community-wiki]
> see npcs/mr-house.md for full summary

### Skill books and magazines placed by the add-ons (partial)

The Fandom skill-book and skill-magazine pages were not read for the add-ons, so per-add-on lists and totals are incomplete. [location inventory incomplete]

- Dead Money holds four titles in the casino, vault and executive suites (Tumblers Today, Nikola Tesla and You, Guns and Bullets, Big Book of Science), eight magazine titles there, and more in the clinic and police station. SegmentNext's sentence is garbled, so the split between books and magazines is uncertain.
_source: https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:editorial-en]
- Honest Hearts has books only as random container loot, from four workbench crates (Angel Cave, Cueva Guarache, Fallen Rock Cave, Stone Bones Cave).
_source: https://fallout.fandom.com/wiki/Honest_Hearts, https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:honest-hearts_ [Confirmed: 2 sources, 1 language]
- Old World Blues: the Chinese Army: Special Ops Training Manual (two copies, at the X-13 site), the magazine Meeting People (from Doctor 8) and 13 skill-book recipe items.
_source: https://segmentnext.com/fallout-new-vegas/dlc-guide, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues_ [Confirmed: 2 sources, 1 language]
- Lonesome Road: Guns and Bullets (Hopeville armory), Grognak the Barbarian (women's barracks), a Chinese Army manual behind the Sunstone Tower bookshelf (needs explosives), and magazines in the silo bunker and the base headquarters.
_source: https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:lonesome-road_ [Single source -- verify · class:editorial-en]
- Wand's checklist counts for the whole game (Skill Book 32, Skill Magazine 24, not full totals, no add-on split) disagree with the held totals above (51 to 53 books; 236 or 213 magazines); the 63 add-on magazines come from an earlier page.
_source: https://wand.com/maps/fallout-new-vegas-ultimate-edition/mojave-wasteland/checklist 2026-12-09 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Contradicted across sources -- see notes]

### Other finite sets the add-ons track (counts only; member lists not read)

> **Cross-system dependency** -- see `dependencies.md` SEQ-007.

| Add-on | Set and count | Notes | tier |
|---|---|---|---|
| Dead Money | 500 Sierra Madre chips; 8 pieces of Sierra Madre history; 5 future-event items; 5 Dead Man's Hand cards | the chips feed an achievement | dlc:dead-money |
| Dead Money | 15 Dean's Secret Stashes; Ghost Eater (10 each of three ghost-people types) | | dlc:dead-money |
| Dead Money | 4 histories (the antagonist and the companions) | | story |
| Old World Blues | 35 locations (a challenge count; the page lists 36 places) | the ending slides use thresholds of 25 and 10 locations | story |
| Old World Blues | 10 Sink appliances needed by an achievement; the endings page names nine installable personalities (Biological Research Station, Book Chute, Light Switch 01, Light Switch 02, Sink, Toaster, Muggy, Blind Diode Jefferson, Sink Auto-Doc); the tenth is not identified | [location inventory incomplete] | dlc:old-world-blues |
| Old World Blues | 4 X-8 runs; 3 X-13 runs | | dlc:old-world-blues |
| Lonesome Road | 5 eyebot upgrade circuit boards (achievement ED-Ecated); 20 RALPHIE posters; 10 pieces of Divide history | board and poster positions not read | dlc:lonesome-road |
| Lonesome Road | 30 warheads (achievement Warhead Hunter); 3 Red Glare upgrades; 25 locations | positions not read | late-game |
| Lonesome Road | 6 logs of the add-on's antagonist; 6 memories titled "Most Likely To..." | | story |
| Honest Hearts | no challenge table on the page | | dlc:honest-hearts |

_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/wiki/Old_World_Blues_endings, https://fallout.fandom.com/wiki/Lonesome_Road_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:community-wiki]

- Wand lists Holotape 5 and Star Bottle Cap 50 for the whole game (counts only).
_source: https://wand.com/maps/fallout-new-vegas-ultimate-edition/mojave-wasteland/checklist 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:community-wiki]
- Permanent stat items from the add-ons: four Sink implants (`items/abilities_dlc.md`), the Dead Money Agility-apparel exploit (`nav/dead-money.md`), +1 SPECIAL from Lonesome Road's final quests, and the five ED-E upgrades (the eyebot boards).
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Lonesome_Road_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: dlc:unspecified_ [Single source -- verify · class:community-wiki]

## Other collectibles

> **Cross-system dependency** -- see `dependencies.md` DEP-008.

- Implants: nine at the New Vegas medical clinic from Doctor Usanagi (seven SPECIAL implants at 4,000 caps, NEMEAN 8,000, PHOENIX 12,000); see `items/abilities.md`.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: doctor-usanagi · entity-status: neutral_ [Confirmed: 2 sources, 1 language]
> see npcs/doctor-usanagi.md for full summary
- Colonel Blackwell's key (a filing cabinet in Pearl's barracks, Nellis AFB) opens the Pulse gun chest in the Vault 34 armory.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: easter-egg · spoiler: progression_ [Single source -- verify · class:community-wiki]
- The Followers safehouse key is needed for the Medicine book there, and a REPCONN HQ third-floor key opens the Very Hard door that guards the Energy Weapons book and the Q-35 matter modulator.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_books 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:community-wiki]
- Sunset Sarsaparilla star bottle caps: 50 are needed by Festus for the laser pistol Pew Pew (quest The Legend of the Star).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_unique_weapons, https://steamcommunity.com/sharedfiles/filedetails/?id=200499325, https://strategywiki.org/wiki/Fallout:_New_Vegas/Sunset_Sarsaparilla_Star_Bottle_Caps 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: easter-egg · spoiler: progression · achievement: the-legend-of-the-star · achievement-hidden: unknown · trigger_type: discovery_ [Confirmed: 3 sources, 1 language]
- More than 50 caps exist: Wand's map has 50 pins totalling 55 caps (46 single, 3 doubles, 1 triple). GameBanshee's six sector overviews name 47 caps over 33 pins (for example the Cap Counterfeiting Shack x3 in its cellar, Callville Bay captain's office x2, Bonnie Springs x2, the sunken Sunset truck x3 under Lake Mead, Allied Technologies x2, Hunter's Farm x2, Emergency Service Railyard x2, California Sunset Drive-In x2). A search snippet says GameBanshee counts "over 100" locations; that page was not read.
_source: https://wand.com/maps/fallout-new-vegas-ultimate-edition/mojave-wasteland/checklist/collectibles/star-bottle-cap 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: easter-egg · spoiler: none_ [Single source -- verify · class:editorial-en]
- GameBanshee's six sector overviews name 47 caps over 33 pins (above); a speedrun route numbers 50 caps including 7 caps on a named man's corpse and gunfight loot.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-w.php, https://www.speedrun.com/fallout_nv/guides/40hhg 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: easter-egg · spoiler: progression_ [Single source -- verify · class:editorial-en]
- One cap at the Gypsum train yard's quarry office "will sometimes disappear" if ants fight first.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: easter-egg · spoiler: progression · missable: yes_ [Single source -- verify · class:editorial-en]
- Caps stashes: no dedicated page was found; the "Wasteland" stashes GameBanshee names are suitcases, safes and mailboxes inside the locations listed in `nav/world_map.md`. [location inventory incomplete]
_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-w.php 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Hypothesis -- unverified]
- Hollowed-out rocks: StrategyWiki lists 41 locations (page last edited January 2011); GameBanshee names 14 of them in its sector overviews (Northern Passage, Yangtze Memorial, Goodsprings Cave, both Crescent Canyon pins, Hidden Supply Cave, Primm Pass and others).
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Hollowed_Out_Rocks, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-nw.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-sw.php 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- The other 27 hollowed-out-rock locations on the StrategyWiki list are single-source and were not matched to GameBanshee pins. [location inventory incomplete]
_source: https://strategywiki.org/wiki/Fallout:_New_Vegas/Hollowed_Out_Rocks 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
