# Nav -- World map data (pins, counts and coordinate frames)

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-24
**research_run:** second pass 2026-12-08 (single researcher; the pin list is one site's numbered inventory)

Data for a later interactive-map tool. The pin ids below are a separate namespace from the zone-ids in `nav/architecture.md`; a pin id is a lower-case hyphenated place name, and in the GameBanshee list a pin's position is its sector and number; the map coordinates read from the game are in their own table below. Skill books and snow globes carry coordinates in `items/collectibles.md`.

## Coordinate frames

| Source | Frame |
|---|---|
| srt4rulez interactive map (GitHub) | Leaflet with a simple coordinate system; the image overlay spans (lat 0, lng 0) to (lat 1024, lng 1024); lat is the vertical axis measured up from the bottom edge, lng the horizontal axis from the left edge; the image is `mojave-wasteland-map.jpg` and its pixel size was not read ("for now, this is just the size of the map image"). To get a top-left pixel on a 1024-square image: x = lng, y = 1024 - lat; as a fraction of the world map: (lng/1024, (1024 - lat)/1024). Examples: the Goodsprings snow globe (lat 472, lng 365.5) is at x 365.5, y 552; the Hoover Dam visitor center (519, 820) is at x 820, y 505; the Nellis museum (916.625, 662.75) is at x 662.75, y 107.375. The seven snow globes and 53 skill-book copies in its marker file use this frame. |
| GameBanshee | numbered pins per compass sector; no coordinates |
| Official Game Guide | [zone.number] tags with page numbers; no coordinates |
| Game8, Gamestegy, Wand, Gamer Guides | JavaScript maps; pin coordinates are not in the page text, so their frames are unrecorded; Game8 and Gamestegy expose only legend counts |
| in-game Pip-Boy map | follows USGS data at 1/25 scale, drawn so each grid space has about three visible landmark locations; the Pip-Boy grid differs from the early PlexiMap grid; no marked edge of the playable area |

_source: https://github.com/srt4rulez/fallout-new-vegas-interactive-map, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php, https://fallout-archive.fandom.com/wiki/Fallout:_New_Vegas_Official_Game_Guide_Collector%27s_Edition_Tour_of_the_Mojave_Wasteland, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_world_map, https://gamestegy.com/fallout-new-vegas/maps/mojave-wasteland 2026-12-08 · capture: web_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:forum]

- That the in-game Pip-Boy map has the same square extent as the srt4rulez image is supported only by a texture name ("Wasteland nv 1024 no map.dds") on the Fallout wiki's world-map page, so the coordinate identity is a hypothesis.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_world_map 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Hypothesis -- unverified]

## Counts

- GameBanshee numbers 189 pins over six sectors (north-west 25, north-east 28, west 33, east 42, south-west 26, south-east 35), five of them flagged "won't show up on your world map": Wins Hideout (NW 25), a train tunnel (NE 28), Sulfur Cave (W 33), the Lonesome Drifter's spot (E 42) and Scorpion Burrow (SW 26).
_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-nw.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-w.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-e.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-sw.php, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-se.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]
- Location totals: the installed game holds 189 map markers in the base game: 186 on the main map, three of which are switched off until later in the game (Goodsprings Cemetery, Jimmy's Well, a ranger's corpse), and three outside it (the Strip's north gate, Vault 3, Miguel's Pawn Shop). Published counts of related sets: 184 fast-travel points (Game8), 189 numbered pins (GameBanshee, 5 of them not on the world map), 190 marked locations (the Fallout wiki), 195 legend pins including 5 unmarked and 5 vaults (Gamestegy).
_source: Data/FalloutNV.esm (installed game files), https://game8.co/games/Fallout-New-Vegas/archives/455442, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations, https://gamestegy.com/fallout-new-vegas/maps/mojave-wasteland 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:datamining]
- The Fallout wiki counts 545 named base-game locations as 190 marked + 255 unmarked + 2 Wild Wasteland + 66 mentioned-only + 25 cut; those components add to 538, not 545, so both figures are kept. The 255 unmarked places and sub-interiors are named on that page but are not typed or placed here.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Contradicted across sources -- see notes]
- Five map vaults (3, 11, 19, 22 and 34) appear in the Fallout wiki's location list, Game8 and Gamestegy; the Fallout wiki's list also names a Vault 21 (a hotel on the Strip), a Vault 24 and a Securitron vault, whose cut or unmarked status is not stated.
_source: https://game8.co/games/Fallout-New-Vegas/archives/455442, https://gamestegy.com/fallout-new-vegas/maps/mojave-wasteland, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 3 sources, 1 language]
- A location is discovered by approach or sight line and becomes fast-travel eligible after it has been visited; the Explorer perk reveals all markers. The start-of-game discovery state of each marker is not stated by any page read.
_source: https://fallout.fandom.com/wiki/Fast_travel, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- The Fallout wiki lists places with no GameBanshee sector pin, including the Vault 21 hotel interior, The Gray, the New Vegas sewers and the Hoover Dam sub-cells.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: late-game_ [Single source -- verify · class:community-wiki]

