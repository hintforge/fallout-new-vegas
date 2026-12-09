# Nav -- World map data (pins, counts and coordinate frames)

**status:** research-integrated <!-- scaffold | research-integrated | live-observed | reconciled -->
**last_reconciled:** 2026-12-09
**research_run:** second pass 2026-12-08 (single researcher; the pin list is one site's numbered inventory)

Data for a later interactive-map tool. The pin ids below are a separate namespace from the zone-ids in `nav/architecture.md`; a pin id is a lower-case hyphenated place name, and a pin's position is given only as its sector and number (no source read gave per-pin coordinates). Skill books and snow globes carry coordinates in `items/collectibles.md`.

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
- Location totals differ by source: 184 fast-travel points (Game8), 189 numbered pins (GameBanshee), 190 marked locations (the Fallout wiki), 195 legend pins including 5 unmarked and 5 vaults (Gamestegy). 189 minus the 5 flagged pins is 184 (arithmetic only; the pin sets were not matched one to one). The totals are four counts of related sets; every value is kept.
_source: https://game8.co/games/Fallout-New-Vegas/archives/455442, https://www.gamebanshee.com/falloutnewvegas/locations/mojavewasteland-ne.php, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_locations, https://gamestegy.com/fallout-new-vegas/maps/mojave-wasteland 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Contradicted across sources -- see notes]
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
