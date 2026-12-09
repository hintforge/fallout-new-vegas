#!/usr/bin/env python3
"""build_character_planner.py -- rebuild artifacts/character_planner.html from the guide's corpus.

    python extract_tools/build_character_planner.py             # writes artifacts/character_planner.html
    python extract_tools/build_character_planner.py --report    # also prints counts and the parse report
    python extract_tools/build_character_planner.py --check     # builds in memory, writes nothing

How it works
------------
1. corpus_blocks.py parses items/abilities.md and items/abilities_dlc.md into claim blocks (the paragraph
   or table above a `_source:` line) with their tags.
2. The extractors below read the character rules, the SPECIAL formulas and table, the 13 skills, the traits
   and the perk tables. Every number the page uses is read out of a corpus line by a regex; each rule or
   table that matches nothing (or an unexpected count) raises BuildError and the build stops. Each datum
   carries its file:line so the page can point back to it.
3. Requirement text ("PE 6, Sneak 30", "Guns 45 or Energy Weapons 45", "ST below 10", "Cannibal") is parsed
   into clauses. Text this parser does not understand is kept as written and shown on the page as
   "requirement as written"; the parse report lists every such perk.
4. The data is written into extract_tools/character_planner_template.html at the DATA marker.

Gear is not read: the weapon and armour tables are not clean data yet.
Standard library only.
"""

import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import corpus_blocks as cb  # noqa: E402

TEMPLATE = os.path.join(HERE, "character_planner_template.html")
OUT = os.path.join(GUIDE, "artifacts", "character_planner.html")

ABIL = "items/abilities.md"
DLC = "items/abilities_dlc.md"
TIERS = "warning_tiers.md"

# spoiler words in the corpus, lowest to highest (the same ladder the map's config uses)
RANK = {"none": 0, "progression": 1, "late-game": 2, "story": 3}
DEFAULT_SHOW_RANK = 1  # the page shows rank <= 1 (progression) by default; the toggle shows the rest

# Names the guide's own map config folds as late-game or story names (extract_tools/collectible_map.json,
# "spoilers"), reduced to the ones that can appear in the ability tables. A row naming one is held behind the
# late-game toggle even when its tag is lower. Companion names are NOT in this list (brief: companions at corpus tier).
LATE_NAMES = r"\b(Caesar|Legate|Lanius|Ulysses|Elijah|Joshua Graham|Burned Man|Sierra Madre|Big MT|Kimball|Mr\. House|Lonesome Road|Hopeville|Divide)\b"

STAT_WORD = {"STR": "ST", "PER": "PE", "END": "EN", "CHA": "CH", "INT": "IN", "AGI": "AG", "AGL": "AG", "LCK": "LK", "LUC": "LK"}
SKILL_ALIAS = {"Melee": "Melee Weapons"}
NUMWORD = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}

DLC_KEY = {"Dead Money": "dead-money", "Honest Hearts": "honest-hearts", "Old World Blues": "old-world-blues",
           "Lonesome Road": "lonesome-road", "Gun Runners' Arsenal": "gun-runners-arsenal"}


# Places the guide is silent, where the page makes a stated choice (model analysis -- 2026-12-09). Shown on the page
# under "Choices the planner made". `addon` keeps a line hidden until that add-on is switched on.
ASSUMPTIONS = [
    dict(text="Skill values stop at 100. The guide gives no skill maximum; 100 is where its weapon damage formula reaches full strength."),
    dict(text="Stat values stop at 10, where the guide's per-value table stops. It does not say whether traits, implants or Intense Training can push a stat higher."),
    dict(text="No skill points are given at level 1. The guide's rule is points per level; starting skills come from the starting formula."),
    dict(text="Inside one level, the planner counts that level's skill points before its perk pick. The guide does not give the order."),
    dict(text="A stat change from a perk counts from the next level; an implant counts from the level you give. The guide says these changes count but not from when."),
    dict(text="A trait's skill change counts toward perk skill requirements. The guide only says this for the Four Eyes and Small Frame stat changes."),
    dict(text="The guide gives each perk one level. A perk with several ranks can be taken again at any later pick."),
    dict(text="Traits whose effect depends on place, time, health or carried weight are listed but not applied to any number."),
    dict(text="The extra level from Here and Now is not worked into the plan."),
    dict(text="The implant limit uses the Endurance you chose at creation."),
    dict(text="Karma conditions on a perk are not checked.", addon="lonesome-road"),
]


