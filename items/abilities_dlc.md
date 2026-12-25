# Fallout: New Vegas -- DLC abilities (level cap, perks, traits, implants)

**status:** research-integrated
**last_reconciled:** 2026-12-09
**research_run:** 2026-12-09 (one researcher, one run; the Fallout wiki family counts as ONE publication, so most rows are single-source)
<!-- zipper 2026-12-09: accepted as design -- add-on tables here, base-game tables in `items/abilities.md`, same row format so a planner reads both; split by owner, not by topic. Do not merge. -->

Planner tables for what the four story add-ons change in character building. Same row format as `items/abilities.md`: requirement shorthand ST / PE / EN / CH / IN / AG / LK are base SPECIAL values, skills are written out, "none" means no requirement. Extra columns: DLC (which add-on owns the row), Form ID (as printed; "xx" is the load-order prefix of an add-on record) and `tier` (the spoiler vocabulary). Base-game perks, traits and the SPECIAL table stay in `items/abilities.md`. Gun Runners' Arsenal adds one perk and Courier's Stash adds nothing here (see the last section).

## Level cap

- Base level cap is 30. Each of the four story add-ons raises it by 5 when it is installed, without needing to be played: Dead Money to 35, Honest Hearts to 40, Old World Blues to 45, Lonesome Road to 50. With all four installed the cap is 50.
_source: https://fallout.fandom.com/wiki/Dead_Money, https://store.steampowered.com/api/appdetails?appids=72730, https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:dead-money_ [Confirmed: 3 sources, 1 language]
- Dead Money: the cap is 35 (Fandom, Steam and SegmentNext agree). Old World Blues (45) and Lonesome Road (50) are likewise confirmed by the Fandom, Steam and SegmentNext pages; Honest Hearts (40) rests on the Fandom page and SegmentNext's table (two publications; Steam was not read for it).
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://store.steampowered.com/api/appdetails?appids=72750, https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:old-world-blues_ [Confirmed: 3 sources, 1 language]
- Gun Runners' Arsenal changes no cap, and neither does Courier's Stash.
_source: https://segmentnext.com/fallout-new-vegas/dlc-guide, https://fallout.fandom.com/wiki/Courier's_Stash 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:item-packs_ [Confirmed: 2 sources, 1 language]
- Bug (German wiki): removing Dead Money before reaching level 30 leaves the cap at 30. The wording of the page ("after the loaded message") is unclear.
_source: https://fallout.fandom.com/de/wiki/Dead_Money 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:community-wiki]
- No page read says the number of perk picks per level changes with any add-on, so the rule from the base tables (one regular perk at every even level) is assumed unchanged. This is an inference from silence.
_source: https://fallout.fandom.com/wiki/Dead_Money 2026-12-09 · capture: derived · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_ [Hypothesis -- unverified]
- Three perks that need a very high Karma value or level (the level-50 Karma perks, listed below) exist only once all four add-ons raise the cap to 50.
_source: https://fallout.fandom.com/wiki/Lonesome_Road_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:lonesome-road_ [Single source -- verify · class:community-wiki]
- Lonesome Road also gives one extra SPECIAL point at the end of the add-on, spent on any stat. It may overlap with the +1 SPECIAL that some of its special perks give; no page says whether they stack.
_source: https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 2 · puzzle-tier: 2 · category: mainline · spoiler: dlc:lonesome-road_ [Confirmed: 2 sources, 1 language]

## Traits (Old World Blues adds six; the other add-ons add none)

> **Cross-system dependency** -- see `dependencies.md` DEP-013.

Dead Money and Honest Hearts add no traits; the pages read have no trait section, which is an absence from one page rather than a stated fact. Lonesome Road adds none either (no source printed). Courier's Stash and Gun Runners' Arsenal add none.

| Trait | DLC | Benefit | Drawback | Form ID | tier |
|---|---|---|---|---|---|
| Claustrophobia | Old World Blues | +1 to every SPECIAL stat while outdoors | -1 to every SPECIAL stat while indoors | xx0133AE | dlc:old-world-blues |
| Early Bird | Old World Blues | +2 to every SPECIAL stat from 6am to 12pm | -1 to every SPECIAL stat from 6pm to 6am | xx012767 | dlc:old-world-blues |
| Hoarder | Old World Blues | +25 lb carry weight | -1 to every SPECIAL stat while carried equipment weighs under 160 lb | xx01276D | dlc:old-world-blues |
| Hot Blooded | Old World Blues | +15% damage below 50% health | -2 Perception and -2 Agility below 50% health | xx01276B | dlc:old-world-blues |
| Logan's Loophole | Old World Blues | chems last twice as long and the addiction rate is zero | the level cap is locked at 30 | xx01276E | dlc:old-world-blues |
| Skilled | Old World Blues | +5 to every skill | -10% experience | xx012B86 | dlc:old-world-blues |

