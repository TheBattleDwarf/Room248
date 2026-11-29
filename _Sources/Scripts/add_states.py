"""States group: states of the United States referenced in the collection.

Scans document text (summary + extracted text), mind map outlines and report
notes for U.S. state names, postal codes in addresses ("Arlington, VA",
"VA 22201"), party-state tags ("R-FL") and AP abbreviations ("Greensburg, Pa.",
"N.D. Ga."). Writes one 🗽 note per state in States/, a `states` property and a
"U.S. states" section on each referencing document, map and report, a `state`
property on U.S. university notes, and a state list on the United States note.

Georgia and Washington are ambiguous (the country of Georgia; Washington, D.C.),
so only explicit U.S.-state contexts count for them. Their notes are named
"Georgia (U.S. state)" and "Washington (state)".

Safe to re-run. Usage: python -I add_states.py <vault folder> [--dry]
"""
import json, os, re, sys

VAULT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(os.path.dirname(__file__), "..", ".."))
DRY = "--dry" in sys.argv
SDIR = os.path.join(VAULT, "States")
COMPILED = "2026-11-28"
E = "🗽"
REGIONS = ["Northeast", "Midwest", "South", "West"]

# name, postal code, AP abbreviation, region
STATES = [
    ("Alabama", "AL", "Ala", "South"), ("Alaska", "AK", "", "West"), ("Arizona", "AZ", "Ariz", "West"),
    ("Arkansas", "AR", "Ark", "South"), ("California", "CA", "Calif", "West"), ("Colorado", "CO", "Colo", "West"),
    ("Connecticut", "CT", "Conn", "Northeast"), ("Delaware", "DE", "Del", "South"), ("Florida", "FL", "Fla", "South"),
    ("Georgia", "GA", "Ga", "South"), ("Hawaii", "HI", "", "West"), ("Idaho", "ID", "", "West"),
    ("Illinois", "IL", "Ill", "Midwest"), ("Indiana", "IN", "Ind", "Midwest"), ("Iowa", "IA", "", "Midwest"),
    ("Kansas", "KS", "Kan", "Midwest"), ("Kentucky", "KY", "Ky", "South"), ("Louisiana", "LA", "La", "South"),
    ("Maine", "ME", "", "Northeast"), ("Maryland", "MD", "Md", "South"), ("Massachusetts", "MA", "Mass", "Northeast"),
    ("Michigan", "MI", "Mich", "Midwest"), ("Minnesota", "MN", "Minn", "Midwest"), ("Mississippi", "MS", "Miss", "South"),
    ("Missouri", "MO", "Mo", "Midwest"), ("Montana", "MT", "Mont", "West"), ("Nebraska", "NE", "Neb", "Midwest"),
    ("Nevada", "NV", "Nev", "West"), ("New Hampshire", "NH", "N.H", "Northeast"), ("New Jersey", "NJ", "N.J", "Northeast"),
    ("New Mexico", "NM", "N.M", "West"), ("New York", "NY", "N.Y", "Northeast"), ("North Carolina", "NC", "N.C", "South"),
    ("North Dakota", "ND", "", "Midwest"), ("Ohio", "OH", "", "Midwest"), ("Oklahoma", "OK", "Okla", "South"),
    ("Oregon", "OR", "Ore", "West"), ("Pennsylvania", "PA", "Pa", "Northeast"), ("Rhode Island", "RI", "R.I", "Northeast"),
    ("South Carolina", "SC", "S.C", "South"), ("South Dakota", "SD", "S.D", "Midwest"), ("Tennessee", "TN", "Tenn", "South"),
    ("Texas", "TX", "Tex", "South"), ("Utah", "UT", "", "West"), ("Vermont", "VT", "Vt", "Northeast"),
    ("Virginia", "VA", "Va", "South"), ("Washington", "WA", "Wash", "West"), ("West Virginia", "WV", "W.Va", "South"),
    ("Wisconsin", "WI", "Wis", "Midwest"), ("Wyoming", "WY", "Wyo", "West"),
    ("Washington, D.C.", "DC", "", "South"),
]
DC = "Washington, D.C."  # federal district: not a state, but included with the states
NOTE_NAME = {"Georgia": "Georgia (U.S. state)", "Washington": "Washington (state)"}

