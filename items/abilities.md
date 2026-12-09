# Fallout: New Vegas -- Abilities (SPECIAL, skills, traits, perks)

**status:** research-integrated
**last_reconciled:** 2026-12-09
**research_run:** first pass 2026-12-08 (single researcher; one run, no second tool's result to compare)
<!-- zipper 2026-12-09: accepted as design -- base-game tables here, add-on tables in `items/abilities_dlc.md`, same row format so a planner reads both; split by owner, not by topic. Do not merge. -->

Complete base-game tables for a later character planner: SPECIAL, skills, traits, regular perks, companion perks, challenge perks, implants and unarmed moves. Rows are structured for reading by a tool. DLC perks and traits are in `items/abilities_dlc.md`. Requirement shorthand: ST / PE / EN / CH / IN / AG / LK are base SPECIAL values (Strength, Perception, Endurance, Charisma, Intelligence, Agility, Luck).

## Character rules (level, picks, points)

- Level cap is 30 in the base game; each of the four story DLCs raises it by 5 (50 with all four).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_SPECIAL, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skills 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- A regular perk is chosen at every even level starting at level 2, so there are 15 picks at the base cap. Only regular perks are chosen at level-up; companion, challenge, special and implant perks are earned.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]
- Skill points per level are 10 + Intelligence/2 (with an odd Intelligence the extra point lands on even levels).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skills, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_SPECIAL 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Starting SPECIAL is 5 in each stat plus 5 free points (40 total); each stat is 1 to 10 and the total must be exactly 40. Three skills are tagged at creation (+15 each).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_SPECIAL, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skills 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Base-stat changes that count for perk requirements and skill points: clinic implants, the Intense Training perk, the Four Eyes trait (-1 Perception) and the Small Frame trait (+1 Agility).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_SPECIAL 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Each skill starts at 2 + 2 x (governing stat) + ceil(Luck/2); Luck gives every skill ceil(Luck/2) (Luck 7 is +4 to each skill).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skills 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- The source lists the Lonesome Road DLC among the things that change base stats, and the Old World Blues Auto-Doc can re-assign traits once; both are in `items/abilities_dlc.md`.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_SPECIAL 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:community-wiki]

## SPECIAL attributes: effect at each value

Formulas as printed by the source: carry weight = STR x 10 + 150; melee damage bonus = STR x 0.5; action points = AGI x 3 + 65; hit points at level 1 = 95 + END x 20 + level x 5; poison resistance % = END x 5 - 5; radiation resistance % = END x 2 - 2; companion nerve % = CHA x 5; critical chance % = LCK; skill points per level = 10 + INT/2. The row values below are arithmetic from those formulas, not copied numbers: check them against the in-game Pip-Boy. Perception has no derived stat of its own; it feeds Energy Weapons, Explosives and Lockpick and perk requirements.

| Value | Carry weight | Melee bonus | AP | HP at level 1 | Poison res % | Rad res % | Companion nerve % | Crit % | Skill pts/level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 160 | 0.5 | 68 | 120 | 0 | 0 | 5 | 1 | 10.5 |
| 2 | 170 | 1 | 71 | 140 | 5 | 2 | 10 | 2 | 11 |
| 3 | 180 | 1.5 | 74 | 160 | 10 | 4 | 15 | 3 | 11.5 |
| 4 | 190 | 2 | 77 | 180 | 15 | 6 | 20 | 4 | 12 |
| 5 | 200 | 2.5 | 80 | 200 | 20 | 8 | 25 | 5 | 12.5 |
| 6 | 210 | 3 | 83 | 220 | 25 | 10 | 30 | 6 | 13 |
| 7 | 220 | 3.5 | 86 | 240 | 30 | 12 | 35 | 7 | 13.5 |
| 8 | 230 | 4 | 89 | 260 | 35 | 14 | 40 | 8 | 14 |
| 9 | 240 | 4.5 | 92 | 280 | 40 | 16 | 45 | 9 | 14.5 |
| 10 | 250 | 5 | 95 | 300 | 45 | 18 | 50 | 10 | 15 |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_SPECIAL 2026-12-08 · capture: derived · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_

Rank names at each value (the in-game label for each stat level):