## Official Game Guide zones (names only, from its table of contents)

Zone 1 (Northwest Mountains): Brooks Tumbleweed Ranch, Northern Passage, Ruby Hill Mine, Griffin Wares Sacked Caravan, Charleston Cave, Silver Peak Mine, Vault 22, Jacobstown, Ranger Station Foxtrot, Red Rock Canyon, Poseidon Gas Station, Nopah Cave, Bonnie Springs, Vault 19, Whittaker Farmstead. Zone 2 (New Vegas Conurbation, exterior): Westside West Entrance, South Cistern, H&H Tools Factory, North Vegas Square, Crimson Caravan Company, New Vegas Medical Clinic, Monte Carlo Suites, Gun Runners, Sunset Sarsaparilla HQ, El Ray Motel (sic), Camp McCarran, East Pump Station, Aerotech Office Park, Vault 3, New Vegas Steel, Samson Rock Crushing Plant, Ant Mound, Hunter's Farm, REPCONN Headquarters. Zone 2A to 2E: Casa Madrid and Westside Co-op; The Gray; Old Mormon Fort, Mick & Ralph's, Ruined Store, Cerulean Robotics, King's School, Atomic Wrangler, Silver Rush; Gomorrah, Lucky 38, Vegas Boulevard Station, The Tops, Ultra-Luxe, Vault 21, Michael Angelo's Workshop; Zapp's Neon Signs. Zone 4 (Southwest Desert): Makeshift Great Khan Camp, Quarry Junction, Goodsprings, Yangtze Memorial, Sloan, Jean Sky Diving, Primm, Mesquite Mountains Crater, Nevada Highway Patrol Station, Jack Rabbit Springs, Mojave Outpost, Nipton, Crescent Canyon West and East. Zone 5 (Central Mountains): Junction 15 Railway Station, 188 Trading Post, El Dorado Substation, Vault 11, Black Mountain, Hidden Valley, HELIOS One, Gibson Scrap Yard, NCR Correctional Facility, REPCONN Test Site, Novac, Ranger Station Charlie, Legion Raid Camp. Zone 6 (East Cliffs and South Rad Zone): Camp Forlorn Hope, Nelson, Clark Field, Techatticup Mine, Searchlight North Gold Mine, Wolfhorn Ranch, Camp Searchlight, Sniper's Nest, Cottonwood Overlook, Cottonwood Cove, Crashed Vertibird, Searchlight Airport, Blue Paradise Vacation Rentals. (Zone 3 and its names are in the pin tables as the north-east and east pins.) The headings are translated; this is a transcript of the Collector's Edition guide, and only its contents list, zone list and the Zone 2 overview were read.
_source: https://fallout-archive.fandom.com/wiki/Fallout:_New_Vegas_Official_Game_Guide_Collector%27s_Edition_Tour_of_the_Mojave_Wasteland 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:official-pr]

## Map coordinates of the 186 pins

Every map marker of the base game's main map, in the same frame as the skill books and snow globes in `items/collectibles.md` (lat up from the bottom edge, lng from the left edge, 0 to 1024). The game's own coordinates were converted with a fit on 31 published book and globe positions; the middle error of those is under 3 units, the largest 7. The Strip's and Freeside's own small maps are not in this frame.

