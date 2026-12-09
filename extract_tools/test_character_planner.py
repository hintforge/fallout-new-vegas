#!/usr/bin/env python3
"""test_character_planner.py -- checks for the character planner page and its build.

    python extract_tools/test_character_planner.py

Two kinds of check:
  * data checks (Python): the build's data against the corpus, read again here with independent regexes;
  * page checks (headless Chrome): the built artifacts/character_planner.html is opened, a probe script is run
    inside it, and the page's visible text and engine results are read back out of the DOM.
The last line is `RESULT: <n> passed, <m> failed`; exit code 0 only when nothing failed. Chrome or Edge is
needed for the page checks; without one those checks fail loudly rather than skip.
Standard library only.
"""

import html as htmllib
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
GUIDE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build_character_planner as B  # noqa: E402

PAGE = os.path.join(GUIDE, "artifacts", "character_planner.html")
BROWSERS = [r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            "/usr/bin/google-chrome", "/usr/bin/chromium"]

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    print("  [%s] %s%s" % ("PASS" if ok else "FAIL", name, ("  -- " + str(detail)) if (detail and not ok) else ""))


def corpus_lines(rel):
    with open(os.path.join(GUIDE, rel), "r", encoding="utf-8") as fh:
        return fh.read().split("\n")


def section_table_rows(rel, h2_pattern, header_prefix):
    """Independent table reader: data rows of every table under the ## heading whose header starts with header_prefix."""
    out, cur, ls = [], "", corpus_lines(rel)
    i = 0
    while i < len(ls):
        m = re.match(r"^## (.*)$", ls[i])
        if m:
            cur = m.group(1)
        if ls[i].startswith("| " + header_prefix) and re.search(h2_pattern, cur):
            j = i + 2
            while j < len(ls) and ls[j].startswith("|"):
                out.append(ls[j])
                j += 1
            i = j
            continue
        i += 1
    return out