| Value | Strength | Perception | Endurance | Charisma | Intelligence | Agility | Luck |
|---|---|---|---|---|---|---|---|
| 1 | Wet Noodle | Deaf Bat | Basically Dead | Misanthrope | Sub-Brick | Walking Disaster | 13 Pitch-Black Cats |
| 2 | Beached Jellyfish | Senile Mole | Crumbly | Old Hermit | Vegetable | Accident Prone | Broken Gypsy Mirror |
| 3 | Doughy Baby | Squinting Newt | Do Not Bend | Creepy Undertaker | Cretin | Oaf | Sickly Albatross |
| 4 | Lightweight | Unsuspecting Trout | Handle With Care | Peevish Librarian | Knuckle Head | Butterfingers | Spilled Salt |
| 5 | Average Joe | Wary Trout | Stain-Resistant | Substitute Teacher | Knowledgeable | Under Control | Coin Flip |
| 6 | Barrel Chested | Alert Coyote | Hardy | Cheery Salesman | Gifted | Catlike | Stacked Deck |
| 7 | Beach Bully | Big-Eyed Tiger | Tough-as-nails | Diplomat | Smartypants | Knife Thrower | Lucky 7 |
| 8 | Circus Strongman | Monocled Falcon | Flame Retardant | Movie Star | Know-It-All | Knife Catcher | Leprechaun's Foot |
| 9 | Doomsday Pecs | Sniper Hawk | Bullet Proof | Casanova | Genius | Acrobatic Marvel | 21 Leaf Clover |
| 10 | Hercules' Bigger Cousin | Eagle with Telescope | Unstoppable | Cult Leader | Omniscient | Walks on Water | Two-Headed Coin Flip |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_SPECIAL 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

- Other derived stats: reload speed factor is 10/(AGI+5); unarmed damage is (Unarmed skill/20) + 0.5; the implant limit is base Endurance minus any Endurance implant; Damage Resistance is a percentage applied before Damage Threshold, which is subtracted from damage.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_SPECIAL 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

## Skills (13)

Stat-to-skill spread: Strength governs 1 skill, Intelligence 3, Perception 3, Agility 2, Charisma 2, Endurance 2; Luck affects every skill. Weapon damage = base x (100 + skill)/200, so skill 0 does half damage and skill 100 does full damage. A skill magazine gives +10 (+20 with the Comprehension perk) for 1 minute; a skill book gives a permanent +3 (+4 with Comprehension).

| Skill | Governing stat | Governs | Magazine | Book |
|---|---|---|---|---|
| Barter | CHA | trading, better quest rewards | Salesman Weekly | Tales of a Junktown Jerky Vendor |
| Energy Weapons | PE | energy weapons (damage and requirement) | Future Weapons Today | Nikola Tesla and You |
| Explosives | PE | explosives, disarming mines, crafting explosives | Patriot's Cookbook | Duck and Cover! |
| Guns | AG | all conventional firearms (Small Guns and Big Guns merged) | Milsurp Review | Guns and Bullets |
| Lockpick | PE | picking locks | Locksmith's Reader | Tumblers Today |
| Medicine | IN | medical tools, drugs, Doctor's Bag crafting | Today's Physician | D.C. Journal of Internal Medicine |
| Melee Weapons | ST | melee weapons including throwing spears | Taeles of Chivalrie | Grognak the Barbarian |
| Repair | IN | repair, crafting items and ammunition | Fixin' Things | Dean's Electronics |
| Science | IN | hacking terminals, recycling energy ammo, crafting chems, dialogue checks | Programmer's Digest | Big Book of Science |
| Sneak | AG | staying undetected and stealing | La Fantoma! | Chinese Army: Special Ops Training Manual |
| Speech | CH | persuasion, quest rewards, talking out of combat | Meeting People | Lying, Congressional Style |
| Survival | EN | cooking, poisons, natural equipment, food potency | Lad's Life | The Wasteland Survival Guide |
| Unarmed | EN | unarmed fighting (adds to damage; does not scale like other weapon skills) | Boxing Times | Pugilism Illustrated |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skills, https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_magazines 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

- True Police Stories is a 14th magazine: it gives Critical Chance +5% (+10% with Comprehension).
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_skill_magazines 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

## Traits (base game; choose 0 to 2 at creation)

