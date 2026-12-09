"""Build the collectible map's catalog and positions from the guide's own corpus and the srt4rulez marker file.

    python extract_tools/build_fnv_map_data.py            # from the guide folder; rewrites the two files below
    python extract_tools/build_fnv_map_data.py --check    # print the counts and the unmatched list, write nothing

Writes  extract_tools/collectible_catalog.json   one entry per item (catalog_schema.md "Catalog entry")
        extract_tools/map_positions.json         {"positions": {id: {x, y, approx}}} in picture pixels

Inputs (read only):
  items/collectibles.md   skill-book rows, snow-globe rows (base and add-on), skill-magazine rows
  items/weapons.md        unique-weapon rows (every table headed "Weapon (type)")
  items/armor.md          unique-armour rows (the table headed "Armor | Where and how | tier")
  extract_tools/raw/markers.json   the srt4rulez marker file (lat/lng in a 1024 x 1024 frame). NOT SHIPPED with the guide:
      it is src/Data/markers.json in github.com/srt4rulez/fallout-new-vegas-interactive-map at commit
      a03584e881579eec8b65802955da413da22768b9 (MIT licence, see THIRD_PARTY_NOTICES.md). Save a copy there, or point the
      FNV_MARKERS environment variable at it, to rebuild. The built outputs above ship, so the map works without it.

Tier of an item: the row's own `tier` cell when the table has one and it is filled, else the `spoiler:` value on the
`_source:` line that follows the table. Positions: a book or globe row is matched to a marker by its lat/lng pair
(the corpus copied them from that file) and then checked against the marker's skill code or title; the picture is
1024 x 1024 px and `lat` is measured up from the bottom, so x = lng and y = 1024 - lat. An item with no marker, and
every add-on item, gets no position (the config's `no_position` rules give the reason). The page's spoiler rules
(config `spoilers` and `groups`) read the `tier`, `dlc` and `where` fields written here.

Item ids are `<kind>:<slug>` and never reused; codes (letter + `number`) follow the order rows appear in the corpus,
so a guide fixes the corpus order before the player starts marking. Standard library only.
"""
import json
import os
import re
import sys
from pathlib import Path

GUIDE = Path(__file__).resolve().parent.parent
MARKERS = Path(os.environ.get("FNV_MARKERS") or GUIDE / "extract_tools" / "raw" / "markers.json")
SIZE = 1024

DLC_NAMES = {
    "dead-money": "Dead Money",
    "honest-hearts": "Honest Hearts",
    "old-world-blues": "Old World Blues",
    "lonesome-road": "Lonesome Road",
    "gun-runners-arsenal": "Gun Runners' Arsenal",
}
DLC_TEXT = {  # an add-on named inside a row's own text ("an Old World Blues item")
    "Old World Blues": "old-world-blues", "Honest Hearts": "honest-hearts", "Lonesome Road": "lonesome-road",
    "Dead Money": "dead-money", "Gun Runners' Arsenal": "gun-runners-arsenal",
}
SKILL_CODE = {  # srt4rulez skill-book subType -> the corpus row's "(skill)"
    "bbos": "Science", "casotm": "Sneak", "dcjoim": "Medicine", "de": "Repair", "dac": "Explosives",
    "gtb": "Melee Weapons", "gab": "Guns", "lcs": "Speech", "ntay": "Energy Weapons", "pi": "Unarmed",
    "toajjv": "Barter", "tt": "Lockpick", "wsg": "Survival",
}
SMALL = {"and", "of", "the", "in", "at", "a", "on"}
UPPER = {"afb": "AFB", "ncr": "NCR", "hq": "HQ", "bos": "BoS"}


def slug(s):
    s = re.sub(r"\([^)]*\)", " ", s)
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def read(rel):
    return (GUIDE / rel).read_text(encoding="utf-8").splitlines()


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def tables(lines):
    """Yield (header cells, [row cells], block spoiler) for every markdown table. The block spoiler is the `spoiler:`
    value on the first `_source:` line after the table ('' when there is none within a few lines)."""
    i, n = 0, len(lines)
    while i < n:
        if lines[i].startswith("|") and i + 1 < n and re.match(r"^\|[\s:|-]+\|?\s*$", lines[i + 1]):
            head = cells(lines[i])
            j = i + 2
            rows = []
            while j < n and lines[j].startswith("|"):
                rows.append(cells(lines[j]))
                j += 1
            spoiler = ""
            for k in range(j, min(j + 5, n)):
                if lines[k].startswith("_source:"):
                    m = re.search(r"spoiler:\s*([a-z0-9:\-]+)", lines[k])
                    spoiler = m.group(1) if m else ""
                    break
                if lines[k].startswith(("|", "#")):
                    break
            yield head, rows, spoiler
            i = j
        else:
            i += 1


def row_tier(row, head, block):
    if "tier" in head:
        v = row[head.index("tier")].strip() if head.index("tier") < len(row) else ""
        if v:
            return v
    return block or "none"