# The bare name does not count for these two; only these contexts do.
NAME_PAT = {
    "Georgia": r"U\.?S\.? state of Georgia|State of Georgia|Georgia \(US\)|Georgia secretary of state|"
               r"Secretary of State, Georgia|Director of Elections, Georgia|Georgia v\. Ashcroft|Georgia[’']s “eligible|"
               r"Atlanta, Georgia|California and Georgia",
    "Washington": r"Seattle, Washington|Washington [Ss]tate\b|state of Washington",
    # explicit forms, office names such as "USAID/Washington", and bare "Washington" (the capital),
    # except spans the Washington-state rules claim (see find())
    DC: r"Washington,? ?\.?D\.? ?C\b\.?|District of Columbia|(?<![\w.])D\.C\.(?=[\s,)])|\bDC,? \d{5}\b|\bWashington\b",
}
# Bare names and codes that count only inside a given source note (lists of U.S. states, state-focused maps).
ONLY_IN = {
    "Georgia": {"ERIC": r"\bGeorgia\b", "GA VOTE FRAUD Update": r"\bGA\b", "Hootan Yaghoobzadeh": r"\bGA\b",
                "Dominion Software Systems 7": r"\bGA\b"},
    "Washington": {"ERIC": r"\bWashington\b"},
    "Virginia": {"VA Elections": r"\bVA\b"},
}

# Spans that never count: state names inside the names of universities, companies,
# publications and other bodies; publisher places in citations; time-zone labels;
# Washington, D.C.; Veterans Affairs; academic degrees.
SN = "|".join(re.escape(s[0]) for s in STATES)
EXCL = re.compile("|".join([
    rf"(?:State )?University of (?:{SN}|Washington)(?:[ ,-](?:at |)[A-Z][\w.]*(?: [A-Z][\w.]*)?)?",
    rf"College of (?:{SN})",
    rf"(?:{SN})(?: State)? (?:University|College|Institute of Technology|Tech\b)",
    r"New College of Florida",
    r"Baja California(?: Sur)?",
    r"Texas (?:Instruments|Pacific Group|National Security Review)",
    r"Utah Public Radio", r"Virginia Scope", r"Illinois Venture Capital Association", r"MuniYield Michigan",
    r"California Voter Foundation", r"Iowa s w",
    r"New York (?:Times|University|Post|Public Radio|Magazine|Stock Exchange|Presbyterian|City Bar)", r"New Yorker",
    r"Federal Reserve Bank of New York", r"Carnegie Corporation of New York", r"Partnership for New York City",
    r"New York(?:, NY)?:", r"(?:Eastern|Eastem) (?:Standard )?T(?:i)?me - New York",
    r"Pennsylvania Ave", r"Wharton School, University of Pennsylvania",
    r"George Washington", r"Washington (?:Post|Times|and Lee)",
    r"Secretary of VA", r"Veterans Administration",
    r"Dean Jackson, MA", r"United Nations, New York", r"Program at New York \*\*",
    r"GA VOTE FRAUD(?! Update)",
    r"Country of Georgia",
]))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


DC_FORMS = re.compile(r"Washington,? ?\.?D\.? ?C\b|Washington, DC")
WA_ENT = None


def build_ents():
    global WA_ENT
    ents = []
    for name, code, ap, region in STATES:
        parts = []
        if name == DC:
            ents.append(dict(state=name, name=name, code=code, region=region, rx=re.compile(NAME_PAT[DC]), only={}))
            continue
        if name in NAME_PAT:
            parts.append(NAME_PAT[name])
        else:
            pre = r"(?<!West )" if name == "Virginia" else ""
            parts.append(pre + r"\b" + re.escape(name) + r"\b")
        parts.append(r"(?<![\w.])[A-Z][a-z]+, " + code + r"\b(?![-'’]\w)")
        parts.append(r"\b[RD]-" + code + r"\b")
        parts.append(r"\b" + code + r" \d{5}\b")
        parts.append(r"Dist\. " + code + r"\b")
        parts.append(r"(?:County|Falls|Smithfield) " + code + r"\b")
        if ap:
            parts.append(r"(?:(?<=, )|(?<=\()|(?<=D\. )|(?<=v\. ))" + re.escape(ap) + r"\.(?=[ ,)]|$)")
        ents.append(dict(state=name, name=NOTE_NAME.get(name, name), code=code, region=region,
                         rx=re.compile("|".join(parts)),
                         only={k: re.compile(v) for k, v in ONLY_IN.get(name, {}).items()}))
    WA_ENT = next(e for e in ents if e["state"] == "Washington")
    return ents