> **Cross-system dependency** -- see `dependencies.md` DEP-001.

> **Cross-system dependency** -- see `dependencies.md` DEP-013.

| Trait | Benefit | Drawback |
|---|---|---|
| Built to Destroy | +3% critical hit chance | weapon condition decays 15% faster |
| Fast Shot | guns and energy weapons 20% quicker, AP cost 20% lower | 20% less accurate |
| Four Eyes | +2 PE while wearing glasses (the bonus does not count for perk requirements) | -1 PE permanently (counts against perk requirements); needs PE 2 or more |
| Good Natured | Speech, Medicine, Repair, Science, Barter +5 | Energy Weapons, Explosives, Guns, Melee, Unarmed -5 |
| Heavy Handed | melee and unarmed +20% damage | -60% critical damage with melee and unarmed |
| Kamikaze | +10 Action Points | -2 Damage Threshold, -15% Damage Resistance |
| Loose Cannon | thrown weapon attack speed +30% | thrown range -25% |
| Small Frame | +1 Agility | +25% limb damage |
| Trigger Discipline | guns and energy weapons 20% more accurate | 20% slower, AP cost 20% higher |
| Wild Wasteland | adds "wacky" content and special encounters | removes access to some "sane" content |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_traits 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

- Four Eyes' -1 Perception is subtracted from base Perception and counts against perk requirements, while the +2 from glasses does not, so the trait can lock the player out of Sniper and Better Criticals.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_traits 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]
- Fast Shot and Trigger Discipline together multiply to 0.8 x 1.2 = 0.96 on accuracy and speed (a 4% net loss). This is the guide's arithmetic from the two listed modifiers.
_source: model analysis 2026-12-08 · capture: derived · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_
- Traits are fixed after creation unless the Old World Blues Auto-Doc (DLC) re-assigns them once; the Fallout wiki traits page says the Skilled trait (DLC) stacks its +5 if re-picked, but no add-on source confirms it (see `items/abilities_dlc.md`). The six Old World Blues traits, with their effects, are in `items/abilities_dlc.md`.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_traits 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: dlc:old-world-blues_ [Single source -- verify · class:community-wiki]

## Regular perks (base game)

88 regular perks are listed for the base game (the Action Boy / Action Girl pair counts once). Both wiki sources agree on name, level and requirements for every row in the first table; rows where they disagree are in the "Perks with a source disagreement" table. A row with Ranks above 1 stacks. Perks that name specific creature groups are in a separate table below (tagged for enemy information).