def dlc_of(tier, text):
    if tier.startswith("dlc:") and tier[4:] in DLC_NAMES:
        return tier[4:]
    m = re.search(r"\ban? (%s) item\b" % "|".join(re.escape(k) for k in DLC_TEXT), text)
    return DLC_TEXT[m.group(1)] if m else ""


def entry(eid, category, name, where, tier, number, **extra):
    e = dict(id=eid, category=category, name=name, where=where, tier=tier, dlc="", dlc_name="", number=number)
    d = dlc_of(tier, name + " " + where)
    if d:
        e["dlc"], e["dlc_name"] = d, DLC_NAMES[d]
    e.update(extra)
    return e


def place(zone):
    """'hoover-dam.offices' -> 'Hoover Dam, offices'; 'camp-mccarran' -> 'Camp McCarran'-style title case."""
    out = []
    for n, part in enumerate(zone.split(".")):
        words = part.replace("-", " ").split()
        if n:   # a sub-place (after the dot) stays lower case
            out.append(" ".join(UPPER.get(w, w) for w in words))
            continue
        w2 = []
        for k, w in enumerate(words):
            w2.append(UPPER.get(w, w if (w in SMALL and k) else w[:1].upper() + w[1:]))
        out.append(" ".join(w2))
    return ", ".join(out)


def split_top(text):
    """Split on ';' outside parentheses."""
    parts, depth, cur = [], 0, ""
    for ch in text:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        if ch == ";" and depth == 0:
            parts.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur.strip())
    return [p for p in parts if p]