def scan_region(path, kind):
    t = open(path, encoding="utf-8").read()
    summ = re.search(r"^> (.+)$", t, re.M)
    s = (summ.group(1) + "\n") if summ else ""
    if kind == "Maps":
        i = t.find("## Map outline")
        return s + (t[i:] if i >= 0 else "")
    for h in ("## Extracted text", "## Spreadsheet contents"):
        i = t.find(h)
        if i >= 0:
            return s + t[i:]
    return s


def snippet(text, mt, width=110):
    a, b = max(0, mt.start() - width), min(len(text), mt.end() + width)
    s = re.sub(r"\s+", " ", text[a:b]).strip().replace("|", "/").replace("*", "").replace("_", "").replace("[[", "").replace("]]", "")
    s = re.sub(r"\S+@\S+\.[a-z]{2,};?", "", s)
    s = re.sub(r"\\(?=[\[\]^#$])", "", s)
    return f"*…{s}…*"


def fm_get(t, key):
    mm = re.search(rf"^{key}: (.*)$", t, re.M)
    return json.loads(mm.group(1)) if mm else None


def disp_date(d):
    if not d:
        return "Undated"
    mons = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    p = d.split("-")
    if len(p) == 3:
        return f"{int(p[2])} {mons[int(p[1]) - 1]} {p[0]}"
    if len(p) == 2:
        return f"{mons[int(p[1]) - 1]} {p[0]}"
    return p[0]


def find(e, s):
    """Matches of state e in source s, minus excluded spans and overlaps."""
    text = s["text"]
    bad = [(m.start(), m.end()) for m in EXCL.finditer(text)]
    if e["state"] == "Washington":
        bad += [(m.start(), m.end()) for m in DC_FORMS.finditer(text)]
    if e["state"] == DC:
        bad += [(m.start(), m.end()) for m in find(WA_ENT, s)]
    ms = list(e["rx"].finditer(text))
    if s["name"] in e["only"]:
        ms += list(e["only"][s["name"]].finditer(text))
    ms = [m for m in ms if not any(a < m.end() and m.start() < b for a, b in bad)]
    ms.sort(key=lambda m: m.start())
    out, last = [], -1
    for m in ms:
        if m.start() >= last:
            out.append(m)
            last = m.end()
    return out