# ---------------------------------------------------------------------------------------------
def data_checks():
    print("data checks")
    data, counts, unparsed = B.build_data()
    perks = data["perks"]
    base = [p for p in perks if p["dlc"] is None]
    addon = [p for p in perks if p["dlc"] is not None]

    # every perk in the corpus base tables appears in the data
    rows = (section_table_rows(B.ABIL, r"^Regular perks \(base game\)", "Perk | Lvl | Requirements")
            + section_table_rows(B.ABIL, r"^Regular perks \(base game\)", "Perk | Lvl | Ranks"))
    names = [r.split("|")[1].strip() for r in rows]
    check("base perk rows in corpus == base perks in data (%d)" % len(names), len(names) == len(base) and sorted(names) == sorted(p["name"] for p in base),
          "%d vs %d" % (len(names), len(base)))
    stated = int(re.search(r"(\d+) regular perks are listed for the base game", "\n".join(corpus_lines(B.ABIL))).group(1))
    pairs = sum(1 for n in names if " / " in n and not n.startswith("Action Boy"))
    check("corpus's stated 88 = rows + the two male/female pairs counted twice (%d + %d)" % (len(names), pairs), stated == len(names) + pairs, "stated %d" % stated)
    arows = (section_table_rows(B.DLC, r"^Regular perks \(chosen at level-up\)", "Perk | DLC | Lvl | Requirements | Ranks")
             + section_table_rows(B.DLC, r"^Regular perks \(chosen at level-up\)", "Perk | DLC | Lvl | Requirements | Effect (both"))
    check("add-on regular perk rows in corpus == add-on perks in data (%d)" % len(arows), len(arows) == len(addon), "%d vs %d" % (len(arows), len(addon)))
    cstat = re.search(r"Counts: (\d+) Dead Money, (\d+) Honest Hearts, (\d+) Old World Blues and (\d+) Lonesome Road regular perks", "\n".join(corpus_lines(B.DLC)))
    check("add-on perk count equals the corpus's own count line", cstat and sum(int(x) for x in cstat.groups()) == len(addon), cstat.groups() if cstat else "no line")
    check("no duplicate perk names", len({p["name"] for p in perks}) == len(perks))

    # requirement parsing covers every perk, or lists those it could not parse
    keys_ok = all(("clauses" in p["req"]) or ("alts" in p["req"]) or p["req"].get("asis") or p["req"].get("none_stated") for p in perks)
    check("every perk has a parsed requirement or an as-written/not-stated marker", keys_ok)
    listed = {n for n, _ in unparsed}
    marked = {p["name"] for p in perks if p["req"].get("asis") or p["req"].get("none_stated") or any(a.get("asis") for a in p["req"].get("alts", []))}
    check("the unparsed list equals the perks marked as written (%d: %s)" % (len(listed), ", ".join(sorted(listed))), listed == marked)
    bad_round = []
    for p in perks:
        if "clauses" in p["req"] and p["req_text"] != "none":
            atoms = sum(len(c) for c in p["req"]["clauses"])
            tokens = len([t for t in re.split(r",\s*|\s+and\s+|\s+or\s+", p["req_text"]) if t.strip()])
            if atoms != tokens:
                bad_round.append(p["name"])
    check("parsed clauses hold exactly the tokens of the requirement text", not bad_round, bad_round)
    check("a perk with no requirement text parses to zero clauses", all(p["req"] == {"clauses": []} for p in perks if p["req_text"] == "none"))

    # formulas and point totals match the corpus rows they cite
    r = data["rules"]
    line = lambda c: corpus_lines(c.split(":")[0])[int(c.split(":")[1]) - 1]
    check("level cap rule cites a line with 30 and 5 and 50", all(x in line(r["cap"]["cite"]) for x in ("30", "raises it by 5", "50 with all four")), line(r["cap"]["cite"]))
    check("per-add-on caps 35/40/45/50 on the cited line", [r["cap"]["per_dlc"][k] for k in ("dead-money", "honest-hearts", "old-world-blues", "lonesome-road")] == [35, 40, 45, 50]
          and "Dead Money to 35" in line(r["cap"]["cite_dlc"]))
    check("perk rule: even levels from 2, 15 picks at cap 30", r["perk"]["first"] == 2 and r["perk"]["base_picks"] == len(range(2, 31, 2)) and "every even level starting at level 2" in line(r["perk"]["cite"]))
    check("skill points per level = 10 + Intelligence/2 (cited line)", (r["skillpts"]["base"], r["skillpts"]["div"]) == (10, 2) and "10 + Intelligence/2" in line(r["skillpts"]["cite"]))
    check("SPECIAL: 7 x 5 + 5 = 40, each 1 to 10, three tags of +15 (cited line)", (r["special"]["each"] * 7 + r["special"]["free"], r["special"]["lo"], r["special"]["hi"], r["special"]["tags"], r["special"]["tag_bonus"]) == (40, 1, 10, 3, 15)
          and "(40 total)" in line(r["special"]["cite"]))
    check("skill start = 2 + 2 x stat + ceil(Luck/2) (cited line)", (r["skillstart"]["const"], r["skillstart"]["mul"], r["skillstart"]["luck_div"]) == (2, 2, 2) and "2 + 2 x (governing stat) + ceil(Luck/2)" in line(r["skillstart"]["cite"]))
    # printed formulas, evaluated independently of the build's parser, against every row of the per-value table
    ftxt = line(data["special"]["formulas_cite"])
    expr = {m.group(1).strip(): m.group(2) for m in re.finditer(r"([a-z0-9 %]+?) =([^;]+?)(?:;|\. The row)", ftxt.split(": ", 1)[1])}
    tbl = {"carry weight": "carry weight", "melee bonus": "melee damage bonus", "ap": "action points", "hp at level 1": "hit points at level 1",
           "poison res %": "poison resistance %", "rad res %": "radiation resistance %", "companion nerve %": "companion nerve %",
           "crit %": "critical chance %", "skill pts/level": "skill points per level"}
    bad = []
    for row in data["special"]["table_rows"]:
        v = int(row["value"])
        for col, fname in tbl.items():
            e = expr[fname]
            e = re.sub(r"STR|END|CHA|INT|AGI|LCK", str(v), e)
            e = e.replace("level", "1").replace(" x ", "*")
            if abs(eval(e) - row[col]) > 1e-9:  # noqa: S307 -- the expression is arithmetic read from the corpus
                bad.append((v, col))
    check("9 printed SPECIAL formulas reproduce every cell of the per-value table (90 cells)", not bad and len(expr) == 9, bad or len(expr))
    check("add-on level raises: cap = 30 + 5 per story add-on", all(v == r["cap"]["base"] + r["cap"]["step"] * (i + 1) for i, v in enumerate(r["cap"]["per_dlc"].values())))
    check("trait numbers come from the trait rows (Four Eyes -1 PE, Small Frame +1 AG, Kamikaze +10 AP)",
          {t["name"]: t for t in data["traits"]}["Four Eyes"]["stat"] == {"PE": -1} and {t["name"]: t for t in data["traits"]}["Small Frame"]["stat"] == {"AG": 1}
          and {t["name"]: t for t in data["traits"]}["Kamikaze"]["ap"] == 10)
    check("loaded counts: 13 skills, 10 base traits + 6 add-on traits, 86 base perk rows, 30 add-on perks",
          len(data["skills"]) == 13 and len([t for t in data["traits"] if not t["dlc"]]) == 10 and len([t for t in data["traits"] if t["dlc"]]) == 6 and len(base) == 86 and len(addon) == 30)
    # a rule or table that matches nothing stops the build
    for label, fn in (("a table that is not in the corpus", lambda: B.find_table(B.ABIL, r"^Traits", ["no such column"], 0)),
                      ("a rule sentence that is not in the corpus", lambda: B.grab_line(B.ABIL, r"^Character rules", r"Level cap is nine thousand")),
                      ("a requirement the parser cannot read stays as written", None)):
        if fn is None:
            pr, ok = B.parse_req("Karma 250 or more", ["Guns"], set())
            check(label, (not ok) and pr == {"asis": "Karma 250 or more"})
            continue
        try:
            fn()
            check("build stops loudly on " + label, False, "no error")
        except B.BuildError:
            check("build stops loudly on " + label, True)
    return data