_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:old-world-blues_ [Confirmed: 2 sources, 1 language]

- Names and effects are confirmed by two publications; the Form IDs rest on the Fandom page alone. The Sink Auto-Doc (Old World Blues) lets you change traits one time only.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:community-wiki]
- Not verified by any page read: that the Skilled trait stacks its +5 each time it is picked again, and that the Wild Wasteland trait can be re-assigned at the Auto-Doc. `items/abilities.md` states the stacking as a claim from an earlier page; the trait's script in the game files fits it, but it was not tried in play.
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:old-world-blues_ [Hypothesis -- unverified]

## Regular perks (chosen at level-up)

Level 36 and 40 perks exist only with the cap raised that far.

| Perk | DLC | Lvl | Requirements | Ranks | Effect | Obtain | Form ID | tier |
|---|---|---|---|---|---|---|---|---|
| In Shining Armor | Dead Money | 2 | Repair 20, Science 70 | 1 | not implemented: it does nothing in the game (intended +5 DT against energy in metal armor, +2 more with reflective eyewear or helmets) | level-up | xx00F216, xx00F217 | dlc:dead-money |
| Junk Rounds | Dead Money | 2 | LK 6, Repair 45 | 1 | craft ammo from scrap metal and tin cans | level-up | xx00FB6A | dlc:dead-money |
| Light Touch | Dead Money | 2 | AG 6, Repair 45 | 1 | in light armor +5% critical chance; enemies get -25% critical chance against you | level-up | xx00E87B | dlc:dead-money |
| Old World Gourmet | Dead Money | 2 | EN 6, Survival 45 | 1 | +25% addiction resistance, +50% health from snack foods, scotch, vodka and wine heal | level-up | xx00F96F | dlc:dead-money |
| And Stay Back | Dead Money | 10 | Guns 70 | 1 | shotgun pellets have a 10% chance of knockback | level-up | xx00F218 | dlc:dead-money |
| Heavyweight | Dead Money | 12 | ST 7 | 1 | weapons over 10 weight count as half | level-up | xx011468 | dlc:dead-money |
| Hobbler | Dead Money | 12 | PE 7 | 1 | +25% chance to hit legs in V.A.T.S. | level-up | xx011469 | dlc:dead-money |
| Grunt | Honest Hearts | 8 | Guns 45, Explosives 20 | 1 | +25% damage with the listed 9mm and .45 guns, service rifles, carbines, light machine guns, frag grenades, grenade rifles and launchers and combat knives (not for weapons from other add-ons) | level-up | xx00F677 | dlc:honest-hearts |
| Home on the Range | Honest Hearts | 8 | Survival 70 | 1 | sleep at any campfire; the campfire cannot be used in combat | level-up | xx00B2F3 | dlc:honest-hearts |
| Sneering Imperialist | Honest Hearts | 8 | none | 1 | +15% damage and +25% V.A.T.S. accuracy against tribal or raider characters | level-up | xx00F67B | dlc:honest-hearts |
| Tribal Wisdom | Honest Hearts | 8 | Survival 70 | 1 | -50% limb damage from animals, mutants and insects; +25% poison resistance; eat mutated insects while sneaking | level-up | xx00F679 | dlc:honest-hearts |
| Fight the Power! | Honest Hearts | 10 | none | 1 | +2 DT and +5% critical chance against targets wearing NCR, Legion or Brotherhood armor | level-up | xx00F67C | dlc:honest-hearts |
| Atomic! | Old World Blues | 20 | EN 6 | 1 | in irradiated areas +25% move and attack speed, +2 DT and "+2 ST" as the page writes it (the stat letters may be a typo); action-point regeneration 1.1x to 1.5x with excess radiation | level-up | xx008011 | dlc:old-world-blues |
| Mile in Their Shoes | Old World Blues | 20 | Survival 25 | 1 | Squeezin's also gives +1 PE, +5 poison resistance and +5 Sneak | level-up | xx009619 | dlc:old-world-blues |
| Them's Good Eatin' | Old World Blues | 20 | Survival 55 | 1 | 50% chance a killed creature carries thin red paste or blood sausage | level-up | xx0098C9 | dlc:old-world-blues |
| Implant GRX | Old World Blues | 30 | EN 8 | 2 | non-addictive turbo injector; rank 2 gives a 3-second effect and 10 uses a day | level-up | xx009D48 | dlc:old-world-blues |
| Alertness | Lonesome Road | 12 | PE 6-9 | 1 | +2 PE while crouched and still | level-up | xx00C252 | dlc:lonesome-road |
| Walker Instinct | Lonesome Road | 18 | Survival 50 | 1 | +1 PE and +1 AG outside | level-up | xx00C254 | dlc:lonesome-road |
| Irradiated Beauty | Lonesome Road | 22 | EN 8 | 1 | sleep removes all rads (Hardcore: 100) | level-up | xx00C255 | dlc:lonesome-road |
| Voracious Reader | Lonesome Road | 22 | IN 7 | 1 | damaged books become blank magazines; you can copy magazines | level-up | xx00C253 | dlc:lonesome-road |
| Lessons Learned | Lonesome Road | 26 | IN 6 | 1 | +1% experience per player level | level-up | xx00C256 | dlc:lonesome-road |
| Tunnel Runner | Lonesome Road | 26 | AG 8 | 1 | +25% sneak speed in light or no armor | level-up | xx00C258 | dlc:lonesome-road |
| Roughin' It | Lonesome Road | 28 | Survival 100 | 1 | sleeping outside gives Well Rested | level-up | xx00C251 | dlc:lonesome-road |
| Burden to Bear | Lonesome Road | 30 | ST 6, EN 6 | 1 | +50 carry weight | level-up | xx00C250 | dlc:lonesome-road |
| Broad Daylight | Lonesome Road | 36 | none | 1 | no Sneak penalty with the Pip-Boy light | level-up | xx00A6DF | dlc:lonesome-road |
| Certified Tech | Lonesome Road | 40 | none | 1 | +25% critical chance against robots; 85% chance of an extra crafting component | level-up | xx00A6DE | dlc:lonesome-road |
| Ain't Like That Now | Lonesome Road | 50 | Karma below -250 | 1 | Karma resets to 0; +25% AP regeneration, +20% attack speed, critical-hit immunity | level-up | xx00A749 | dlc:lonesome-road |
| Just Lucky I'm Alive | Lonesome Road | 50 | Karma -250 to 250 | 1 | +4 LK for 3 minutes after a fight that leaves you under 25% health; critical-hit immunity; +50% critical damage | level-up | xx00C24F | dlc:lonesome-road |
| Thought You Died | Lonesome Road | 50 | Karma 250 or more | 1 | +10 health per 100 Karma; Karma resets to 0; +10% damage; critical-hit immunity | level-up | xx00C24E | dlc:lonesome-road |