def main():
    check = "--check" in sys.argv
    if not MARKERS.exists():
        print("The srt4rulez marker file is not shipped with this guide: %s not found.\n"
              "Get src/Data/markers.json from github.com/srt4rulez/fallout-new-vegas-interactive-map "
              "(commit a03584e881579eec8b65802955da413da22768b9), save it there or set FNV_MARKERS to its path." % MARKERS)
        return 1
    markers = json.load(open(MARKERS, encoding="utf-8"))

    def find(lat, lng, kind):
        """Markers of a type within 0.02 of the corpus row's lat/lng (the corpus rounded to two decimals)."""
        return [m for m in markers if m["type"] == kind and abs(m["lat"] - lat) <= 0.02 and abs(m["lng"] - lng) <= 0.02]

    entries, positions, report = [], {}, {"unmatched": [], "used": set(), "mag_no_container": 0, "mismatch": []}
    counters = {}

    def nxt(cat):
        counters[cat] = counters.get(cat, 0) + 1
        return counters[cat]

    # ---- skill books and snow globes (items/collectibles.md) -------------------------------------------------------
    col = read("items/collectibles.md")
    books, globes = [], []
    for head, rows, block in tables(col):
        if head[0] == "id" and "lat" in head and head[1].startswith("Book"):
            for r in rows:
                books.append((r, head, block))
        elif head[0] == "id" and head[1] == "Globe":
            for r in rows:
                globes.append((r, head, block))
    # globes: base rows carry lat/lng, add-on rows carry a tier cell and no coordinates
    for r, head, block in globes:
        d = dict(zip(head, r))
        tier = row_tier(r, head, block)
        eid = "globe:" + d["id"]
        name = d["Globe"] + " snow globe"
        where = "%s: %s" % (name, d["Container and access"])
        if d.get("Reward"):
            where += " Reward: %s." % d["Reward"]
        e = entry(eid, "Snow globe", name, where, tier, nxt("Snow globe"))
        if "lat" in d:
            hit = find(float(d["lat"]), float(d["lng"]), "snow_globe")
            if hit and not e["dlc"]:
                m = hit[0]
                report["used"].add(m["id"])
                e["marker"], e["source_url"] = m["id"], m.get("url", "")
                positions[eid] = dict(x=round(m["lng"], 2), y=round(SIZE - m["lat"], 2), approx=False)
            else:
                report["unmatched"].append(eid)
        else:
            report["unmatched"].append(eid)
        entries.append(e)
    for r, head, block in books:
        d = dict(zip(head, r))
        tier = row_tier(r, head, block)
        eid = "book:" + d["id"]
        name = d[head[1]]
        where = "%s: %s" % (name, d["Location: container and access"])
        e = entry(eid, "Skill book", name, where, tier, nxt("Skill book"))
        hit = find(float(d["lat"]), float(d["lng"]), "skill_book")
        if hit:
            m = hit[0]
            report["used"].add(m["id"])
            skill = re.search(r"\(([^)]+)\)\s*$", name)
            if skill and SKILL_CODE.get(m.get("subType")) != skill.group(1):
                report["mismatch"].append((eid, m["id"]))
            e["marker"], e["source_url"] = m["id"], m.get("url", "")
            if not e["dlc"]:   # add-on items get no dot even when a marker exists
                positions[eid] = dict(x=round(m["lng"], 2), y=round(SIZE - m["lat"], 2), approx=False)
        else:
            report["unmatched"].append(eid)
        entries.append(e)

    # ---- skill magazines (container-level rows only) ---------------------------------------------------------------
    seen = {}
    for head, rows, block in tables(col):
        if head[0] != "Magazine":
            continue
        for r in rows:
            title, loc = r[0], r[1]
            tier = row_tier(r, head, block)
            if ": " not in loc:
                report["mag_no_container"] += 1
                continue
            zone, rest = loc.split(": ", 1)
            for part in split_top(rest):
                base = "mag:%s-%s" % (slug(title), slug(zone))
                seen[base] = seen.get(base, 0) + 1
                eid = base + ("-%d" % seen[base] if seen[base] > 1 else "")
                name = title
                where = "%s: %s, %s." % (title, place(zone), part)
                entries.append(entry(eid, "Skill magazine", name, where, tier, nxt("Skill magazine")))
                report["unmatched"].append(eid)

    # ---- unique weapons (items/weapons.md) -------------------------------------------------------------------------
    seen = {}
    for head, rows, block in tables(read("items/weapons.md")):
        if head[0] != "Weapon (type)":
            continue
        disagree = head[1] == "Sources disagree on"
        for r in rows:
            name = r[0]
            tier = row_tier(r, head, block)
            if disagree:
                where = "%s: sources disagree. %s" % (name, r[1])
            else:
                where = "%s: %s" % (name, r[1])
                note = r[2] if len(r) > 2 else ""
                if note and note.lower() != "none":
                    where += (". " if not where.endswith(".") else " ") + "Note: %s." % note
            base = "weapon:" + slug(name)
            seen[base] = seen.get(base, 0) + 1
            eid = base + ("-%d" % seen[base] if seen[base] > 1 else "")
            entries.append(entry(eid, "Unique weapon", name, where, tier, nxt("Unique weapon")))
            report["unmatched"].append(eid)

    # ---- unique armour (items/armor.md) ----------------------------------------------------------------------------
    seen = {}
    for head, rows, block in tables(read("items/armor.md")):
        if head[:2] != ["Armor", "Where and how"]:
            continue
        for r in rows:
            name = r[0]
            tier = row_tier(r, head, block)
            base = "armor:" + slug(name)
            seen[base] = seen.get(base, 0) + 1
            eid = base + ("-%d" % seen[base] if seen[base] > 1 else "")
            entries.append(entry(eid, "Unique armour", name, "%s: %s" % (name, r[1]), tier, nxt("Unique armour")))
            report["unmatched"].append(eid)
        break   # the first such table only (the stat tables further down are headed differently)

    # ---- checks and output -----------------------------------------------------------------------------------------
    ids = [e["id"] for e in entries]
    assert len(ids) == len(set(ids)), "duplicate ids"
    for e in entries:
        assert re.match(r"^[A-Za-z0-9_-]+:[A-Za-z0-9_-]+$", e["id"]), e["id"]
    unused = [m["id"] for m in markers if m["id"] not in report["used"]]
    per = {}
    for e in entries:
        c = per.setdefault(e["category"], dict(items=0, positioned=0, addon=0))
        c["items"] += 1
        c["positioned"] += e["id"] in positions
        c["addon"] += bool(e["dlc"])
    print("catalog:", len(entries), "entries;", len(positions), "positioned")
    for k, v in per.items():
        print("  %-15s %3d items, %3d positioned, %2d add-on" % (k, v["items"], v["positioned"], v["addon"]))
    print("markers in the source file:", len(markers), "| used:", len(report["used"]), "| not matched to a row:", unused)
    print("book/globe rows with no marker:", [u for u in report["unmatched"] if u.startswith(("book:", "globe:"))])
    print("skill-code mismatches:", report["mismatch"])
    print("magazine rows left out (a place named, no container):", report["mag_no_container"])
    tiers = {}
    for e in entries:
        tiers[e["tier"]] = tiers.get(e["tier"], 0) + 1
    print("tiers:", dict(sorted(tiers.items())))
    if check:
        return 0
    cat = dict(source="items/collectibles.md, items/weapons.md, items/armor.md (guide corpus) + "
                      "src/Data/markers.json of srt4rulez/fallout-new-vegas-interactive-map at commit a03584e (positions); "
                      "built by extract_tools/build_fnv_map_data.py", entries=entries)
    (GUIDE / "extract_tools" / "collectible_catalog.json").write_text(
        json.dumps(cat, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (GUIDE / "extract_tools" / "map_positions.json").write_text(
        json.dumps(dict(frame="picture pixels, 1024 x 1024, origin top-left; x = lng, y = 1024 - lat of the srt4rulez markers",
                        positions=positions), indent=1) + "\n", encoding="utf-8")
    print("wrote extract_tools/collectible_catalog.json and extract_tools/map_positions.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