# ---------------------------------------------------------------------------------------------
PROBE = r"""
(function(){
  var out={};
  try{
    var P=window.PLANNER;
    %s
  }catch(e){out.__error=String(e&&e.stack||e);}
  setTimeout(function(){var pre=document.createElement('pre');pre.id='__probe';pre.textContent=JSON.stringify(out);document.body.appendChild(pre);},400);
})();
"""

TEXT_JS = "function visText(){var t=document.body.innerText;document.querySelectorAll('select option').forEach(function(o){t+='\\n'+o.textContent;});document.querySelectorAll('button,label').forEach(function(o){t+='\\n'+o.textContent;});return t;}"


def find_browser():
    for p in BROWSERS:
        if os.path.exists(p):
            return p
    return None


def run_page(browser, body_js, tmp, tag):
    with open(PAGE, "r", encoding="utf-8") as fh:
        page = fh.read()
    probe = "<script>" + TEXT_JS + (PROBE % body_js) + "</script>"
    page = page.replace("</body>", probe + "</body>")
    path = os.path.join(tmp, "probe_%s.html" % tag)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(page)
    prof = os.path.join(tmp, "profile_" + tag)
    cmd = [browser, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check", "--user-data-dir=" + prof,
           "--virtual-time-budget=5000", "--dump-dom", "file:///" + path.replace("\\", "/")]
    res = subprocess.run(cmd, capture_output=True, timeout=120)
    dom = res.stdout.decode("utf-8", "replace")
    m = re.search(r'<pre id="__probe">(.*?)</pre>', dom, re.S)
    if not m:
        return None, dom
    return json.loads(htmllib.unescape(m.group(1))), dom