_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Honest_Hearts, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://fallout.fandom.com/de/wiki/Honest_Hearts, https://fallout.fandom.com/de/wiki/Lonesome_Road_(Add-On) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:community-wiki]

- Counts: 7 Dead Money, 6 Honest Hearts, 4 Old World Blues and 13 Lonesome Road regular perks; German and Polish wiki pages copy the English requirements and are the same publication.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks 2026-12-09 · capture: derived · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:unspecified_

### Eye for Eye

| Perk | DLC | Lvl | Requirements | Effect | tier |
|---|---|---|---|---|---|
| Eye for Eye | Honest Hearts | 20 | none | +10% damage per crippled limb | dlc:honest-hearts |

_source: Data/HonestHearts.esm (installed game files), https://fallout.fandom.com/wiki/Honest_Hearts, https://fallout.fandom.com/de/wiki/Honest_Hearts 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:honest-hearts_ [Single source -- verify · class:datamining]

## Companion perks (earned while the companion is in the party)

| Perk | DLC | Earned with | Effect | Form ID | tier |
|---|---|---|---|---|---|
| Ravenous Hunger | Dead Money | Dog | Dog eats the limbs of ghost people to stop their revival | N/A | dlc:dead-money |
| Unclean Living | Dead Money | Dean Domino | temporary protection from the Cloud; 25% less damage | xx008A2F | dlc:dead-money |
| Quiet As The Waters | Honest Hearts | Waking Cloud | White Legs have -3 Perception against you | xx00B2F7 | dlc:honest-hearts |
| Well-Stacked Cairns | Honest Hearts | Follows-Chalk | summits reveal map markers; +3 PE | xx00B2F6 | dlc:honest-hearts |
| Camarader-E | Lonesome Road | ED-E (the duplicate, 5 ranks, raised by the five eyebot circuit boards) | weapon repair 25% once a day; makes energy and microfusion cells once a day; +2 DT; +5 beam weapon damage; +5% V.A.T.S. hit chance | xx00A602 | dlc:lonesome-road |