| pin | Name | lat | lng | tier |
|---|---|---|---|---|
| 188-trading-post | 188 Trading Post | 541 | 669 | none |
| abandoned-bos-bunker | Abandoned BoS Bunker | 366 | 787 | progression |
| aerotech-office-park | Aerotech Office Park | 682 | 570 | none |
| allied-technologies-offices | Allied Technologies Offices | 609 | 527 | none |
| ant-mound | Ant Mound | 591 | 534 | progression |
| bitter-springs | Bitter Springs | 728 | 811 | none |
| bitter-springs-recreation-area | Bitter Springs Recreation Area | 685 | 798 | none |
| black-mountain | Black Mountain | 475 | 582 | progression |
| black-rock-cave | Black Rock Cave | 443 | 605 | none |
| bloodborne-cave | Bloodborne Cave | 759 | 761 | none |
| blue-paradise-vacation-rentals | Blue Paradise Vacation Rentals | 87 | 822 | none |
| bonnie-springs | Bonnie Springs | 566 | 382 | none |
| boulder-beach-campground | Boulder Beach Campground | 563 | 748 | none |
| boulder-city | Boulder City | 510 | 739 | none |
| bradleys-shack | Bradley's Shack | 68 | 494 | none |
| brewers-beer-bootlegging | Brewer's Beer Bootlegging | 727 | 404 | none |
| broc-flower-cave | Broc Flower Cave | 197 | 637 | none |
| brooks-tumbleweed-ranch | Brooks Tumbleweed Ranch | 898 | 375 | none |
| brotherhood-of-steel-safehouse | Brotherhood of Steel Safehouse | 756 | 724 | progression |
| caesars-legion-safehouse | Caesar's Legion Safehouse | 78 | 529 | progression |
| california-sunset-drive-in | California Sunset Drive-in | 241 | 352 | none |
| callville-bay | Callville Bay | 662 | 791 | none |
| camp-forlorn-hope | Camp Forlorn Hope | 401 | 766 | progression |
| camp-golf | Camp Golf | 643 | 673 | progression |
| camp-guardian | Camp Guardian | 671 | 874 | progression |
| camp-mccarran | Camp McCarran | 685 | 508 | progression |
| camp-searchlight | Camp Searchlight | 121 | 658 | none |
| cannibal-johnsons-cave | Cannibal Johnson's Cave | 684 | 628 | progression |
| canyon-wreckage | Canyon Wreckage | 281 | 328 | none |
| cap-counterfeiting-shack | Cap Counterfeiting Shack | 688 | 745 | none |
| cassidy-caravans-wreckage | Cassidy Caravans Wreckage | 615 | 560 | none |
| cazador-nest | Cazador Nest | 458 | 739 | progression |
| chances-map | Chance's Map | 644 | 384 | none |
| charleston-cave | Charleston Cave | 800 | 205 | none |
| clark-field | Clark Field | 279 | 678 | none |
| cliffside-prospector-camp | Cliffside Prospector Camp | 218 | 797 | none |
| cottonwood-cove | Cottonwood Cove | 146 | 778 | progression |
| cottonwood-crater | Cottonwood Crater | 52 | 749 | none |
| cottonwood-overlook | Cottonwood Overlook | 118 | 777 | none |
| coyote-den | Coyote Den | 184 | 478 | progression |
| coyote-mines | Coyote Mines | 176 | 704 | progression |
| coyote-tail-ridge | Coyote Tail Ridge | 704 | 786 | progression |
| crashed-b-29 | Crashed B-29 | 630 | 821 | none |
| crashed-vertibird | Crashed Vertibird | 38 | 589 | none |
| crescent-canyon-east | Crescent Canyon East | 34 | 429 | none |
| crescent-canyon-west | Crescent Canyon West | 79 | 361 | none |
| crimson-caravan-company | Crimson Caravan Company | 790 | 558 | none |
| dead-wind-cavern | Dead Wind Cavern | 245 | 528 | progression |
| deserted-shack | Deserted Shack | 579 | 655 | none |
| durable-dunns-sacked-caravan | Durable Dunn's Sacked Caravan | 748 | 598 | progression |
| east-pump-station | East Pump Station | 721 | 591 | none |
| el-dorado-dry-lake | El Dorado Dry Lake | 473 | 674 | none |
| el-dorado-gas-service | El Dorado Gas & Service | 438 | 706 | progression |
| el-dorado-substation | El Dorado Substation | 489 | 618 | none |
| el-rey-motel | El Rey Motel | 681 | 495 | none |
| emergency-service-railyard | Emergency Service Railyard | 267 | 478 | none |
| fields-shack | Fields' Shack | 832 | 634 | progression |
| fire-root-cavern | Fire Root Cavern | 75 | 734 | none |
| fishermans-pride-shack | Fisherman's Pride Shack | 647 | 742 | none |
| followers-outpost | Follower's Outpost | 605 | 628 | progression |
| followers-safehouse | Followers Safehouse | 839 | 343 | progression |
| freesides-east-gate | Freeside's East Gate | 774 | 540 | progression |
| freesides-north-gate | Freeside's North Gate | 803 | 540 | progression |
| gibson-scrap-yard | Gibson Scrap Yard | 373 | 651 | none |
| goodsprings | Goodsprings | 446 | 340 | none |
| goodsprings-cave | Goodsprings Cave | 419 | 381 | none |
| goodsprings-cemetery | Goodsprings Cemetery | 479 | 369 | none |
| goodsprings-source | Goodsprings Source | 378 | 365 | none |
| great-khan-encampment | Great Khan Encampment | 492 | 411 | progression |
| griffin-wares-sacked-caravan | Griffin Wares Sacked Caravan | 840 | 396 | none |
| grub-n-gulp-rest-stop | Grub n' Gulp Rest Stop | 631 | 595 | none |
| guardian-peak | Guardian Peak | 670 | 885 | progression |
| gun-runners | Gun Runners | 763 | 533 | none |
| gypsum-train-yard | Gypsum Train Yard | 713 | 698 | none |
| h-h-tools-factory | H&H Tools Factory | 811 | 508 | progression |
| helios-one | HELIOS One | 405 | 644 | none |
| harpers-shack | Harper's Shack | 267 | 536 | none |
| hidden-supply-cave | Hidden Supply Cave | 181 | 500 | none |
| hidden-valley | Hidden Valley | 421 | 519 | progression |
| highway-95-vipers-encampment | Highway 95 Viper's Encampment | 275 | 639 | progression |
| hoover-dam | Hoover Dam | 518 | 816 | progression |
| horowitz-farmstead | Horowitz Farmstead | 855 | 420 | none |
| hunters-farm | Hunter's Farm | 565 | 503 | none |
| ivanpah-dry-lake | Ivanpah Dry Lake | 192 | 387 | none |
| ivanpah-race-track | Ivanpah Race Track | 162 | 400 | none |
| jack-rabbit-springs | Jack Rabbit Springs | 199 | 439 | none |
| jacobstown | Jacobstown | 753 | 218 | none |
| jean-sky-diving | Jean Sky Diving | 382 | 399 | none |
| jimmys-well | Jimmy's Well | 826 | 633 | progression |
| junction-15-railway-station | Junction 15 Railway Station | 537 | 522 | none |
| lake-las-vegas | Lake Las Vegas | 622 | 665 | none |
| lake-mead-cave | Lake Mead Cave | 620 | 828 | none |
| legates-camp | Legate's Camp | 498 | 919 | story |
| legion-raid-camp | Legion Raid Camp | 200 | 593 | progression |
| lone-wolf-radio | Lone Wolf Radio | 339 | 341 | none |
| lucky-jim-mine | Lucky Jim Mine | 244 | 749 | none |
| makeshift-great-khan-camp | Makeshift Great Khan Camp | 518 | 377 | progression |
| matthews-animal-husbandry-farm | Matthews Animal Husbandry Farm | 94 | 598 | none |
| mesquite-mountains-camp-site | Mesquite Mountains Camp Site | 169 | 301 | none |
| mesquite-mountains-crater | Mesquite Mountains Crater | 231 | 284 | none |
| mojave-drive-in | Mojave Drive-in | 90 | 456 | none |
| mojave-outpost | Mojave Outpost | 104 | 301 | progression |
| mole-rat-ranch | Mole Rat Ranch | 803 | 588 | progression |
| monte-carlo-suites | Monte Carlo Suites | 755 | 448 | none |
| morning-star-cavern | Morning Star Cavern | 106 | 355 | none |
| mountain-shadows-campground | Mountain Shadows Campground | 591 | 685 | none |
| ncr-correctional-facility | NCR Correctional Facility | 352 | 464 | progression |
| ncr-ranger-safehouse | NCR Ranger Safehouse | 526 | 561 | progression |
| ncr-sharecropper-farms | NCR Sharecropper Farms | 716 | 542 | progression |
| neils-shack | Neil's Shack | 479 | 538 | none |
| nellis-air-force-base | Nellis Air Force Base | 849 | 684 | progression |
| nellis-array | Nellis Array | 925 | 729 | progression |
| nellis-hangars | Nellis Hangars | 914 | 688 | progression |
| nelson | Nelson | 327 | 746 | progression |
| nevada-highway-patrol-station | Nevada Highway Patrol Station | 198 | 363 | none |
| new-vegas-medical-clinic | New Vegas Medical Clinic | 791 | 577 | none |
| new-vegas-steel | New Vegas Steel | 660 | 471 | none |
| nipton | Nipton | 131 | 465 | none |
| nipton-road-pit-stop | Nipton Road Pit Stop | 128 | 402 | none |
| nipton-road-reststop | Nipton Road Reststop | 156 | 341 | none |
| nopah-cave | Nopah Cave | 620 | 408 | none |
| north-vegas-square | North Vegas Square | 812 | 523 | none |
| northern-passage | Northern Passage | 870 | 500 | none |
| novac | Novac | 331 | 644 | none |
| old-nuclear-test-site | Old Nuclear Test Site | 55 | 548 | none |
| poseidon-gas-station | Poseidon Gas Station | 664 | 416 | none |
| powder-ganger-camp-east | Powder Ganger Camp East | 316 | 499 | progression |
| powder-ganger-camp-north | Powder Ganger Camp North | 400 | 462 | progression |
| powder-ganger-camp-south | Powder Ganger Camp South | 316 | 448 | progression |
| powder-ganger-camp-west | Powder Ganger Camp West | 357 | 397 | progression |
| primm | Primm | 264 | 387 | none |
| primm-pass | Primm Pass | 270 | 512 | none |
| quarry-junction | Quarry Junction | 490 | 455 | none |
| repconn-headquarters | REPCONN Headquarters | 574 | 577 | progression |
| repconn-test-site | REPCONN Test Site | 340 | 544 | none |
| raided-farmstead | Raided Farmstead | 132 | 588 | none |
| ranger-morales-corpse | Ranger Morales' Corpse | 579 | 594 | progression |
| ranger-station-alpha | Ranger Station Alpha | 572 | 723 | progression |
| ranger-station-bravo | Ranger Station Bravo | 740 | 846 | progression |
| ranger-station-charlie | Ranger Station Charlie | 273 | 588 | progression |
| ranger-station-delta | Ranger Station Delta | 448 | 780 | progression |
| ranger-station-echo | Ranger Station Echo | 205 | 747 | progression |
| ranger-station-foxtrot | Ranger Station Foxtrot | 735 | 350 | progression |
| rauls-shack | Raul's Shack | 775 | 666 | progression |
| red-rock-canyon | Red Rock Canyon | 657 | 324 | none |
| red-rock-drug-lab | Red Rock Drug Lab | 694 | 317 | progression |
| remnants-bunker | Remnants Bunker | 746 | 320 | story |
| ruby-hill-mine | Ruby Hill Mine | 849 | 314 | none |
| samson-rock-crushing-plant | Samson Rock Crushing Plant | 604 | 469 | none |
| scavenger-platform | Scavenger Platform | 618 | 765 | none |
| scorpion-gulch | Scorpion Gulch | 392 | 561 | progression |
| searchlight-airport | Searchlight Airport | 56 | 681 | none |
| searchlight-east-gold-mine | Searchlight East Gold Mine | 106 | 701 | none |
| searchlight-north-gold-mine | Searchlight North Gold Mine | 158 | 690 | none |
| silver-peak-mine | Silver Peak Mine | 792 | 300 | none |
| sloan | Sloan | 463 | 476 | none |
| smith-mesa-prospector-camp | Smith Mesa Prospector Camp | 96 | 769 | none |
| snipers-nest | Sniper's Nest | 146 | 738 | none |
| snyder-prospector-camp | Snyder Prospector Camp | 216 | 683 | none |
| south-cistern | South Cistern | 780 | 492 | none |
| south-vegas-ruins-east-entrance | South Vegas Ruins East Entrance | 661 | 460 | progression |
| south-vegas-ruins-west-entrance | South Vegas Ruins West Entrance | 674 | 432 | progression |
| southern-nevada-wind-farm | Southern Nevada Wind Farm | 376 | 711 | none |
| spring-mt-ranch-state-park | Spring Mt. Ranch State Park | 591 | 335 | none |
| sunset-sarsaparilla-headquarters | Sunset Sarsaparilla Headquarters | 716 | 450 | progression |
| techatticup-mine | Techatticup Mine | 282 | 771 | none |
| the-basincreek-building | The Basincreek Building | 617 | 498 | progression |
| the-devils-gullet | The Devil's Gullet | 431 | 394 | progression |
| the-devils-throat | The Devil's Throat | 756 | 905 | progression |
| the-fort | The Fort | 585 | 869 | story |
| the-prospectors-den | The Prospector's Den | 225 | 445 | progression |
| the-thorn | The Thorn | 784 | 453 | progression |
| toxic-dump-site | Toxic Dump Site | 323 | 685 | none |
| tribal-village | Tribal Village | 537 | 331 | none |
| vault-11 | Vault 11 | 508 | 658 | none |
| vault-19 | Vault 19 | 562 | 430 | none |
| vault-22 | Vault 22 | 788 | 365 | none |
| vault-34 | Vault 34 | 708 | 638 | none |
| walking-box-cavern | Walking Box Cavern | 205 | 529 | none |
| west-pump-station | West Pump Station | 650 | 488 | progression |
| westside-south-entrance | Westside South Entrance | 790 | 453 | progression |
| westside-west-entrance | Westside West Entrance | 806 | 436 | progression |
| whittaker-farmstead | Whittaker Farmstead | 565 | 458 | none |
| wolfhorn-ranch | Wolfhorn Ranch | 156 | 550 | none |
| wrecked-highwayman | Wrecked Highwayman | 243 | 664 | none |
| yangtze-memorial | Yangtze Memorial | 449 | 413 | none |