# U.S. universities in the vault and their states (the Concordia College in the reports is not identified).
UNI_STATE = {
    "Amherst College": "Massachusetts", "Barnard College": "New York", "Baylor University": "Texas",
    "Brown University": "Rhode Island", "California State University, Fresno": "California",
    "Carnegie Mellon University": "Pennsylvania", "Claremont McKenna College": "California",
    "College of William & Mary": "Virginia", "Columbia University": "New York", "Cornell University": "New York",
    "Dartmouth College": "New Hampshire", "Duke University": "North Carolina", "Emory University": "Georgia",
    "Fordham University": "New York", "Harvard University": "Massachusetts",
    "Illinois Institute of Technology": "Illinois", "Iona College": "New York", "Iowa State University": "Iowa",
    "Johns Hopkins University": "Maryland", "Kansas State University": "Kansas",
    "Massachusetts Institute of Technology": "Massachusetts", "New College of Florida": "Florida",
    "New York University": "New York", "Northwestern University": "Illinois", "Ohio State University": "Ohio",
    "Oklahoma State University": "Oklahoma", "Princeton University": "New Jersey", "Purdue University": "Indiana",
    "Rosemont College": "Pennsylvania", "Rutgers University": "New Jersey", "SUNY Maritime College": "New York",
    "Stanford University": "California", "Tufts University": "Massachusetts",
    "University of California (other campuses)": "California", "University of California, Berkeley": "California",
    "University of Chicago": "Illinois", "University of Maryland": "Maryland",
    "University of North Carolina": "North Carolina", "University of Notre Dame": "Indiana",
    "University of Oklahoma": "Oklahoma", "University of Oregon": "Oregon", "University of Pennsylvania": "Pennsylvania",
    "University of Southern California": "California", "University of Texas": "Texas",
    "University of Virginia": "Virginia", "University of Washington": "Washington",
    "University of Wisconsin": "Wisconsin", "Villanova University": "Pennsylvania",
    "Washington and Lee University": "Virginia", "Georgetown University": DC, "National Defense University": DC, "Wesleyan University": "Connecticut", "Yale University": "Connecticut",
}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ents = build_ents()
    sources = []
    for kind in ("Documents", "Maps", "Reports"):
        for f in sorted(os.listdir(os.path.join(VAULT, kind))):
            if f.endswith(".md"):
                p = os.path.join(VAULT, kind, f)
                t = open(p, encoding="utf-8").read()
                sources.append(dict(kind=kind, name=f[:-3], path=p, text=re.sub(r"\s+", " ", scan_region(p, kind)), date=fm_get(t, "date") or ""))
    hits = {e["name"]: [] for e in ents}
    for s in sources:
        for e in ents:
            ms = find(e, s)
            if ms:
                hits[e["name"]].append((s, len(ms), snippet(s["text"], ms[0]), ms))
    unis = {}
    for u, st in UNI_STATE.items():
        if os.path.exists(os.path.join(VAULT, "Universities", u + ".md")):
            unis.setdefault(NOTE_NAME.get(st, st), []).append(u)
    if DRY:
        for e in ents:
            h = hits[e["name"]]
            if not h:
                continue
            print(f"{len(h):3d} files  {e['name']}  unis={len(unis.get(e['name'], []))}")
            for s, n, sn, ms in h:
                forms = sorted({m.group(0) for m in ms})
                print(f"        {s['kind'][:3]} {s['name'][:48]} ({n}) {forms[:6]}")
        print("no matches:", [e["name"] for e in ents if not hits[e["name"]]])
        return
    write_all(ents, sources, hits, unis)


def remove_additions(t):
    t = re.sub(r"(?m)^states: .*\n", "", t)
    t = re.sub(r"\n## U\.S\. states(?: referenced)?\n.*?(?=\n## |\Z)", "", t, flags=re.S)
    return t.rstrip() + "\n"