| Perk | Lvl | Requirements | Ranks | Effect |
|---|---|---|---|---|
| Friend of the Night | 2 | PE 6, Sneak 30 | 1 | low-light vision |
| Heave, Ho! | 2 | ST 5, Explosives 30 | 1 | +50% thrown weapon velocity and range |
| Hunter | 2 | Survival 30 | 1 | +75% critical damage against animals and mutated animals |
| Intense Training | 2 | none | 10 | +1 to one SPECIAL stat per rank |
| Rapid Reload | 2 | AG 5, Guns 30 | 1 | reloads 25% faster |
| Retention | 2 | IN 5 | 1 | skill magazines last 3 minutes |
| Swift Learner | 2 | IN 4 | 3 | +10% XP per rank |
| Cannibal | 4 | none | 1 | eat human corpses while sneaking to regain HP; costs Karma |
| Educated | 4 | IN 4 | 1 | +2 skill points per level gained after taking it |
| Entomologist | 4 | IN 4, Survival 45 | 1 | +50% damage against mutated insects |
| Rad Child | 4 | Survival 70 | 1 | regenerate 2 HP/s per 200 rads |
| Run 'n Gun | 4 | Guns 45 or Energy Weapons 45 | 1 | halves one-handed ranged spread while moving |
| Travel Light | 4 | Survival 45 | 1 | +10% run speed in light or no armor |
| Bloody Mess | 6 | none | 1 | +5% damage, gorier deaths |
| Demolition Expert | 6 | Explosives 50 | 3 | +20% explosive damage per rank |
| Ferocious Loyalty | 6 | CH 6 | 1 | companions get +50 DR when you drop below 50% HP |
| Fortune Finder | 6 | LK 5 | 1 | more caps in stockpiles |
| Gunslinger | 6 | none | 1 | +25% VATS accuracy with one-handed weapons |
| Hand Loader | 6 | Repair 70 | 1 | twice as likely to recover cases and hulls; all hand-load recipes unlocked |
| Shotgun Surgeon | 6 | Guns 45 | 1 | shotguns ignore 10 extra DT |
| The Professional | 6 | Sneak 70 | 1 | +20% sneak-attack critical damage with revolvers, pistols and SMGs |
| Toughness | 6 | EN 5 | 2 | +3 DT per rank |
| Vigilant Recycler | 6 | Science 70 | 1 | twice as likely to recover energy ammo; better recycling recipes |
| Commando | 8 | none | 1 | +25% VATS accuracy with two-handed weapons |
| Cowboy | 8 | Guns 45, Melee 45 | 1 | +25% damage with dynamite, hatchets, knives, revolvers and lever-action guns |
| Pack Rat | 8 | IN 5, Barter 70 | 1 | items of 2 lb or less weigh half |
| Quick Draw | 8 | AG 5 | 1 | equip and holster 50% faster |
| Rad Resistance | 8 | EN 5, Survival 40 | 1 | +25% radiation resistance |
| Scrounger | 8 | LK 5 | 1 | more ammo in stockpiles |
| Stonewall | 8 | ST 6, EN 6 | 1 | +5 DT against melee and unarmed; cannot be knocked down |
| Strong Back | 8 | ST 5, EN 5 | 1 | +50 carry weight |
| Super Slam! | 8 | ST 6, Melee 45 | 1 | knockdown chance 15% unarmed or one-handed, 30% two-handed |
| Terrifying Presence | 8 | Speech 70 | 1 | intimidate in dialogue; the foe flees for 5 s |
| Here and Now | 10 | none | 1 | instant extra level |
| Animal Friend | 10 | CH 6, Survival 45 | 2 | rank 1 animals are neutral; rank 2 they assist |
| Finesse | 10 | none | 1 | +5% critical chance |
| Math Wrath | 10 | Science 70 | 1 | -10% AP costs |
| Miss Fortune | 10 | LK 6 | 1 | 10% VATS chance she incapacitates a target |
| Mister Sandman | 10 | Sneak 60 | 1 | instantly kill sleepers, bonus XP |
| Mysterious Stranger | 10 | LK 6 | 1 | 10% VATS chance he finishes the target |
| Nerd Rage! | 10 | IN 5, Science 50 | 1 | at 20% HP or less: +15 DT and ST 10 |
| Night Person | 10 | none | 1 | +2 IN and +2 PE from 6 PM to 6 AM |
| Plasma Spaz | 10 | Energy Weapons 70 | 1 | -20% AP on plasma weapons |
| Fast Metabolism | 12 | none | 1 | +20% HP from stimpaks |
| Hit the Deck | 12 | Explosives 70 | 1 | +25 DT against explosives |
| Life Giver | 12 | EN 6 | 1 | +30 HP |
| Long Haul | 12 | EN 6, Barter 70 | 1 | fast travel while over-encumbered |
| Piercing Strike | 12 | Unarmed 70 | 1 | unarmed and melee ignore 15 DT |
| Pyromaniac | 12 | Explosives 60 | 1 | +50% fire damage |
| Robotics Expert | 12 | Science 50 | 1 | +25% damage against robots; sneak-deactivate robots |
| Silent Running | 12 | AG 6, Sneak 50 | 1 | running does not break sneaking |
| Sniper | 12 | PE 6, AG 6 | 1 | +25% VATS head hit chance |
| Splash Damage | 12 | Explosives 70 | 1 | +25% area of effect |
| Unstoppable Force | 12 | ST 7, Melee 90 | 1 | x4 damage through blocks |
| Adamantium Skeleton | 14 | none | 1 | -50% limb damage taken |
| Center of Mass | 14 | Guns 70 | 1 | +15% VATS torso damage |
| Chemist | 14 | Medicine 60 | 1 | chems (and Hardcore stimpaks) last twice as long |
| Jury Rigging | 14 | Repair 90 | 1 | repair any item with a similar item |
| Light Step | 14 | PE 6, AG 6 | 1 | floor traps and mines do not trigger |
| Action Boy / Action Girl | 16 | AG 6 | 2 | +15 AP per rank |
| Better Criticals | 16 | PE 6, LK 6 | 1 | +50% critical damage |
| Chem Resistant | 16 | Medicine 60 | 1 | half as likely to get addicted |
| Meltdown | 16 | Energy Weapons 90 | 1 | energy kills emit a harmful corona |
| Tag! | 16 | none | 1 | 4th tag skill, +15 |
| Weapon Handling | 16 | ST below 10 | 1 | weapon strength requirements 2 lower |
| Computer Whiz | 18 | IN 7, Science 70 | 1 | one extra hack attempt |
| Concentrated Fire | 18 | Energy Weapons 60, Guns 60 | 1 | +5% VATS accuracy per repeated body-part attack |
| Infiltrator | 18 | PE 7, Lockpick 70 | 1 | one more attempt on a broken lock |
| Explorer | 20 | none | 1 | all locations marked on the map |
| Grim Reaper's Sprint | 20 | none | 1 | a VATS kill restores 20 AP |
| Ninja | 20 | Melee 80, Sneak 80 | 1 | critical chance x1.15 (not a flat +15); +25% melee and unarmed sneak-critical damage |
| Solar Powered | 20 | EN 7 | 1 | +2 ST and +1 HP/s outdoors from 6 AM to 6 PM |
| Nuka Chemist | 22 | Science 90 | 1 | special Nuka-Cola recipes |
| Spray and Pray | 22 | none | 1 | -75% damage to companions |
| Nerves of Steel | 26 | AG 7 | 1 | 20% faster AP regeneration |
| Rad Absorption | 28 | EN 7 | 1 | -1 rad every 20 s |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