_source: Data/FalloutNV.esm (installed game files), https://github.com/srt4rulez/fallout-new-vegas-interactive-map 2026-12-24 · capture: derived · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: optional · spoiler: progression_ [Single source -- verify · class:datamining]

## GameBanshee pin inventory

Type legend (the guide's own classification from names and page text; no source gives a per-pin type): T town, K casino, V vault, C cave / mine / burrow, B base / camp / faction site, R ruin / shack / farm / roadside stop, L landmark / natural feature. A pin whose name alone carries a faction, a foe species or a late reveal is tagged above `none` in the `tier` column.

North-west sector (25 pins)

| n | pin-id | type | tier |
|---|---|---|---|
| 1 | camp-mccarran | B | progression |
| 2 | el-rey-motel | R | none |
| 3 | south-vegas-ruins.west-entrance | R | none |
| 4 | sunset-sarsaparilla-hq | B | none |
| 5 | monte-carlo-suites | R | none |
| 6 | strip.north-gate | T | none |
| 7 | south-cistern | R | none |
| 8 | westside.west-entrance | T | none |
| 9 | westside.miguels-pawn-shop | R | none |
| 10 | the-thorn (with westside.south-entrance) | T | none |
| 11 | hh-tools-factory | R | none |
| 12 | northern-passage | L | none |
| 13 | horowitz-farmstead | R | none |
| 14 | griffin-wares-sacked-caravan | R | none |
| 15 | brooks-tumbleweed-ranch | R | none |
| 16 | followers-safehouse | B | progression |
| 17 | ruby-hill-mine | C | none |
| 18 | charleston-cave | C | none |
| 19 | jacobstown | T | none |
| 20 | silver-peak-mine | C | none |
| 21 | vault-22 | V | none |
| 22 | remnants-bunker | B | story |
| 23 | ranger-station-foxtrot | B | progression |
| 24 | brewers-beer-bootlegging | R | none |
| 25 | wins-hideout (not shown on the world map) | R | none |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-nw.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:editorial-en]