def write_all(ents, sources, hits, unis):
    os.makedirs(SDIR, exist_ok=True)
    active = [e for e in ents if hits[e["name"]] or unis.get(e["name"])]
    names = {e["name"] for e in active}
    for f in os.listdir(SDIR):
        t = open(os.path.join(SDIR, f), encoding="utf-8").read()
        if f[:-3] not in names and 'generated_by: "add_states"' in t:
            os.remove(os.path.join(SDIR, f))
    for e in active:
        write_entity(e, hits[e["name"]], unis.get(e["name"], []))
    # documents, maps, reports
    by_src = {}
    for e in active:
        for s, *_ in hits[e["name"]]:
            by_src.setdefault(s["path"], []).append(e)
    for s in sources:
        t0 = open(s["path"], encoding="utf-8").read()
        t = remove_additions(t0)
        es = sorted(by_src.get(s["path"], []), key=lambda e: e["name"])
        if es:
            fm_end = t.index("\n---\n", 4)
            t = t[:fm_end] + "\nstates: " + json.dumps([f"[[{e['name']}]]" for e in es], ensure_ascii=False) + t[fm_end:]
            links = ", ".join(f"[[{e['name']}|{E} {e['name']}]]" for e in es)
            anchors = ["\n## Original document", "\n## Map outline", "\n## Extracted text", "\n## Spreadsheet contents", "\n## Video"]
            pos = min([t.find(a) for a in anchors if t.find(a) >= 0] or [len(t)])
            t = t[:pos].rstrip("\n") + "\n\n## U.S. states\n" + links + "\n\n" + t[pos:].lstrip("\n")
        if t != t0:
            open(s["path"], "w", encoding="utf-8", newline="\n").write(t)
    # university notes: state property and table row
    for st, us in unis.items():
        for u in us:
            p = os.path.join(VAULT, "Universities", u + ".md")
            t = open(p, encoding="utf-8").read()
            t = re.sub(r"(?m)^state: .*\n", "", t)
            t = re.sub(r"(?m)^\| State \| .*\|\n", "", t)
            t = re.sub(r"(?m)^(country: .*\n)", lambda m: m.group(1) + f"state: \"[[{st}]]\"\n", t, count=1)
            t = re.sub(r"(?m)^(\| Country \| .*\|\n)", lambda m: m.group(1) + f"| State | [[{st}|{E} {st}]] |\n", t, count=1)
            open(p, "w", encoding="utf-8", newline="\n").write(t)
    # United States note
    p = os.path.join(VAULT, "Countries", "United States.md")
    t = remove_additions(open(p, encoding="utf-8").read())
    lines = ["", "## U.S. states referenced", "By census region. See the 🗽 state notes for the passages."]
    for r in REGIONS:
        rs = sorted([e for e in active if e["region"] == r and e["state"] != DC], key=lambda e: e["name"])
        if rs:
            lines.append(f"- **{r}:** " + ", ".join(f"[[{e['name']}|{E} {e['name']}]]" for e in rs))
    if any(e["state"] == DC for e in active):
        lines.append(f"- **Federal district:** [[{DC}|{E} {DC}]]")
    open(p, "w", encoding="utf-8", newline="\n").write(t.rstrip() + "\n" + "\n".join(lines) + "\n")
    write_home(active, hits)
    # Georgia (country): pointer to the state
    p = os.path.join(VAULT, "Countries", "Georgia.md")
    if os.path.exists(p) and "Georgia (U.S. state)" in names:
        t = open(p, encoding="utf-8").read()
        t = re.sub(r"\n> For the U\.S\. state, see .*\n", "\n", t)
        t = re.sub(r"(?m)^(> .*\n)", lambda m: m.group(1) + f"> For the U.S. state, see [[Georgia (U.S. state)|{E} Georgia (U.S. state)]].\n", t, count=1)
        open(p, "w", encoding="utf-8", newline="\n").write(t)
    counts = {e["name"]: [sum(1 for x in hits[e["name"]] if x[0]["kind"] == k) for k in ("Documents", "Maps", "Reports")] for e in active}
    print(json.dumps({"total": len(active), "counts": counts, "unis": {k: len(v) for k, v in unis.items()}}, ensure_ascii=False))


def write_home(active, hits):
    p = os.path.join(VAULT, "Home.md")
    if not os.path.exists(p):
        return
    cnt = {e["name"]: len(hits[e["name"]]) for e in active}
    sts = [e for e in active if e["state"] != DC]
    named = sum(1 for e in sts if cnt[e["name"]])
    lines = ["## U.S. states",
             f"{len(sts)} U.S. states and Washington, D.C. appear in the collection. {named} states are named in the documents, "
             "mind maps or reports (by name, postal code in an address, or a tag such as \"R-FL\"), and "
             f"{len(sts) - named} are listed only because a referenced university is located there. Counts are the number of "
             "documents, maps and reports that name each one. Georgia and Washington count only where the text clearly means "
             "the U.S. state. Document, map and report notes have a `states` property and a U.S. states section.", ""]
    if any(e["state"] == DC for e in active):
        lines += [f"**Federal district:** [[{DC}|{E} {DC}]] ({cnt[DC]})", ""]
    for r in REGIONS:
        rs = sorted([e for e in sts if e["region"] == r], key=lambda e: (-cnt[e["name"]], e["name"]))
        lines.append(f"**{r} ({len(rs)}):** " + ", ".join(
            f"[[{e['name']}|{E} {e['name']}]]" + (f" ({cnt[e['name']]})" if cnt[e["name"]] else " (universities only)") for e in rs))
        lines.append("")
    h = open(p, encoding="utf-8").read()
    h = re.sub(r"## U\.S\. states\n.*?(?=\n## )", "", h, flags=re.S)
    h = h.replace("\n## Universities\n", "\n" + "\n".join(lines) + "\n## Universities\n", 1)
    h = re.sub(r"(?m)^- 🗽 .*\n", "", h)
    h = re.sub(r"(?m)^(- 📰 Media \(\d+\)\n)", lambda m: m.group(1) + f"- 🗽 U.S. states ({len(sts)}, plus Washington, D.C.)\n", h, count=1)
    h = re.sub(r"\n{3,}", "\n\n", h)
    open(p, "w", encoding="utf-8", newline="\n").write(h)