Perks that name specific creature groups (the fact itself is an enemy-type reference):

| Perk | Lvl | Requirements | Ranks | Effect |
|---|---|---|---|---|
| Ghastly Scavenger | 12 | Cannibal | 1 | eat super mutant and feral ghoul corpses |
| Living Anatomy | 8 | Medicine 70 | 1 | shows target HP and DT; +5% damage against humans and non-feral ghouls |
| Purifier | 14 | none | 1 | +50% melee and unarmed damage against centaurs, night stalkers, spore plants and carriers, deathclaws and super mutants |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

A third source (a 2010 Russian guide) adds feral ghouls to Purifier and was written before the patches; the entry above follows the two English wikis.
_source: https://shazoo.ru/2010/10/16/2712/fallout-new-vegas-gajd-po-perkam 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Single source -- verify · class:editorial-non-en] [translated from: Russian]

### Perks with a source disagreement

Where the Fallout wiki ("Nukapedia") and StrategyWiki differ on a detail, both values are kept.

| Perk | Lvl | Ranks | Detail in dispute |
|---|---|---|---|
| Black Widow (female) / Lady Killer (male) | 2 | 1 | +10% damage against the opposite sex and special dialogue; StrategyWiki cross-assigns the pair, the Fallout wiki pairing is used here |
| Cherchez La Femme (female) / Confirmed Bachelor (male) | 2 | 1 | +10% damage against the same sex and special dialogue; same cross-assignment issue |
| Comprehension | 4 | 1 | requires IN 4; the Fallout wiki says +1 point per skill book and double for magazines; StrategyWiki says double for both |
| Lead Belly | 6 | 1 | -50% radiation from food and water; the Fallout wiki requires EN 5 or Survival 40, StrategyWiki requires EN 5 |
| Slayer | 24 | 1 | +30% melee and unarmed speed; the Fallout wiki requires AG 7 and Unarmed 90, StrategyWiki requires ST 7, AG 7 and Unarmed 90 |
| Paralyzing Palm | 18 | 1 | requires Unarmed 70; paralyses for 30 s with a VATS unarmed attack (the Fallout wiki) or on a 30% chance (StrategyWiki) |
| Laser Commander | 22 | 1 | requires Energy Weapons 90; +15% damage and +10% critical chance with lasers (the Fallout wiki); the Russian guide prints +15 |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: low · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Contradicted across sources -- see notes]

The Comprehension disagreement is logged in `limitations.md`. Machine Head's third rank cannot be reached (a game glitch), per both wikis.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