class BuildError(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise BuildError(msg)


# ---------------------------------------------------------------------------------------------
# corpus access
# ---------------------------------------------------------------------------------------------
_blocks = {}
_raw = {}


def blocks(rel):
    if rel not in _blocks:
        _blocks[rel] = cb.parse_file(os.path.join(GUIDE, rel), rel)
    return _blocks[rel]


def raw(rel):
    if rel not in _raw:
        with open(os.path.join(GUIDE, rel), "r", encoding="utf-8") as fh:
            _raw[rel] = fh.read().split("\n")
    return _raw[rel]


def tags_after(rel, lineno):
    """Tags of the first `_source:` line at or below lineno (1-based) that comes before the next heading."""
    ls = raw(rel)
    for i in range(lineno - 1, len(ls)):
        if ls[i].startswith("#") and i > lineno - 1:
            break
        if ls[i].startswith("_source:"):
            m = cb.SRC_RE.match(ls[i].strip())
            need(m, "%s:%d: unreadable _source line" % (rel, i + 1))
            return cb.parse_tags(m.group("tags")), i + 1
    raise BuildError("%s:%d: no _source line below" % (rel, lineno))


def grab_line(rel, h2, pattern):
    """Find the one raw line under heading h2 (regex) matching pattern. Returns dict(file, line, text, m, tags)."""
    ls = raw(rel)
    hit = None
    cur = ""
    for i, l in enumerate(ls):
        hm = cb.HEADING_RE.match(l)
        if hm and hm.group(1) == "##":
            cur = hm.group(2)
        if re.search(h2, cur):
            m = re.search(pattern, l)
            if m:
                need(hit is None, "%s: pattern matched twice under %r: %r" % (rel, h2, pattern))
                hit = dict(file=rel, line=i + 1, text=l, m=m)
    need(hit is not None, "%s: no line under %r matches %r (the corpus moved?)" % (rel, h2, pattern))
    hit["tags"], hit["src_line"] = tags_after(rel, hit["line"])
    return hit


def find_table(rel, h2, header_start, nth=0):
    """Return (block, header, rows) for the nth table under heading h2 whose header starts with header_start."""
    # raw scan: a table may sit above a sentence that carries the _source line (the implant table does),
    # so tables are found by their own lines and take the tags of the first _source line below them
    ls = raw(rel)
    found = []
    cur = ""
    i = 0
    while i < len(ls):
        hm = cb.HEADING_RE.match(ls[i])
        if hm and hm.group(1) == "##":
            cur = hm.group(2)
        if ls[i].startswith("|") and i + 1 < len(ls) and cb.is_sep(ls[i + 1]):
            j = i + 2
            while j < len(ls) and ls[j].startswith("|"):
                j += 1
            header = [h.lower() for h in cb.split_row(ls[i])]
            if re.search(h2, cur) and header[:len(header_start)] == header_start:
                rows = [(k + 1, cb.split_row(ls[k])) for k in range(i + 2, j)]
                tags, _ = tags_after(rel, j)
                found.append((dict(file=rel, line=i + 1, tags=tags), header, rows))
            i = j
            continue
        i += 1
    need(len(found) > nth, "%s: table %r under %r not found (corpus moved?)" % (rel, header_start, h2))
    return found[nth]


def plain(s):
    return s.replace("`", "").replace("**", "").strip()


def cite(rel, line):
    return "%s:%d" % (rel, line)


def rank_of(tag):
    """(rank, dlc key or None) from a spoiler / tier word."""
    if tag in RANK:
        return RANK[tag], None
    if tag.startswith("dlc:"):
        key = tag[4:]
        need(key in DLC_KEY.values() or key in ("unspecified", "item-packs"), "unknown add-on tag %r" % tag)
        return 1, key
    raise BuildError("unknown spoiler word %r" % tag)


# ---------------------------------------------------------------------------------------------
# character rules
# ---------------------------------------------------------------------------------------------
def read_rules():
    r = {}
    cap = grab_line(ABIL, r"^Character rules", r"Level cap is (\d+) in the base game; each of the four story DLCs raises it by (\d+) \((\d+) with all four\)")
    base, step, full = (int(x) for x in cap["m"].groups())
    need(base + 4 * step == full, "level cap arithmetic: %d + 4 x %d != %d" % (base, step, full))
    dcap = grab_line(DLC, r"^Level cap", r"Dead Money to (\d+), Honest Hearts to (\d+), Old World Blues to (\d+), Lonesome Road to (\d+)")
    dlc_caps = [int(x) for x in dcap["m"].groups()]
    need(dlc_caps == [base + step * k for k in (1, 2, 3, 4)], "per-add-on caps %r disagree with base %d + %d each" % (dlc_caps, base, step))
    r["cap"] = dict(base=base, step=step, full=full, per_dlc=dict(zip(["dead-money", "honest-hearts", "old-world-blues", "lonesome-road"], dlc_caps)),
                    cite=cite(ABIL, cap["line"]), cite_dlc=cite(DLC, dcap["line"]), tags=cap["tags"].get("confidence", ""))
    # add-ons that change no cap
    ncap = grab_line(DLC, r"^Level cap", r"Gun Runners' Arsenal changes no cap, and neither does Courier's Stash")
    r["cap"]["no_cap"] = ["gun-runners-arsenal", "item-packs"]
    r["cap"]["cite_nocap"] = cite(DLC, ncap["line"])

    pk = grab_line(ABIL, r"^Character rules", r"A regular perk is chosen at every even level starting at level (\d+), so there are (\d+) picks at the base cap")
    first, picks = int(pk["m"].group(1)), int(pk["m"].group(2))
    need(first == 2 and len([l for l in range(first, base + 1, 2)]) == picks, "perk-pick rule: even levels from %d to %d is not %d picks" % (first, base, picks))
    r["perk"] = dict(first=first, every=2, base_picks=picks, cite=cite(ABIL, pk["line"]))
    hyp = grab_line(DLC, r"^Level cap", r"the number of perk picks per level changes with any add-on")
    r["perk"]["addon_note"] = plain(hyp["text"].lstrip("- "))
    r["perk"]["addon_cite"] = cite(DLC, hyp["line"])
    # the hypothesis label sits after the _source line
    need("Hypothesis" in raw(DLC)[hyp["src_line"] - 1], "the add-on perk-pick line is no longer labelled Hypothesis")

    sp = grab_line(ABIL, r"^Character rules", r"Skill points per level are (\d+) \+ Intelligence/(\d+) \(with an odd Intelligence the extra point lands on even levels\)")
    r["skillpts"] = dict(base=int(sp["m"].group(1)), div=int(sp["m"].group(2)), cite=cite(ABIL, sp["line"]))
    need(r["skillpts"]["div"] == 2, "skill points per level: the planner's odd/even rule expects Intelligence/2")

    st = grab_line(ABIL, r"^Character rules", r"Starting SPECIAL is (\d+) in each stat plus (\d+) free points \((\d+) total\); each stat is (\d+) to (\d+) and the total must be exactly (\d+)\. (\w+) skills are tagged at creation \(\+(\d+) each\)")
    g = st["m"].groups()
    each, free, total, lo, hi, total2 = (int(x) for x in g[:6])
    need(total == total2 == each * 7 + free, "SPECIAL total arithmetic: 7 x %d + %d != %d" % (each, free, total))
    need(g[6].lower() in NUMWORD, "tag count word %r" % g[6])
    r["special"] = dict(each=each, free=free, total=total, lo=lo, hi=hi, tags=NUMWORD[g[6].lower()], tag_bonus=int(g[7]), cite=cite(ABIL, st["line"]))

    sk = grab_line(ABIL, r"^Character rules", r"Each skill starts at (\d+) \+ (\d+) x \(governing stat\) \+ ceil\(Luck/(\d+)\)")
    r["skillstart"] = dict(const=int(sk["m"].group(1)), mul=int(sk["m"].group(2)), luck_div=int(sk["m"].group(3)), cite=cite(ABIL, sk["line"]))
    need(r["skillstart"]["luck_div"] == 2, "skill start: planner expects ceil(Luck/2)")

    bs = grab_line(ABIL, r"^Character rules", r"Base-stat changes that count for perk requirements and skill points: (.*)\.$")
    r["basestat"] = dict(text=plain(bs["text"].lstrip("- ")), cite=cite(ABIL, bs["line"]))

    # player's current warning settings (not used to gate rows here; carried so the page can state them)
    hits = [(i + 1, re.search(r"\*\*Enemies: Tier (\d)\*\*", l)) for i, l in enumerate(raw(TIERS))]
    hits = [(i, m) for i, m in hits if m]
    need(len(hits) == 1, "%s: the player's Enemies setting line not found" % TIERS)
    r["enemy_tier_setting"] = dict(tier=int(hits[0][1].group(1)), cite=cite(TIERS, hits[0][0]))
    return r


# ---------------------------------------------------------------------------------------------
# SPECIAL
# ---------------------------------------------------------------------------------------------
def parse_linear(expr):
    """'STR x 10 + 150' -> {'stat':'ST','mul':10.0,'level':0,'const':150}. Handles 'INT/2', 'level x 5', bare 'LCK'."""
    out = {"stat": None, "mul": 0.0, "level": 0.0, "const": 0.0}
    for sign, term in re.findall(r"([+-]?)\s*([^+-]+)", expr.strip()):
        term = term.strip()
        sgn = -1.0 if sign == "-" else 1.0
        if re.fullmatch(r"\d+(\.\d+)?", term):
            out["const"] += sgn * float(term)
            continue
        m = re.fullmatch(r"(level)\s*x\s*(\d+(?:\.\d+)?)", term)
        if m:
            out["level"] += sgn * float(m.group(2))
            continue
        m = re.fullmatch(r"([A-Z]{3})(?:\s*x\s*(\d+(?:\.\d+)?)|\s*/\s*(\d+(?:\.\d+)?))?", term)
        need(m and m.group(1) in STAT_WORD, "formula term not understood: %r in %r" % (term, expr))
        stat = STAT_WORD[m.group(1)]
        need(out["stat"] in (None, stat), "formula has two stats: %r" % expr)
        out["stat"] = stat
        out["mul"] += sgn * (float(m.group(2)) if m.group(2) else (1.0 / float(m.group(3)) if m.group(3) else 1.0))
    return out


def read_special():
    f = grab_line(ABIL, r"^SPECIAL attributes", r"^Formulas as printed by the source: (.*?)\. The row values below")
    formulas = {}
    for part in f["m"].group(1).split("; "):
        m = re.fullmatch(r"(.+?) = (.+)", part.strip())
        need(m, "formula not understood: %r" % part)
        formulas[m.group(1).strip()] = parse_linear(m.group(2))
    need(len(formulas) == 9, "expected 9 printed formulas, got %d" % len(formulas))

    b, header, rows = find_table(ABIL, r"^SPECIAL attributes", ["value", "carry weight"], 0)
    need(len(rows) == 10, "SPECIAL effect table: %d rows, expected 10" % len(rows))
    colmap = {  # table column -> printed formula name
        "carry weight": "carry weight", "melee bonus": "melee damage bonus", "ap": "action points",
        "hp at level 1": "hit points at level 1", "poison res %": "poison resistance %", "rad res %": "radiation resistance %",
        "companion nerve %": "companion nerve %", "crit %": "critical chance %", "skill pts/level": "skill points per level",
    }
    need(set(colmap) <= set(header), "SPECIAL effect table header changed: %r" % header)
    table = []
    for ln, cells in rows:
        table.append({h: float(c) for h, c in zip(header, cells)})
    # the table must be the formula evaluated at each value (level 1 for HP); a mismatch stops the build
    items = []
    for col, fname in colmap.items():
        fm = formulas[fname]
        need(fm["stat"], "formula %r names no stat" % fname)
        for row in table:
            v = int(row["value"])
            calc = fm["const"] + fm["mul"] * v + fm["level"] * 1
            need(abs(calc - row[col]) < 1e-9, "table %s at value %d is %s but formula %r gives %s" % (col, v, row[col], fname, calc))
        items.append(dict(key=col, label=fname, stat=fm["stat"], mul=fm["mul"], const=fm["const"], level=fm["level"]))
    # ranks
    rb, rh, rrows = find_table(ABIL, r"^SPECIAL attributes", ["value", "strength"], 0)
    names = [plain(h).title() for h in rh[1:]]
    need(len(names) == 7 and len(rrows) == 10, "rank-name table shape changed")
    ranks = {}
    for k, nm in enumerate(names):
        ranks[nm] = [cells[k + 1] for _, cells in rrows]
    # stat codes and names from the shorthand line
    need(any("Requirement shorthand: ST / PE / EN / CH / IN / AG / LK" in l for l in raw(ABIL)), "requirement shorthand line changed")
    codes = ["ST", "PE", "EN", "CH", "IN", "AG", "LK"]
    stats = [dict(code=c, name=n) for c, n in zip(codes, names)]
    pe = re.search(r"Perception has no derived stat of its own; ([^.]*)\.", f["text"])
    need(pe, "the Perception note in the formulas line changed")
    return dict(stats=stats, derived=items, formulas_cite=cite(ABIL, f["line"]),
                pe_note="Perception has no derived stat of its own; " + pe.group(1) + ".", table_cite=cite(ABIL, b["line"]),
                ranks=ranks, ranks_cite=cite(ABIL, rb["line"]), table_rows=table, other_derived=None)


# ---------------------------------------------------------------------------------------------
# skills and traits
# ---------------------------------------------------------------------------------------------
def read_skills(stat_names):
    b, header, rows = find_table(ABIL, r"^Skills \(\d+\)", ["skill", "governing stat"], 0)
    need(len(rows) == 13, "skills table: %d rows, expected 13" % len(rows))
    out = []
    for ln, c in rows:
        code = STAT_WORD.get(c[1], c[1])  # the skills table writes CHA; every other code is already two letters
        need(code in STAT_CODES, "skill %s: stat code %r" % (c[0], c[1]))
        out.append(dict(name=c[0], stat=code, governs=plain(c[2]), cite=cite(ABIL, ln)))
    return out


def read_traits(skill_names):
    traits = []
    b, header, rows = find_table(ABIL, r"^Traits \(base game", ["trait", "benefit", "drawback"], 0)
    need(len(rows) == 10, "base traits: %d rows, expected 10" % len(rows))
    for ln, c in rows:
        traits.append(dict(name=c[0], benefit=plain(c[1]), drawback=plain(c[2]), dlc=None, rank=RANK[b["tags"]["spoiler"]], cite=cite(ABIL, ln)))
    db, dh, drows = find_table(DLC, r"^Traits \(Old World Blues", ["trait", "dlc", "benefit", "drawback"], 0)
    need(len(drows) == 6, "add-on traits: %d rows, expected 6" % len(drows))
    for ln, c in drows:
        row = dict(zip(dh, c))
        rk, key = rank_of(row["tier"])
        traits.append(dict(name=row["trait"], benefit=plain(row["benefit"]), drawback=plain(row["drawback"]), dlc=DLC_KEY[row["dlc"]], rank=rk, cite=cite(DLC, ln)))
    by = {t["name"]: t for t in traits}

    def sk(names_text):
        out = []
        for n in re.split(r",\s*", names_text):
            n = SKILL_ALIAS.get(n.strip(), n.strip())
            need(n in skill_names, "trait skill name %r is not one of the 13 skills" % n)
            out.append(n)
        return out

    # numeric effects: each is read out of the row's own text; no match stops the build
    def eff(name, field, pattern):
        need(name in by, "trait %r missing" % name)
        m = re.search(pattern, by[name][field])
        need(m, "trait %s %s no longer matches %r: %r" % (name, field, pattern, by[name][field]))
        return m

    by["Four Eyes"]["stat"] = {"PE": -int(eff("Four Eyes", "drawback", r"-(\d+) PE permanently").group(1))}
    by["Four Eyes"]["needs"] = {"PE": int(eff("Four Eyes", "drawback", r"needs PE (\d+) or more").group(1))}
    by["Small Frame"]["stat"] = {"AG": int(eff("Small Frame", "benefit", r"\+(\d+) Agility").group(1))}
    m = eff("Good Natured", "benefit", r"^(.*) \+(\d+)$")
    m2 = eff("Good Natured", "drawback", r"^(.*) -(\d+)$")
    by["Good Natured"]["skills"] = {**{s: int(m.group(2)) for s in sk(m.group(1))}, **{s: -int(m2.group(2)) for s in sk(m2.group(1))}}
    by["Skilled"]["skillsAll"] = int(eff("Skilled", "benefit", r"\+(\d+) to every skill").group(1))
    by["Kamikaze"]["ap"] = int(eff("Kamikaze", "benefit", r"\+(\d+) Action Points").group(1))
    by["Hoarder"]["carry"] = int(eff("Hoarder", "benefit", r"\+(\d+) lb carry weight").group(1))
    by["Built to Destroy"]["crit"] = int(eff("Built to Destroy", "benefit", r"\+(\d+)% critical hit chance").group(1))
    by["Logan's Loophole"]["capLock"] = int(eff("Logan's Loophole", "drawback", r"level cap is locked at (\d+)").group(1))
    # conditional traits (applied by nothing: the effect depends on place, time or carried weight)
    for n in ("Claustrophobia", "Early Bird", "Hot Blooded"):
        need(n in by, n)
        by[n]["conditional"] = True
    by["Hoarder"]["conditional_note"] = True
    return traits


# ---------------------------------------------------------------------------------------------
# requirements
# ---------------------------------------------------------------------------------------------
STAT_CODES = ("ST", "PE", "EN", "CH", "IN", "AG", "LK")


def parse_req(text, skill_names, perk_names):
    """Return (parsed, ok). parsed = {'clauses': [[atom, ...], ...]} (AND of ORs) or {'asis': text}."""
    t = plain(text)
    if t.lower() == "none":
        return {"clauses": []}, True
    clauses = []
    for part in re.split(r",\s*|\s+and\s+", t):
        part = part.strip()
        if not part:
            return {"asis": t}, False
        atoms = []
        for a in re.split(r"\s+or\s+", part):
            a = a.strip()
            m = re.fullmatch(r"(ST|PE|EN|CH|IN|AG|LK) (\d+)", a)
            if m:
                atoms.append({"k": "stat", "s": m.group(1), "n": int(m.group(2))})
                continue
            m = re.fullmatch(r"(ST|PE|EN|CH|IN|AG|LK) below (\d+)", a)
            if m:
                atoms.append({"k": "statlt", "s": m.group(1), "n": int(m.group(2))})
                continue
            m = re.fullmatch(r"([A-Za-z ]+?) (\d+)", a)
            if m:
                nm = SKILL_ALIAS.get(m.group(1), m.group(1))
                if nm in skill_names:
                    atoms.append({"k": "skill", "s": nm, "n": int(m.group(2))})
                    continue
            if a in perk_names:
                atoms.append({"k": "perk", "s": a})
                continue
            return {"asis": t}, False
        clauses.append(atoms)
    return {"clauses": clauses}, True


# ---------------------------------------------------------------------------------------------
# perks
# ---------------------------------------------------------------------------------------------
def read_regular_perks(skill_names):
    perks = []

    def base_rows(h2, header, nth, label):
        b, hd, rows = find_table(ABIL, h2, header, nth)
        rk, _ = rank_of(b["tags"]["spoiler"])
        for ln, c in rows:
            d = dict(zip(hd, c))
            perks.append(dict(name=d["perk"], lvl=int(d["lvl"]), req_text=plain(d["requirements"]), ranks=int(d["ranks"]),
                              effect=plain(d["effect"]), dlc=None, rank=rk, cite=cite(ABIL, ln), group=label,
                              enemy_tier=int(b["tags"].get("enemy-tier", "0"))))
        return len(rows)

    n1 = base_rows(r"^Regular perks \(base game\)", ["perk", "lvl", "requirements", "ranks", "effect"], 0, "regular")
    n2 = base_rows(r"^Regular perks \(base game\)", ["perk", "lvl", "requirements", "ranks", "effect"], 1, "creature")
    need((n1, n2) == (len(perks) - n2, 3), "base perk tables: %d + %d rows" % (n1, n2))
    # disagreement table
    b, hd, rows = find_table(ABIL, r"^Perks with a source disagreement|^Regular perks \(base game\)", ["perk", "lvl", "ranks", "detail in dispute"], 0)
    n3 = len(rows)
    need(n3 == 7, "disagreement table: %d rows, expected 7" % n3)
    for ln, c in rows:
        d = dict(zip(hd, c))
        text = plain(d["detail in dispute"])
        alts = re.findall(r"(the Fallout wiki|StrategyWiki) requires (.*?)(?=, (?:the Fallout wiki|StrategyWiki) requires|$)", text)
        row = dict(name=d["perk"], lvl=int(d["lvl"]), ranks=int(d["ranks"]), effect=text, dlc=None, rank=0, cite=cite(ABIL, ln), group="disputed",
                   enemy_tier=0)
        if len(alts) >= 2:
            row["alts"] = [a[1] for a in alts]
            row["req_text"] = " / ".join("%s: %s" % (a[0].replace("the ", "", 1), a[1]) for a in alts)
        else:
            m = re.search(r"requires ([^;\[]+?)(?:;|$)", text)
            if m:
                row["req_text"] = m.group(1).strip()
            else:
                row["req_text"] = None  # the corpus states no requirement for this row
        perks.append(row)
    # DLC regular perks
    db, dh, drows = find_table(DLC, r"^Regular perks \(chosen at level-up\)", ["perk", "dlc", "lvl", "requirements", "ranks", "effect"], 0)
    for ln, c in drows:
        d = dict(zip(dh, c))
        rk, key = rank_of(d["tier"])
        perks.append(dict(name=d["perk"], lvl=int(d["lvl"]), req_text=plain(d["requirements"]), ranks=int(d["ranks"]), effect=plain(d["effect"]),
                          dlc=DLC_KEY[d["dlc"]], rank=rk, cite=cite(DLC, ln), group="addon", enemy_tier=0))
    eb, eh, erows = find_table(DLC, r"^Regular perks \(chosen at level-up\)|^Regular perks with a source disagreement|^Regular perks", ["perk", "dlc", "lvl", "requirements", "effect (both values)"], 0)
    for ln, c in erows:
        d = dict(zip(eh, c))
        rk, key = rank_of(d["tier"])
        perks.append(dict(name=d["perk"], lvl=int(d["lvl"]), req_text=plain(d["requirements"]), ranks=1, effect=plain(d["effect (both values)"]),
                          dlc=DLC_KEY[d["dlc"]], rank=rk, cite=cite(DLC, ln), group="addon-disputed", enemy_tier=0))
    counts = dict(base_main=n1, base_creature=n2, base_disputed=n3, addon=len(drows), addon_disputed=len(erows))

    perk_names = {p["name"] for p in perks}
    unparsed = []
    for p in perks:
        if p["req_text"] is None:
            p["req"] = {"none_stated": True}
            unparsed.append((p["name"], "no requirement stated in the corpus row"))
            continue
        if "alts" in p:
            alts = []
            ok_all = True
            for a in p["alts"]:
                pr, ok = parse_req(a, skill_names, perk_names)
                alts.append(pr)
                ok_all &= ok
            p["req"] = {"alts": alts}
            if not ok_all:
                unparsed.append((p["name"], p["req_text"]))
            continue
        pr, ok = parse_req(p["req_text"], skill_names, perk_names)
        p["req"] = pr
        if not ok:
            unparsed.append((p["name"], p["req_text"]))
    # perks with a choice or a rule the engine applies; each is matched against its own effect text
    by = {p["name"]: p for p in perks}

    def tag(name, pattern, key, number=False):
        need(name in by, "perk %r missing" % name)
        m = re.search(pattern, by[name]["effect"])
        need(m, "perk %s effect no longer matches %r: %r" % (name, pattern, by[name]["effect"]))
        by[name][key] = int(m.group(1)) if number else True

    tag("Intense Training", r"^\+1 to one SPECIAL stat per rank$", "chooseStat")
    tag("Tag!", r"4th tag skill, \+(\d+)", "chooseTag", True)
    tag("Educated", r"\+(\d+) skill points per level gained after taking it", "extraSkillPts", True)
    tag("Here and Now", r"instant extra level", "extraLevel")
    return perks, counts, unparsed


def read_earned(skill_names):
    out = dict(companion=[], challenge=[], implants=[], addon_companion=[], addon_special=[], addon_implants=[], mad_bomber=None)
    # base companion perks
    b, hd, rows = find_table(ABIL, r"^Companion perks", ["companion", "recruited at", "perk", "effect"], 0)
    rk, _ = rank_of(b["tags"]["spoiler"])
    need(len(rows) == 8, "companion perks: %d rows, expected 8" % len(rows))
    for ln, c in rows:
        out["companion"].append(dict(companion=c[0], at=c[1], name=c[2], effect=plain(c[3]), rank=rk, cite=cite(ABIL, ln)))
    qb, qh, qrows = find_table(ABIL, r"^Companion perks", ["companion", "quest and outcome", "perk", "effect"], 0)
    qrk, _ = rank_of(qb["tags"]["spoiler"])
    need(qrk >= 2 and len(qrows) == 7, "quest-variant companion perks: rank %d, %d rows" % (qrk, len(qrows)))
    for ln, c in qrows:
        out["companion"].append(dict(companion=c[0], at=c[1], name=c[2], effect=plain(c[3]), rank=qrk, cite=cite(ABIL, ln), quest=True))
    # challenge perks (three tables, three tiers)
    ntab = 0
    for k in range(3):
        cbk, ch, crows = find_table(ABIL, r"^Challenge perks", ["perk", "how it is earned", "effect"], k)
        crk, _ = rank_of(cbk["tags"]["spoiler"])
        for ln, c in crows:
            out["challenge"].append(dict(name=c[0], how=plain(c[1]), effect=plain(c[2]), rank=crk, cite=cite(ABIL, ln)))
        ntab += 1
    need(len(out["challenge"]) == 13 + 4 + 1, "challenge perks: %d rows, expected 18" % len(out["challenge"]))
    # implants
    ib, ih, irows = find_table(ABIL, r"^Implant perks", ["implant", "effect", "price (caps)"], 0)
    irk, _ = rank_of(ib["tags"]["spoiler"])
    need(len(irows) == 3, "implant rows: %d, expected 3" % len(irows))
    first = irows[0]
    m = re.fullmatch(r"(.*) implants", first[1][0])
    need(m, "implant stat row changed: %r" % first[1][0])
    names = [n.strip() for n in m.group(1).split(",")]
    need(len(names) == 7, "stat implants: %d names" % len(names))
    price = int(re.match(r"([\d,]+) each", first[1][2]).group(1).replace(",", ""))
    codes = ["ST", "PE", "EN", "CH", "IN", "AG", "LK"]
    for code, nm in zip(codes, names):
        out["implants"].append(dict(name=nm + " implant", stat=code, effect="+1 " + nm, price=price, rank=irk, cite=cite(ABIL, first[0])))
    for ln, c in irows[1:]:
        out["implants"].append(dict(name=c[0], stat=None, effect=plain(c[1]), price=int(c[2].replace(",", "")), rank=irk, cite=cite(ABIL, ln)))
    lim = grab_line(ABIL, r"^Implant perks", r"The implant limit is the player's base Endurance, minus the Endurance implant itself")
    out["implant_limit"] = dict(text=plain(lim["text"]), cite=cite(ABIL, lim["line"]))
    # add-on companion, special, implants
    cb_, ch_, crow_ = find_table(DLC, r"^Companion perks", ["perk", "dlc", "earned with", "effect"], 0)
    for ln, c in crow_:
        d = dict(zip(ch_, c))
        rk, _ = rank_of(d["tier"])
        out["addon_companion"].append(dict(name=d["perk"], dlc=DLC_KEY[d["dlc"]], who=plain(d["earned with"]), effect=plain(d["effect"]), rank=rk, cite=cite(DLC, ln)))
    sb, sh_, srows = find_table(DLC, r"^Special and challenge perks", ["perk", "dlc", "how it is earned", "effect", "ranks"], 0)
    for ln, c in srows:
        d = dict(zip(sh_, c))
        rk, _ = rank_of(d["tier"])
        out["addon_special"].append(dict(name=d["perk"], dlc=DLC_KEY[d["dlc"]], how=plain(d["how it is earned"]), effect=plain(d["effect"]), rank=rk, cite=cite(DLC, ln)))
    s2b, s2h, s2rows = find_table(DLC, r"^Special and challenge perks", ["perk", "dlc", "how it is earned", "effect", "form id"], 0)
    for ln, c in s2rows:
        d = dict(zip(s2h, c))
        rk, _ = rank_of(d["tier"])
        out["addon_special"].append(dict(name=d["perk"], dlc=DLC_KEY[d["dlc"]], how=plain(d["how it is earned"]), effect=plain(d["effect"]), rank=rk, cite=cite(DLC, ln)))
    ob, oh, orows = find_table(DLC, r"^Implant perks", ["implant", "dlc", "cost (caps)", "effect"], 0)
    for ln, c in orows:
        d = dict(zip(oh, c))
        rk, _ = rank_of(d["tier"])
        out["addon_implants"].append(dict(name=d["implant"], dlc=DLC_KEY[d["dlc"]], price=int(d["cost (caps)"].replace(",", "")), effect=plain(d["effect"]), rank=rk, cite=cite(DLC, ln)))
    ai = grab_line(DLC, r"^Implant perks", r"These four can be bought regardless of the base game's Doctor Usanagi implant limit")
    out["addon_implants_note"] = plain(ai["text"].lstrip("- ")).replace(" (see `items/abilities.md`, implant perks)", "")
    mb = grab_line(DLC, r"^Gun Runners' Arsenal and Courier's Stash", r"Gun Runners' Arsenal adds one perk, (Mad Bomber)\. Only its name is held")
    out["mad_bomber"] = dict(name=mb["m"].group(1), cite=cite(DLC, mb["line"]))
    return out


def read_notes():
    """Corpus statements the page quotes as conflicts or open points."""
    notes = []
    for rel, h2, pat, key in [
        ("limitations.md", r".*", r"^- Skilled trait: `items/abilities.md` states that it stacks.*", "skilled_stack"),
        ("limitations.md", r".*", r"^- Comprehension perk: .*", "comprehension"),
        ("limitations.md", r".*", r"^- Lead Belly requirements: .*", "leadbelly_slayer"),
    ]:
        ls = raw(rel)
        hits = [(i + 1, l) for i, l in enumerate(ls) if re.search(pat, l)]
        need(len(hits) == 1, "%s: note %r matched %d times" % (rel, key, len(hits)))
        notes.append(dict(key=key, text=plain(hits[0][1].lstrip("- ")), cite=cite(rel, hits[0][0]),
                          addon="old-world-blues" if key == "skilled_stack" else None))
    return notes


# ---------------------------------------------------------------------------------------------
def build_data():
    rules = read_rules()
    special = read_special()
    skills = read_skills([s["name"] for s in special["stats"]])
    skill_names = [s["name"] for s in skills]
    traits = read_traits(skill_names)
    perks, counts, unparsed = read_regular_perks(skill_names)
    earned = read_earned(skill_names)
    data = dict(rules=rules, special=special, skills=skills, traits=traits, perks=perks, earned=earned,
                notes=read_notes(), assumptions=ASSUMPTIONS, lateNames=LATE_NAMES, defaultShowRank=DEFAULT_SHOW_RANK,
                dlcNames={v: k for k, v in DLC_KEY.items()})
    # a perk named as a prerequisite must exist as a perk row
    names = {p["name"] for p in perks}
    for p in perks:
        for cl in (p.get("req") or {}).get("clauses", []):
            for a in cl:
                if a["k"] == "perk":
                    need(a["s"] in names, "%s needs perk %s which is not in the tables" % (p["name"], a["s"]))
    return data, counts, unparsed


def render(data):
    with open(TEMPLATE, "r", encoding="utf-8") as fh:
        html = fh.read()
    need("/*DATA*/null" in html, "template has no /*DATA*/null marker")
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return html.replace("/*DATA*/null", blob, 1)


def main():
    report = "--report" in sys.argv
    check = "--check" in sys.argv
    try:
        data, counts, unparsed = build_data()
        html = render(data)
    except BuildError as e:
        print("BUILD STOPPED: %s" % e)
        return 1
    if not check:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(html)
    npk = len(data["perks"])
    print("character planner: %d perks (%s), %d traits, %d skills, %d unparsed requirements -> %s" % (
        npk, ", ".join("%s %d" % kv for kv in counts.items()), len(data["traits"]), len(data["skills"]), len(unparsed),
        "(not written)" if check else os.path.relpath(OUT, GUIDE)))
    if report:
        print("requirements kept as written / not stated:")
        for n, t in unparsed:
            print("  %-28s %s" % (n, t))
    return 0


if __name__ == "__main__":
    sys.exit(main())