def write_entity(e, h, us):
    path = os.path.join(SDIR, e["name"] + ".md")
    docs = sorted([x for x in h if x[0]["kind"] == "Documents"], key=lambda x: (x[0]["date"] or "9999", x[0]["name"]))
    maps = [x for x in h if x[0]["kind"] == "Maps"]
    reps = sorted([x for x in h if x[0]["kind"] == "Reports"], key=lambda x: x[0]["date"])
    parts = []
    for n, w in ((len(docs), "document"), (len(maps), "mind map"), (len(reps), "report")):
        if n:
            parts.append(f"{n} {w}{'s' if n > 1 else ''}")
    refs = " and ".join([", ".join(parts[:-1]), parts[-1]] if len(parts) > 1 else parts)
    kind = "Federal district" if e["state"] == DC else "U.S. state"
    lead = "Federal district: the U.S. capital. Not a state, but included with them." if e["state"] == DC else f"U.S. state ({e['region']})." + (f" Referenced in {refs}." if refs else " Not named in the collection; listed for its universities.")
    if e["state"] == "Georgia":
        lead += " Not the country: see [[Georgia|🟢 Georgia]]."
    if e["state"] == "Washington":
        lead += f" Washington, D.C. has its own note: [[{DC}|{E} {DC}]]."
    fm = {"cssclasses": ["type-state"], "type": "state", "state_kind": kind, "state_name": e["state"], "postal_code": e["code"],
          "region": e["region"], "country": "[[United States]]",
          "document_count": len(docs), "map_count": len(maps), "report_count": len(reps),
          "documents": [f"[[{x[0]['name']}]]" for x in docs], "mind_maps": [f"[[{x[0]['name']}]]" for x in maps],
          "reports": [f"[[{x[0]['name']}]]" for x in reps], "universities": [f"[[{u}]]" for u in sorted(us)],
          "tags": ["us-state", "us-state/" + ("federal-district" if e["state"] == DC else slug(e["region"]))], "generated_by": "add_states", "compiled": COMPILED}
    gen = ["| Field | Value |", "|---|---|", "| Country | [[United States|🟢 United States]] |",
           f"| Kind | {kind} |", f"| Census region | {e['region']} |", f"| Postal code | {e['code']} |",
           f"| Documents | {len(docs)} |", f"| Mind maps | {len(maps)} |", f"| Reports | {len(reps)} |"]
    sec = []
    if us:
        sec += ["", "## Universities located here", ", ".join(f"[[{u}|🎓 {u}]]" for u in sorted(us))]
    if h:
        sec += ["", "## References in the collection",
                "Each entry shows the number of matches and the first matching passage. Matches include the state's postal code in addresses (e.g., \"Arlington, VA\").", ""]
        for label, group, emo in (("Documents", docs, "🟠"), ("Mind maps", maps, "⚪"), ("Reports", reps, "📑")):
            if not group:
                continue
            sec += [f"### {label}", ""]
            for s, n, sn, _ in group:
                d = disp_date(s["date"]) + " · " if label != "Mind maps" else ""
                sec.append(f"- {d}[[{s['name']}|{emo} {s['name']}]] — {n} match{'es' if n > 1 else ''}")
                sec.append(f"    - {sn}")
            sec.append("")
    fm_lines = [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fm.items()]
    out = "---\n" + "\n".join(fm_lines) + "\n---\n\n" + f"# {E} {e['name']}\n\n> {lead}\n\n" + "\n".join(gen) + "\n" + "\n".join(sec)
    open(path, "w", encoding="utf-8", newline="\n").write(out.rstrip() + "\n")


if __name__ == "__main__":
    main()