Perks that add attack damage apply after the target's Damage Threshold, per the Fallout wiki.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Single source -- verify · class:community-wiki]

## Companion perks (earned while the companion follows you; waiting companions count)

> **Cross-system dependency** -- see `dependencies.md` SEQ-002.

> **Cross-system dependency** -- see `dependencies.md` SEQ-003.

> **Cross-system dependency** -- see `dependencies.md` SEQ-004.

> **Cross-system dependency** -- see `dependencies.md` SEQ-005.

> **Cross-system dependency** -- see `dependencies.md` DEP-011.

Each of the eight base companions grants one perk the first time they travel with you. The recruitment place for each is given. Quest-variant perks, which depend on a companion's personal quest outcome, are in the next table at a higher spoiler tier.

| Companion | Recruited at | Perk | Effect |
|---|---|---|---|
| Arcade Gannon | Old Mormon Fort | Better Healing | +20% healing from consumables |
| ED-E | Primm | Enhanced Sensors | detect enemies far away; cloaked targets selectable in VATS |
| Raul Tejada | Black Mountain | Regular Maintenance | weapon and armor decay 50% slower |
| Veronica Santangelo | 188 Trading Post | Scribe Assistant | at-will workbench through dialogue |
| Rex | The King's School of Impersonation (Freeside) | Search and Mark | highlights chems, firearms and ammo while aiming |
| Craig Boone | Novac | Spotter | highlights hostile targets while aiming |
| Lily Bowen | Jacobstown | Stealth Girl | double Stealth Boy duration, +10% sneak-critical damage |
| Cass | Mojave Outpost | Whiskey Rose | no alcohol penalties; whiskey and tequila raise DT (+2 whiskey, +3 tequila per StrategyWiki) |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: arcade-gannon, ed-e, raul-tejada, veronica-santangelo, rex, craig-boone, lily-bowen, cass · entity-status: party_ [Single source -- verify · class:community-wiki]
> see npcs/arcade-gannon.md for full summary
> see npcs/ed-e.md for full summary
> see npcs/raul-tejada.md for full summary
> see npcs/veronica-santangelo.md for full summary
> see npcs/rex.md for full summary
> see npcs/craig-boone.md for full summary
> see npcs/lily-bowen.md for full summary
> see npcs/cass.md for full summary

The recruitment places come from StrategyWiki only; the perks themselves are confirmed by both wikis.

Companion perks that depend on a quest outcome (names a quest and its result):

| Companion | Quest and outcome | Perk | Effect |
|---|---|---|---|
| Raul Tejada | Old School Ghoul ends with Raul retiring | Full Maintenance | weapon and armor decay 75% slower |
| Raul Tejada | Old School Ghoul ends with Raul staying active | Old Vaquero | Raul +33% fire rate with revolvers and lever-action guns |
| Veronica Santangelo | I Could Make You Care: she stays with the Brotherhood of Steel | Bonds of Steel | +4 DT |
| Veronica Santangelo | I Could Make You Care: she leaves the Brotherhood of Steel | Causeless Rebel | +30% unarmed attack rate |
| Rex | Nothin' But a Hound Dog: Rex gets Rey's, Lupa's or Violetta's brain | Faithful Protector / Blood of the Legion / Unshakeable Tracker | +25 damage / +10 DT / +50% speed |
| Cass | Heartache by the Number: NCR evidence | Calm Heart | +50 HP |
| Cass | Heartache by the Number: killing Alice McLafferty and Gloria Van Graff | Hand of Vengeance | +15% gun damage |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · entity: raul-tejada, veronica-santangelo, rex, cass · entity-status: party_ [Single source -- verify · class:community-wiki]
> see npcs/raul-tejada.md for full summary
> see npcs/veronica-santangelo.md for full summary
> see npcs/rex.md for full summary
> see npcs/cass.md for full summary

## Challenge perks (earned by doing the thing)

> **Cross-system dependency** -- see `dependencies.md` DEP-010.

> **Cross-system dependency** -- see `dependencies.md` DEP-018.