_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Honest_Hearts, https://fallout.fandom.com/wiki/Lonesome_Road_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:community-wiki]

- Two companion perks name a story character or a twist and carry the story tier: Dead Money's companion perk In My Footsteps (companion God, xx013B26: traps do not trigger, stealth bonus) and Honest Hearts' Way of the Canaanite (companion Joshua Graham, xx00B2F5: lower spread and double critical chance with .45 Auto pistols).
_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Honest_Hearts 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:community-wiki]
- Signal Interference (Dead Money, companion Christine, xx008A2E) raises the time before the collar goes off near a signal by 50% and gives a short grace period before it starts.
_source: Data/DeadMoney.esm (installed game files), https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/pl/wiki/Krwawa_Forsa 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:datamining]
- ED-E's weapon repair is once a day and restores 25% of the condition (the Camarader-E perk text). The perk text calls the energy-cell option daily too, but the game's own timer for it is written as an hourly one, so it may come back sooner; not tried in play. SegmentNext's "once per 13 hours" is not in the perk.
_source: Data/LonesomeRoad.esm (installed game files), https://segmentnext.com/fallout-new-vegas/dlc-guide, https://fallout.fandom.com/wiki/Lonesome_Road_(add-on) 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:lonesome-road · entity: ed-e · entity-status: party_ [Single source -- verify · class:datamining]
> see npcs/ed-e.md for full summary

## Special and challenge perks

| Perk | DLC | How it is earned | Effect | Ranks | Form ID | tier |
|---|---|---|---|---|---|---|
| Coin Operator | Dead Money | talk to Christine (recipe: 1 fission battery and 2 scrap metal make 50 chips) | teaches the chip recipe | 1 | xx01039B | dlc:dead-money |
| Ghost Hunter | Dead Money | talk to Dog | ghost people die outright more often | 1 | xx01039A | dlc:dead-money |
| Brainless | Old World Blues | automatic at the first quest of the add-on; swaps with Big Brained | head cannot be crippled; +25% addiction resistance; +5% DT | 1 | xx0098BE | dlc:old-world-blues |
| Heartless | Old World Blues | automatic; swaps with Cardiac Arrest | poison immunity; -50% critical chance for robots against you; healing bonus | 1 | xx0098C2 | dlc:old-world-blues |
| Spineless | Old World Blues | automatic; swaps with Reinforced Spine | torso cannot be crippled; +1 ST; +1 DT | 1 | xx0098BC | dlc:old-world-blues |
| Big Brained | Old World Blues | Sink Auto-Doc after the add-on; swaps with Brainless | not implemented properly; intended +10% addiction resistance and +10% DT | 1 | xx015BBA | dlc:old-world-blues |
| Cardiac Arrest | Old World Blues | Auto-Doc; swaps with Heartless | +50% poison resistance; -25% critical chance for robots against you | 1 | xx015BBB | dlc:old-world-blues |
| Reinforced Spine | Old World Blues | Auto-Doc; swaps with Spineless | torso can be crippled; +2 ST; +2 DT | 1 | xx015BBC | dlc:old-world-blues |
| DNAgent | Old World Blues | complete the quest X-8 Data Retrieval Test | +10% damage against night stalkers | 1 | xx009617 | dlc:old-world-blues |
| DNAvenger | Old World Blues | challenge: kill 2, 3 and 5 cazadores in Big MT | +10%, +20%, +30% damage against cazadores | 3 | xx00DA28 | dlc:old-world-blues |
| Stealth Suit Mk II (perk) | Old World Blues | finish the quest Project X-13 | not implemented properly; intended +20% sneak speed | 4 | xx00E845 | dlc:old-world-blues |
| Marked | Lonesome Road | kill three named Marked Men | +10% damage and +10% DT against Marked Men | 1 | xx00A6DD | dlc:lonesome-road |