def page_checks(data):
    print("page checks (headless browser)")
    browser = find_browser()
    check("a Chrome or Edge is installed for the page checks", browser)
    if not browser:
        return
    check("artifacts/character_planner.html exists", os.path.exists(PAGE))
    addon_names = sorted({p["name"] for p in data["perks"] if p["dlc"]} | {t["name"] for t in data["traits"] if t["dlc"]}
                         | {x["name"] for k in ("addon_companion", "addon_special", "addon_implants") for x in data["earned"][k]})
    addon_words = ["Dead Money", "Honest Hearts", "Old World Blues", "Lonesome Road", "Gun Runners", "Courier's Stash", "Mad Bomber"]
    late_words = ["Caesar", "Ulysses", "Elijah", "Legate", "Lonesome Road", "Sierra Madre", "Big MT"]
    with tempfile.TemporaryDirectory(prefix="cp_test_") as tmp:
        # --- default state ---------------------------------------------------------------
        out, dom = run_page(browser, "out.text=visText(); out.err=document.getElementById('errs').textContent;", tmp, "default")
        check("default page loads and the probe ran", out is not None and "__error" not in out, (out or {}).get("__error", dom[:200]))
        if not out or "__error" in out:
            return
        text = out["text"]
        check("no script error on load", out["err"] == "", out["err"])
        hit_a = [w for w in addon_words if w in text]
        check("add-ons off: no add-on name in the default visible text", not hit_a, hit_a)
        hit_n = [n for n in addon_names if re.search(r"(?<![\w'])" + re.escape(n) + r"(?![\w'])", text)]
        check("add-ons off: none of the %d add-on perk, trait or implant names is in the default visible text" % len(addon_names), not hit_n, hit_n)
        hit_l = [w for w in late_words if w in text]
        check("late-game names (%s) are not in the default visible text" % ", ".join(late_words), not hit_l, hit_l)
        story = [x["name"] for x in data["earned"]["companion"] + data["earned"]["challenge"] if x["rank"] >= 2]
        hit_s = [n for n in story if n in text]
        check("story-tier perk names (%d rows) are not in the default visible text" % len(story), not hit_s, hit_s)
        check("the gear line is on the page", "Gear planning (weapons and armour) is not covered" in text)
        check("page offers no add-on switches until the add-on panel is opened", "Dead Money" not in text and "Add-ons..." in text)

        # --- late-game toggle, add-ons still off -----------------------------------------
        out, _ = run_page(browser, "window.S.late=true; window.renderAll(); out.text=visText();", tmp, "late")
        t2 = out["text"]
        check("late-game toggle on: story-tier rows appear (%s)" % ", ".join(story[:3]), all(n in t2 for n in story), [n for n in story if n not in t2])
        check("late-game toggle on, add-ons off: still no add-on name", not [w for w in addon_words if w in t2])

        # --- add-ons on --------------------------------------------------------------------
        js = ("window.S.addons={'dead-money':true,'honest-hearts':true,'old-world-blues':true,'lonesome-road':true,'gun-runners-arsenal':true};"
              "window.S.open.addons=true;window.S.through=50;window.renderAll();out.text=visText();out.cap=P.CAP();out.err=document.getElementById('errs').textContent;")
        out, _ = run_page(browser, js, tmp, "addons")
        t3 = out["text"]
        check("all add-ons on: level cap is 50", out["cap"] == 50, out["cap"])
        check("all add-ons on: add-on names appear", all(w in t3 for w in ("Dead Money", "Honest Hearts", "Old World Blues", "Lonesome Road")))
        check("all add-ons on: add-on perks and traits appear in the lists", all(n in t3 for n in ("Junk Rounds", "Hobbler", "Skilled", "Certified Tech", "Implant GRX")), [n for n in ("Junk Rounds", "Hobbler", "Skilled", "Certified Tech", "Implant GRX") if n not in t3])
        check("all add-ons on, late-game off: story add-on rows stay hidden", "Elijah" not in t3 and "Sierra Madre" not in t3 and "Big MT" not in t3)
        check("all add-ons on: no script error", out["err"] == "", out["err"])

        # --- engine ------------------------------------------------------------------------
        js = r"""
        var S=window.S, A=function(o){Object.keys(o).forEach(function(k){S[k]=o[k];});};
        // cap rules
        out.cap0=(P.computePlan(),P.CAP());
        S.addons={'lonesome-road':true};P.computePlan();out.capLR=P.CAP();
        S.addons={'dead-money':true,'honest-hearts':true,'old-world-blues':true,'lonesome-road':true};P.computePlan();out.cap4=P.CAP();
        S.traits=["Logan's Loophole"];P.computePlan();out.capLogan=P.CAP();
        S.traits=[];S.addons={};
        // skill points: Intelligence 5 and 8
        S.special.IN=5;S.special.ST=5;P.computePlan();
        out.pts5=[2,3,4].map(function(L){return P.pointsAt(L,P.statsAt(L));});
        S.special.IN=8;P.computePlan();out.pts8=[2,3].map(function(L){return P.pointsAt(L,P.statsAt(L));});
        // perk availability: Sniper needs PE 6, AG 6, level 12
        S.special={ST:5,PE:6,EN:5,CH:5,IN:5,AG:6,LK:5};S.through=14;P.computePlan();
        out.sniper12=P.avail(P.PK['Sniper'],12);out.sniper10=P.avail(P.PK['Sniper'],10);
        S.special={ST:5,PE:5,EN:5,CH:5,IN:5,AG:5,LK:10};S.through=14;P.computePlan();out.sniperLow=P.avail(P.PK['Sniper'],12);
        // Four Eyes lowers Perception for requirements
        S.special={ST:5,PE:6,EN:5,CH:5,IN:5,AG:6,LK:5};S.traits=['Four Eyes'];P.computePlan();out.sniperFE=P.avail(P.PK['Sniper'],12);out.peFE=P.statsAt(12).PE;
        S.traits=['Small Frame'];P.computePlan();out.agSF=P.statsAt(1).AG;
        S.traits=[];
        // skill requirement: Rapid Reload needs AG 5 and Guns 30; start Guns = 2+2*6+3=17
        P.computePlan();out.rr=P.avail(P.PK['Rapid Reload'],2);
        S.alloc={2:{Guns:13}};P.computePlan();out.rr2=P.avail(P.PK['Rapid Reload'],2);out.guns2=P.LV()[2].skills.Guns;
        S.alloc={};
        // Intense Training adds a stat from the NEXT level; Educated adds 2 points from the next level
        S.picks={2:{perk:'Intense Training',choice:'IN'},4:{perk:'Educated',choice:''}};P.computePlan();
        out.itIN=[P.statsAt(2).IN,P.statsAt(3).IN];out.edPts=[P.pointsAt(4,P.statsAt(4)),P.pointsAt(5,P.statsAt(5))];
        S.picks={};
        // a perk of an add-on that is off is not offered
        out.offeredAddon=P.vis(P.PK['Hobbler']);
        // save, export and import round trip
        S.tags=['Guns','Sneak','Speech'];S.picks={2:{perk:'Educated',choice:''}};window.renderAll();
        var ex=P.exportText();out.lsSaved=(localStorage.getItem('fnv-character-planner-v1')===ex);
        P.setState({});out.afterReset=JSON.stringify(S.tags);
        out.importErr=P.importText(ex);out.roundTrip=(P.exportText()===ex);
        out.badImport=P.importText('{not json')!=='';out.badImport2=P.importText('{"v":1,"special":{"ST":11}}')!=='';
        // implants: a stat implant raises a stat from its level; the limit is Endurance
        S.special={ST:5,PE:5,EN:5,CH:5,IN:5,AG:5,LK:5};S.implants={LK:4};P.computePlan();out.impl=[P.statsAt(3).LK,P.statsAt(4).LK];out.implLimit=P.implantStatus().limit;
        """
        out, _ = run_page(browser, js, tmp, "engine")
        check("engine probe ran without error", out is not None and "__error" not in out, (out or {}).get("__error"))
        if out and "__error" not in out:
            check("level cap: 30 base, 35 with one story add-on, 50 with four, locked at 30 by Logan's Loophole", (out["cap0"], out["capLR"], out["cap4"], out["capLogan"]) == (30, 35, 50, 30), (out["cap0"], out["capLR"], out["cap4"], out["capLogan"]))
            check("skill points per level: Intelligence 5 gives 13/12/13 (odd INT: extra on even levels), Intelligence 8 gives 14/14", out["pts5"] == [13, 12, 13] and out["pts8"] == [14, 14], (out["pts5"], out["pts8"]))
            check("Sniper (PE 6, AG 6, level 12): available at 12 with PE 6 AG 6, not at 10, not with PE 5", out["sniper12"]["ok"] and not out["sniper10"]["ok"] and not out["sniperLow"]["ok"],
                  (out["sniper12"], out["sniper10"], out["sniperLow"]))
            check("the reason says what is missing", any("level 12" in w for w in out["sniper10"]["why"]) and any("PE 6 (plan has 5)" in w for w in out["sniperLow"]["why"]), (out["sniper10"]["why"], out["sniperLow"]["why"]))
            check("Four Eyes: -1 Perception counts against the Sniper requirement", out["peFE"] == 5 and not out["sniperFE"]["ok"], (out["peFE"], out["sniperFE"]))
            check("Small Frame: +1 Agility at creation (6 chosen, 7 effective)", out["agSF"] == 7, out["agSF"])
            check("skill requirement: Rapid Reload needs Guns 30 (17 at start fails; +13 points passes)", not out["rr"]["ok"] and out["rr2"]["ok"] and out["guns2"] == 30, (out["rr"], out["rr2"], out["guns2"]))
            check("Intense Training raises the chosen stat from the next level; Educated adds 2 points from the next level", out["itIN"] == [5, 6] and out["edPts"][1] - out["edPts"][0] == 2, (out["itIN"], out["edPts"]))
            check("an add-on perk is not offered with its add-on off", out["offeredAddon"] is False)
            check("the plan is saved in localStorage as it changes", out["lsSaved"])
            check("export then import restores the plan exactly", out["afterReset"] == "[]" and out["importErr"] == "" and out["roundTrip"], (out["afterReset"], out["importErr"]))
            check("bad import text is refused with a message", out["badImport"] and out["badImport2"])
            check("a stat implant counts from the level given; the limit is Endurance", out["impl"] == [5, 6] and out["implLimit"] == 5, (out["impl"], out["implLimit"]))

        # --- the pick list only offers qualifying perks ----------------------------------
        js = ("window.S.special={ST:5,PE:5,EN:5,CH:5,IN:5,AG:5,LK:5};window.S.through=12;window.renderAll();"
              "var sel=document.querySelector('select[data-l=\"12\"]');out.opts=[].map.call(sel.options,function(o){return o.value;}).filter(Boolean);"
              "out.expected=Object.keys(P.PK).filter(function(n){return P.vis(P.PK[n])&&P.avail(P.PK[n],12).ok;});"
              "out.hasSniper=out.opts.indexOf('Sniper')>=0;out.hasBloody=out.opts.indexOf('Bloody Mess')>=0;")
        out, _ = run_page(browser, js, tmp, "picker")
        check("level-12 pick list offers exactly the perks the plan qualifies for (%d), not Sniper at PE 5" % len(out.get("expected", [])), sorted(out["opts"]) == sorted(out["expected"]) and not out["hasSniper"] and out["hasBloody"], (len(out["opts"]), len(out["expected"])))