| Perk | How it is earned | Effect |
|---|---|---|
| Animal Control | tied to mutated animals (kill count and bonus not captured) | not captured |
| Bug Stomper | tied to mutated insects (kill count and bonus not captured) | not captured |
| Camel of the Mojave | drink 100 water items | +15% benefit from water |
| Day Tripper | use 25 addictive chems | +33% chem duration |
| Dine and Dash | eat 25 corpses with Cannibal | bonus not captured |
| Fast Times | use Turbo 20 times | +50% Turbo duration |
| Free Radical | use 20 RadAway | +10 rads removed per RadAway |
| Friendly Help | 15 Mysterious Stranger or Miss Fortune visits | those perks trigger twice as often |
| Lord Death | kill 200 / 700 / 1000 enemies | +1% / +2% / +4% damage |
| Machine Head | kill 50 / 100 robots (the third rank is unreachable) | bonus not captured |
| Melee Hacker | 125 melee kills and 10,000 damage with one- or two-handed melee | +5% / +10% attack speed |
| Set Lasers for Fun | 16,000 pistol-grip and 25,000 rifle-grip energy damage | +2% / +4% critical chance |
| Tough Guy | be crippled 50 times | -20% limb damage |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 0 · puzzle-tier: 0 · category: mainline · spoiler: none_ [Confirmed: 2 sources, 1 language]

| Perk | How it is earned | Effect |
|---|---|---|
| Abominable | kill 50 / 100 / 150 abominations | +3% / +6% / +10% damage against them |
| Mutant Massacrer | tied to super mutants (kill count and bonus not captured) | not captured |
| Beautiful Beatdown | finish the quest A Fistful of Hollars and deal 10,000 unarmed damage | -10% unarmed AP cost |
| Power Armor Training | finish Eyesight to the Blind, Tend to Your Business or For Auld Lang Syne | wear all power armor |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression_ [Confirmed: 2 sources, 1 language]

| Perk | How it is earned | Effect |
|---|---|---|
| Meat of Champions | cannibalize Mr. House, Caesar, the King and Aaron Kimball | +1 LK / ST / CH / IN for 60 s per corpse |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 3 · puzzle-tier: 3 · category: mainline · spoiler: story · entity: mr-house, caesar · entity-status: unspecified_ [Confirmed: 2 sources, 1 language]
> see npcs/mr-house.md for full summary
> see npcs/caesar.md for full summary

## Implant perks (New Vegas medical clinic, Doctor Usanagi)

> **Cross-system dependency** -- see `dependencies.md` DEP-012.

| Implant | Effect | Price (caps) |
|---|---|---|
| Strength, Perception, Endurance, Charisma, Intelligence, Agility, Luck implants | +1 to that stat each | 4,000 each |
| NEMEAN sub-dermal armor | +4 DT | 8,000 |
| PHOENIX monocyte breeder | regenerate 1 HP per 10 s | 12,000 |

The implant limit is the player's base Endurance, minus the Endurance implant itself.
_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: high · enemy-tier: 1 · puzzle-tier: 1 · category: mainline · spoiler: progression · entity: doctor-usanagi · entity-status: neutral_ [Confirmed: 2 sources, 1 language]
> see npcs/doctor-usanagi.md for full summary

## Unarmed special moves

> **Cross-system dependency** -- see `dependencies.md` DEP-019.

| Move | How it is unlocked |
|---|---|
| Khan Trick | complete all the Great Khan drug runs (StrategyWiki names the Aba Daba Honeymoon runs) |
| Legion Assault | talk to Lucius with Unarmed 50 and Caesar's Legion reputation Neutral or better (StrategyWiki says "positive") |
| Ranger Takedown | talk to Ranger Andy with Speech 30, or finish the unmarked quest involving Andy and Charlie |
| Scribe Counter | put Formal wear or White Glove Society attire into Veronica's inventory |

_source: https://fallout.fandom.com/wiki/Fallout:_New_Vegas_perks, https://strategywiki.org/wiki/Fallout:_New_Vegas/Perks 2026-12-08 · capture: browser_fetch · confidence: medium · enemy-tier: 1 · puzzle-tier: 1 · category: easter-egg · spoiler: progression_ [Confirmed: 2 sources, 1 language]

## Not yet covered

The perks and traits of the four story add-ons are in `items/abilities_dlc.md` (Gun Runners' Arsenal's one perk is a name only). The StrategyWiki traits page was not read.