_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Old_World_Blues_(add-on), https://fallout.fandom.com/wiki/Lonesome_Road_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:community-wiki]

### Special perks that depend on a branch choice or a hidden character

| Perk | DLC | How it is earned | Effect | Form ID | tier |
|---|---|---|---|---|---|
| Elijah's Last Words | Dead Money | give Veronica the holomessage of Dead Money's antagonist | her melee speed +150% and 25% chance to knock down | xx00D4A8 | story |
| The Bear-Slayer | Lonesome Road | launch at the NCR | +1 SPECIAL point; Legion fame and NCR infamy | xx00C25B | story |
| Dead Man's Burden | Lonesome Road | launch at both targets | +1 SPECIAL point; Boomers and Powder Gangers fame; Legion and NCR infamy | xx00C25A | story |
| Divide Survivor | Lonesome Road | stop the launch | +1 SPECIAL point; Brotherhood and Followers fame | xx00C25C | story |
| Scourge of the East | Lonesome Road | launch at the Legion | +1 SPECIAL point; NCR fame; Legion infamy | xx00C259 | story |
| Lonesome Road (perk) | Lonesome Road | leave ED-E behind in the final temple | +10% damage and +10% V.A.T.S. hit chance with no companion | xx00A6DC | story |

_source: https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/wiki/Lonesome_Road_(add-on), https://fallout.fandom.com/de/wiki/Lonesome_Road_(Add-On) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:lonesome-road_ [Single source -- verify · class:community-wiki]

- Elijah's Ramblings (Dead Money, xx00D4A9; keep the holomessage after Veronica unlocks the perk) gives +50% melee critical damage: the perk multiplies it by 1.5, although its own text says 150% more.
_source: Data/DeadMoney.esm (installed game files), https://fallout.fandom.com/wiki/Dead_Money, https://fallout.fandom.com/de/wiki/Dead_Money 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:datamining]
- Sierra Madre Martini (Dead Money, xx01039E; talk to Dean; recipe: 2 junk food, 1 tin can and 1 jar of Cloud residue) is a campfire item with +75 health, +4 EN and +2 ST for 240 s, and a 15% addiction chance (alcohol).
_source: Data/DeadMoney.esm (installed game files), https://fallout.fandom.com/de/wiki/Dead_Money 2026-12-24 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:dead-money_ [Single source -- verify · class:datamining]

## Implant perks (Old World Blues, bought at the Sink Auto-Doc)

> **Cross-system dependency** -- see `dependencies.md` DEP-012.

| Implant | DLC | Cost (caps) | Effect | Form ID | tier |
|---|---|---|---|---|---|
| Implant C-13 | Old World Blues | 8,000 | +10% damage against cazadores | xx009616 | dlc:old-world-blues |
| Implant M-5 | Old World Blues | 10,000 | +20% crouched speed | xx009614 | dlc:old-world-blues |
| Implant Y-3 | Old World Blues | 12,000 | removes radiation from irradiated water | xx009615 | dlc:old-world-blues |
| Implant Y-7 | Old World Blues | 20,000 | +5 health and +2 AP from food | xx00961A | dlc:old-world-blues |

_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:community-wiki]

- These four can be bought regardless of the base game's Doctor Usanagi implant limit (see `items/abilities.md`, implant perks).
_source: https://fallout.fandom.com/wiki/Old_World_Blues_(add-on) 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: dlc:old-world-blues · entity: doctor-usanagi · entity-status: neutral_ [Single source -- verify · class:community-wiki]
> see npcs/doctor-usanagi.md for full summary

## Gun Runners' Arsenal and Courier's Stash

- Gun Runners' Arsenal adds one perk, Mad Bomber. Only its name is held: the level, requirements and effect were not read. The base-game recipe tables that mention Mad Bomber (`items/materials.md`) use a Gun Runners' Arsenal perk.
_source: https://fallout.fandom.com/wiki/Gun_Runners'_Arsenal 2026-12-09 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:gun-runners-arsenal_ [Single source -- verify · class:community-wiki]
- Courier's Stash adds no perk, trait or level change.
_source: https://fallout.fandom.com/wiki/Courier's_Stash, https://segmentnext.com/fallout-new-vegas/dlc-guide 2026-12-09 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:item-packs_ [Confirmed: 2 sources, 1 language]