North-east sector (28 pins)

| n | pin-id | type | tier |
|---|---|---|---|
| 1 | aerotech-office-park | B | none |
| 2 | ncr-sharecropper-farms | B | progression |
| 3 | east-pump-station | R | none |
| 4 | durable-dunns-wrecked-caravan | R | none |
| 5 | cannibal-johnsons-cave | C | progression |
| 6 | vault-34 | V | none |
| 7 | gun-runners | B | none |
| 8 | freeside.east-gate | T | none |
| 9 | north-vegas-square | T | none |
| 10 | freeside.north-gate | T | none |
| 11 | crimson-caravan-company | B | none |
| 12 | new-vegas-medical-clinic | B | none |
| 13 | mole-rat-ranch | R | progression |
| 14 | fields-shack (Jimmy's Well with the Wild Wasteland trait) | R | progression |
| 15 | nellis-afb | B | progression |
| 16 | nellis-hangars | B | progression |
| 17 | nellis-array | B | progression |
| 18 | rauls-shack | R | progression |
| 19 | gypsum-train-yard | R | none |
| 20 | bos-safehouse | B | progression |
| 21 | bloodborne-cave | C | none |
| 22 | cap-counterfeiting-shack | R | none |
| 23 | coyote-tail-ridge | L | progression |
| 24 | bitter-springs-recreation-area | R | none |
| 25 | bitter-springs | T | none |
| 26 | ranger-station-bravo | B | progression |
| 27 | devils-throat | L | progression |
| 28 | train-tunnel (not shown on the world map) | C | none |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

West sector (33 pins)

| n | pin-id | type | tier |
|---|---|---|---|
| 1 | goodsprings | T | none |
| 2 | goodsprings-cemetery | R | none |
| 3 | yangtze-memorial | L | none |
| 4 | devils-gullet | L | none |
| 5 | goodsprings-cave | C | none |
| 6 | goodsprings-source | L | none |
| 7 | jean-sky-diving | R | none |
| 8 | powder-ganger-camp-west | B | progression |
| 9 | lone-wolf-radio | R | none |
| 10 | ncr-correctional-facility | B | progression |
| 11 | powder-ganger-camp-north | B | progression |
| 12 | hidden-valley | B | progression |
| 13 | sloan | T | none |
| 14 | quarry-junction | R | none |
| 15 | great-khan-encampment | B | progression |
| 16 | makeshift-great-khan-camp | B | progression |
| 17 | tribal-village | R | none |
| 18 | bonnie-springs | R | none |
| 19 | spring-mt-ranch-state-park | L | none |
| 20 | red-rock-canyon | B | none |
| 21 | chances-map | L | none |
| 22 | nopah-cave | C | none |
| 23 | vault-19 | V | none |
| 24 | whittaker-farmstead | R | none |
| 25 | hunters-farm | R | none |
| 26 | samson-rock-crushing-plant | R | none |
| 27 | basincreek-building | R | none |
| 28 | vault-3 | V | none |
| 29 | poseidon-gas-station | R | none |
| 30 | south-vegas-ruins.east-entrance | R | none |
| 31 | new-vegas-steel | R | none |
| 32 | west-pump-building | R | none |
| 33 | sulfur-cave (not shown on the world map) | C | none |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-w.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

East sector (42 pins)

| n | pin-id | type | tier |
|---|---|---|---|
| 1 | repconn-test-site | B | none |
| 2 | scorpion-gulch | L | progression |
| 3 | helios-one | B | none |
| 4 | gibson-scrap-yard | R | none |
| 5 | southern-nevada-wind-farm | R | none |
| 6 | abandoned-bos-bunker | B | progression |
| 7 | camp-forlorn-hope | B | progression |
| 8 | ranger-station-delta | B | progression |
| 9 | cazador-nest | C | progression |
| 10 | el-dorado-gas-and-service | R | none |
| 11 | el-dorado-dry-lake | L | none |
| 12 | vault-11 | V | none |
| 13 | el-dorado-substation | B | none |
| 14 | black-rock-cave | C | none |
| 15 | black-mountain | T | progression |
| 16 | neils-shack | R | none |
| 17 | junction-15-railway-station | R | none |
| 18 | ncr-ranger-safehouse | B | progression |
| 19 | ant-mound | C | progression |
| 20 | allied-technologies-offices | R | none |
| 21 | cassidy-caravans-wreckage | R | none |
| 22 | repconn-hq | B | none |
| 23 | grub-n-gulp-rest-stop | R | none |
| 24 | followers-outpost | B | progression |
| 25 | camp-golf | B | progression |
| 26 | lake-las-vegas | L | none |
| 27 | mountain-shadows-campground | R | none |
| 28 | deserted-shack | R | none |
| 29 | 188-trading-post | T | none |
| 30 | boulder-city | T | none |
| 31 | ranger-station-alpha | B | progression |
| 32 | boulder-beach-campground | R | none |
| 33 | hoover-dam | B | progression |
| 34 | legates-camp | B | story |
| 35 | the-fort | B | story |
| 36 | lake-mead-cave | C | none |
| 37 | crashed-b-29 | L | none |
| 38 | scavenger-platform | R | none |
| 39 | fishermans-pride-shack | R | none |
| 40 | callville-bay | R | none |
| 41 | camp-guardian | B | progression |
| 42 | lonesome-drifter (not shown on the world map) | L | progression |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-e.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story_ [Single source -- verify · class:editorial-en]

South-west sector (26 pins)

| n | pin-id | type | tier |
|---|---|---|---|
| 1 | canyon-wreckage | L | none |
| 2 | primm | T | none |
| 3 | california-sunset-drive-in | R | none |
| 4 | mesquite-mountains-crater | L | none |
| 5 | nevada-highway-patrol-station | R | none |
| 6 | ivanpah-dry-lake | L | none |
| 7 | ivanpah-race-track | R | none |
| 8 | mesquite-mountains-camp-site | R | none |
| 9 | nipton-road-reststop | R | none |
| 10 | mojave-outpost | B | progression |
| 11 | morning-star-cavern | C | none |
| 12 | crescent-canyon-west | L | none |
| 13 | nipton-road-pit-stop | R | none |
| 14 | crescent-canyon-east | L | none |
| 15 | mojave-drive-in | R | none |
| 16 | bradleys-shack | R | none |
| 17 | nipton | T | none |
| 18 | hidden-supply-cave | C | none |
| 19 | coyote-den | C | progression |
| 20 | jack-rabbit-springs | L | none |
| 21 | prospectors-den | C | none |
| 22 | emergency-service-railyard | R | none |
| 23 | primm-pass | L | none |
| 24 | powder-ganger-camp-south | B | progression |
| 25 | powder-ganger-camp-east | B | progression |
| 26 | scorpion-burrow (not shown on the world map) | C | progression |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-sw.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

South-east sector (35 pins)

| n | pin-id | type | tier |
|---|---|---|---|
| 1 | nelson | T | progression |
| 2 | techatticup-mine | C | none |
| 3 | lucky-jim-mine | C | none |
| 4 | cliffside-prospector-camp | R | none |
| 5 | ranger-station-echo | B | progression |
| 6 | snipers-nest | R | none |
| 7 | cottonwood-cove | T | progression |
| 8 | cottonwood-overlook | L | none |
| 9 | smith-mesa-prospector-camp | R | none |
| 10 | blue-paradise-vacation-rentals | R | none |
| 11 | cottonwood-crater | L | none |
| 12 | fire-root-cavern | C | none |
| 13 | searchlight-airport | R | none |
| 14 | searchlight-east-gold-mine | C | none |
| 15 | camp-searchlight | T | none |
| 16 | searchlight-north-gold-mine | C | none |
| 17 | coyote-mines | C | progression |
| 18 | broc-flower-cave | C | none |
| 19 | snyder-prospector-camp | R | none |
| 20 | wrecked-highwayman | R | none |
| 21 | highway-95-vipers-encampment | R | progression |
| 22 | clark-field | R | none |
| 23 | toxic-dump-site | R | none |
| 24 | novac | T | none |
| 25 | ranger-station-charlie | B | progression |
| 26 | harpers-shack | R | none |
| 27 | dead-wind-cavern | C | progression |
| 28 | walking-box-cavern | C | none |
| 29 | legion-raid-camp | B | progression |
| 30 | wolfhorn-ranch | R | none |
| 31 | raided-farmstead | R | none |
| 32 | matthews-animal-husbandry-farm | R | none |
| 33 | crashed-vertibird | R | none |
| 34 | old-nuclear-test-site | R | none |
| 35 | caesars-legion-safehouse | B | progression |

_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-se.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-en]

- The Northern Passage pin (NW 12) is a boulder-blocked cave that GameBanshee's page ties to future downloadable content.
_source: https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-nw.php 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:editorial-en]
- The pin names were spot-checked against the Fallout wiki's marked and unmarked lists (the names appear there), not matched row by row.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