def click_checks(browser):
    """Drive the real controls with DOM events (click, change), the way a person would."""
    print("control checks (real clicks and change events)")
    js = r"""
    var q=function(s){return document.querySelector(s);};
    q('[data-act="sp-inc"][data-c="ST"]').click();                       // 5 -> 6, spends one of the 5 spare points
    out.st=window.S.special.ST; out.left=q('#spleft').textContent;
    q('[data-act="tag"][data-s="Guns"]').click(); q('[data-act="tag"][data-s="Sneak"]').click(); q('[data-act="tag"][data-s="Speech"]').click();
    out.tags=window.S.tags.slice(); out.fourthDisabled=q('[data-act="tag"][data-s="Barter"]').disabled;
    q('[data-act="trait"][data-t="Small Frame"]').click(); out.traitsAfter=window.S.traits.slice(); out.agEff=q('#sec-special tbody tr:nth-child(6) td:last-child').textContent;
    q('[data-act="addon-panel"]').click();
    var cb=q('input[data-chg="addon"][data-k="dead-money"]'); out.panelOpen=!!cb; cb.checked=true; cb.dispatchEvent(new Event('change',{bubbles:true}));
    setTimeout(function(){
      out.cap=P.CAP(); out.capText=q('#sec-plan').textContent.indexOf('Level cap: 35')>=0;
      var inp=q('input#through'); inp.value='20'; inp.dispatchEvent(new Event('change',{bubbles:true}));
      setTimeout(function(){
        var sel=q('select[data-l="4"]'); sel.value='Educated'; sel.dispatchEvent(new Event('change',{bubbles:true}));
        setTimeout(function(){
          var cell=q('input[data-l="2"][data-s="Guns"]'); cell.value='7'; cell.dispatchEvent(new Event('change',{bubbles:true}));
          setTimeout(function(){
            out.pick4=(window.S.picks[4]||{}).perk; out.through=window.S.through; out.gunsAt2=P.LV()[2].skills.Guns; out.rows=document.querySelectorAll('#sec-plan tbody tr').length;
            out.stored=JSON.parse(localStorage.getItem('fnv-character-planner-v1')).alloc[2].Guns;
            q('[data-act="export"]').click(); out.exportHasPlan=q('#iotext').value.indexOf('"Educated"')>=0;
            out.err=document.getElementById('errs').textContent;
          },20);
        },20);
      },20);
    },20);
    """
    with tempfile.TemporaryDirectory(prefix="cp_click_") as tmp:
        out, dom = run_page(browser, js, tmp, "click")
        check("control probe ran", out is not None and "__error" not in out, (out or {}).get("__error", dom[:200]))
        if not out or "__error" in out:
            return
        check("Strength + button works and the spare-point counter drops from 5 to 4", out["st"] == 6 and out["left"].startswith("4 points left"), (out["st"], out["left"]))
        check("three tag buttons work and a fourth tag is refused (button disabled)", out["tags"] == ["Guns", "Sneak", "Speech"] and out["fourthDisabled"], out["tags"])
        check("trait button works and Small Frame shows +1 Agility in the table", out["traitsAfter"] == ["Small Frame"] and out["agEff"].strip() == "6", (out["traitsAfter"], out["agEff"]))
        check("add-on panel opens and the switch raises the cap to 35", out["panelOpen"] and out["cap"] == 35 and out["capText"], (out["cap"], out["capText"]))
        check("level box to 20 gives 20 rows (levels 1 to 20), a perk pick sticks, a skill cell changes the skill value",
              out["through"] == 20 and out["rows"] == 20 and out["pick4"] == "Educated" and out["gunsAt2"] == 17 + 15 + 7, (out["through"], out["rows"], out["pick4"], out["gunsAt2"]))
        check("the change is saved to localStorage and the export box shows the plan", out["stored"] == 7 and out["exportHasPlan"], (out["stored"], out["exportHasPlan"]))
        check("no script error after the clicks", out["err"] == "", out["err"])


def main():
    try:
        data = data_checks()
    except B.BuildError as e:
        print("  [FAIL] build stopped: %s" % e)
        RESULTS.append(("build", False))
        data = None
    if data:
        page_checks(data)
        browser = find_browser()
        if browser:
            click_checks(browser)
    passed = sum(1 for _, ok in RESULTS if ok)
    failed = len(RESULTS) - passed
    print("RESULT: %d passed, %d failed" % (passed, failed))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
