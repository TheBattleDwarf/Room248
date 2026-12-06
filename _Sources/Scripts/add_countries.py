"""Countries: every country named anywhere in the source notes, split into "Subject of" and "Mentioned in".

Criterion: presence of the name. The text of every Documents, OIG Reports, Reports and Maps note (summary,
findings, extracted text, map outline; not the generated link sections) is searched for each country's name
and common aliases (Myanmar for Burma, Czechia for the Czech Republic, U.S. for the United States, ...).

- Subject of: the source note tags the country (`countries` on documents, OIG reports and reports;
  `tied_notes` on mind maps), or names it in its title. The tags were made when each note was compiled
  and mark the countries the note is about; the title rule catches notes about countries that had no
  note to tag at the time (e.g. the OIG audits of West Bank and Gaza).
- Mentioned in: the country's name appears in the source's text, but the source isn't tagged with it.
  Each entry gives the number of mentions and quotes the first one.

Writes one 🟢 note for each named country that had none, rebuilds the "Subject of" and "Mentioned in"
sections of every country note (they replace the old Documents, Mind maps, Reports and OIG reports
sections), adds `countries_mentioned` and a "Countries mentioned" section to each source note, and
updates Home and README.

Ambiguous names (Georgia, Jordan, Chad, Israel, ...) skip the contexts listed in EXCLUDE, which were
reviewed by hand. Run with --report to print every match of the names in REVIEW for checking.

Safe to re-run. Run it after the other add_*.py scripts (add_oig.py and add_reports.py re-add their own
country sections), then run add_line_items.py.
Usage: python -I add_countries.py <vault folder> [--dry] [--report]
"""
import collections, json, os, re, sys

VAULT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(os.path.dirname(__file__), "..", ".."))
DRY = "--dry" in sys.argv
REPORT = "--report" in sys.argv
COMPILED = "2026-12-04"
E = "🟢"
SOURCES = [("Documents", "🟠"), ("OIG Reports", "🔍"), ("Reports", "📑"), ("Maps", "⚪"), ("USAID", "🏛️")]
GROUP_LABEL = {"Documents": "Documents", "OIG Reports": "OIG reports", "Reports": "Reports", "Maps": "Mind maps", "USAID": "USAID sources"}
REGIONS = ["Latin America & Caribbean", "Europe & Eurasia", "Asia", "Middle East & North Africa", "Sub-Saharan Africa", "North America"]

LAC, EE, AS, ME, AF, NA = REGIONS

# name -> (region, alias regexes). The name itself is always searched; aliases are extra regexes.
C = {}


def c(region, *names, alias=()):
    for n in names:
        C[n] = (region, list(alias) if len(names) == 1 else [])


# Latin America & Caribbean
for n in ["Argentina", "Belize", "Bolivia", "Brazil", "Chile", "Colombia", "Costa Rica", "Cuba", "Dominica", "Dominican Republic",
          "Ecuador", "El Salvador", "Grenada", "Guatemala", "Guyana", "Haiti", "Honduras", "Jamaica", "Mexico", "Nicaragua", "Panama",
          "Paraguay", "Peru", "Suriname", "Uruguay", "Venezuela", "Barbados"]:
    c(LAC, n)
c(LAC, "Antigua and Barbuda", alias=[r"Antigua"])
c(LAC, "Bahamas")
c(LAC, "Trinidad and Tobago", alias=[r"Trinidad"])
c(LAC, "Saint Kitts and Nevis", alias=[r"St\.? Kitts"])
c(LAC, "Saint Lucia", alias=[r"St\.? Lucia"])
c(LAC, "Saint Vincent and the Grenadines", alias=[r"St\.? Vincent and the Grenadines"])
# Europe & Eurasia
for n in ["Albania", "Andorra", "Armenia", "Austria", "Azerbaijan", "Belarus", "Belgium", "Bulgaria", "Croatia", "Cyprus", "Denmark",
          "Estonia", "Finland", "France", "Georgia", "Germany", "Greece", "Hungary", "Iceland", "Ireland", "Italy", "Kosovo", "Latvia",
          "Liechtenstein", "Lithuania", "Luxembourg", "Malta", "Moldova", "Monaco", "Montenegro", "Norway", "Poland", "Portugal",
          "Romania", "San Marino", "Serbia", "Slovakia", "Slovenia", "Spain", "Sweden", "Switzerland", "Ukraine"]:
    c(EE, n)
c(EE, "Bosnia and Herzegovina", alias=[r"Bosnia(?:-| and | & )Herzegovina", r"Bosnia", r"BiH"])
c(EE, "Czech Republic", alias=[r"Czechia"])
c(EE, "Netherlands", alias=[r"Holland"])
c(EE, "North Macedonia", alias=[r"Macedonia"])
c(EE, "Russia", alias=[r"Russian Federation"])
c(EE, "Turkey", alias=[r"T[üu]rkiye"])
c(EE, "United Kingdom", alias=[r"Great Britain", r"Britain", r"U\.K\.", r"UK"])
c(EE, "Vatican City", alias=[r"Holy See", r"Vatican"])
# Asia (with the Pacific, as on Home)
for n in ["Afghanistan", "Australia", "Bangladesh", "Bhutan", "Brunei", "Cambodia", "Fiji", "India", "Indonesia", "Japan",
          "Kazakhstan", "Kiribati", "Malaysia", "Maldives", "Mongolia", "Nauru", "Nepal", "New Zealand", "Pakistan", "Palau",
          "Papua New Guinea", "Philippines", "Samoa", "Singapore", "Solomon Islands", "Sri Lanka", "Taiwan", "Tajikistan", "Thailand",
          "Tonga", "Turkmenistan", "Tuvalu", "Uzbekistan", "Vanuatu"]:
    c(AS, n)
c(AS, "Burma", alias=[r"Myanmar"])
c(AS, "China", alias=[r"People[’']s Republic of China", r"PRC"])
c(AS, "Kyrgyzstan", alias=[r"Kyrgyz Republic"])
c(AS, "Laos", alias=[r"Lao PDR", r"Lao People[’']s Democratic Republic"])
c(AS, "Marshall Islands")
c(AS, "Micronesia")
c(AS, "North Korea", alias=[r"DPRK", r"Democratic People[’']s Republic of Korea"])
c(AS, "South Korea", alias=[r"Republic of Korea", r"Korea"])
c(AS, "Timor-Leste", alias=[r"East Timor", r"Timor Leste"])
c(AS, "Vietnam", alias=[r"Viet Nam"])
# Middle East & North Africa
for n in ["Algeria", "Bahrain", "Egypt", "Iran", "Iraq", "Israel", "Jordan", "Kuwait", "Lebanon", "Libya", "Morocco", "Oman",
          "Qatar", "Saudi Arabia", "Syria", "Tunisia", "Yemen"]:
    c(ME, n)
c(ME, "United Arab Emirates", alias=[r"UAE"])
c(ME, "West Bank and Gaza", alias=[r"West Bank", r"Gaza", r"Palestine", r"Palestinian Territor(?:y|ies)"])
# Sub-Saharan Africa
for n in ["Angola", "Benin", "Botswana", "Burkina Faso", "Burundi", "Cameroon", "Central African Republic", "Chad", "Comoros",
          "Djibouti", "Equatorial Guinea", "Eritrea", "Ethiopia", "Gabon", "Gambia", "Ghana", "Guinea", "Guinea-Bissau", "Kenya",
          "Lesotho", "Liberia", "Madagascar", "Malawi", "Mali", "Mauritania", "Mauritius", "Mozambique", "Namibia", "Niger",
          "Nigeria", "Rwanda", "Senegal", "Seychelles", "Sierra Leone", "Somalia", "South Africa", "South Sudan", "Sudan",
          "Tanzania", "Togo", "Uganda", "Zambia", "Zimbabwe"]:
    c(AF, n)
c(AF, "Cabo Verde", alias=[r"Cape Verde"])
c(AF, "Côte d'Ivoire", alias=[r"C[ôo]te d[’']Ivoire", r"Ivory Coast"])
c(AF, "Democratic Republic of the Congo", alias=[r"Democratic Republic of (?:the )?Congo", r"DR ?Congo", r"DRC", r"Congo-Kinshasa", r"Congo"])
c(AF, "Republic of the Congo", alias=[r"Republic of (?:the )?Congo", r"Congo-Brazzaville"])
c(AF, "Eswatini", alias=[r"Swaziland"])
c(AF, "São Tomé and Príncipe", alias=[r"S[ãa]o Tom[ée]"])
# North America
c(NA, "Canada")
c(NA, "United States", alias=[r"U\.S\.A\.?", r"U\.S\.", r"USA"])

# Text removed before a country is searched: longer names that contain it, and reviewed false matches.
EXCLUDE = {
    "Mexico": [r"New Mexico"],
    "Ireland": [r"Northern Ireland"],
    "Guinea": [r"Papua New Guinea", r"New Guinea", r"Equatorial Guinea", r"Guinea-Bissau", r"Guinea Bissau"],
    "Sudan": [r"South Sudan"],
    "Niger": [r"Niger Delta"],
    "Samoa": [r"American Samoa"],
    "Dominica": [r"Dominican"],
    "South Korea": [r"North Korea", r"Democratic People[’']s Republic of Korea"],
    "China": [r"(?<!People[’']s )Republic of China"],
    "Democratic Republic of the Congo": [r"(?<!Democratic )Republic of (?:the )?Congo", r"Congo-Brazzaville"],
    "Republic of the Congo": [r"Democratic Republic of (?:the )?Congo", r"Dominican Republic of (?:the )?Congo"],  # "Dominican Republic of the Congo" in three cost audits is ambiguous
    "Micronesia": [],
    "Jordan": [r"Jim Jordan", r"(?:Congressman|Chairman|Rep\.|Representative) Jordan", r"Brett Jordan", r"Jordan, J\.",
               r"Jordan Fuchs", r"Jordan, Elizabeth"],
    "Monaco": [r"Nick Monaco", r"Monaco, N(?:\.|ick)"],
    "Palau": [r"hera Palau"],
    "Antigua and Barbuda": [r"Antigua, Guatemala"],
    "Georgia": [r"(?:Florida|Delaware|Deleware)[,\s-]+Georgia", r"Georgia[,\s-]+Illinois", r"ericstates\.org/\* - Georgia",
                r"\(Georgia: 2012\)", r"U\.?S\.? state of Georgia", r"State of Georgia", r"Georgia \(US\)", r"Georgia [Ss]ecretary of [Ss]tate",
                r"Secretary of State,? Georgia", r"Director of Elections,? Georgia", r"Georgia v\. Ashcroft", r"Atlanta,? Georgia",
                r"California and Georgia", r"Georgia Tech", r"University of Georgia", r"Georgia State", r"Georgia Institute",
                r"Georgia[’']s “eligible", r"Georgia \(U\.S\. state\)"],
}
REVIEW = ["Georgia", "Jordan", "Chad", "Israel", "Lebanon", "Mali", "Niger", "Guinea", "Turkey", "Panama", "Peru", "Cuba", "Chile",
          "Togo", "Oman", "Malta", "Monaco", "Samoa", "Tonga", "Nauru", "Palau", "Congo", "Democratic Republic of the Congo",
          "Republic of the Congo", "Dominica", "Grenada", "Jamaica", "Micronesia", "South Korea", "North Korea", "United Kingdom",
          "Holland", "Netherlands", "Vatican City", "Bosnia and Herzegovina", "West Bank and Gaza", "Gambia", "India", "Benin",
          "Bahamas", "Kiribati", "Antigua and Barbuda", "China", "Macedonia", "North Macedonia", "Ireland", "Trinidad and Tobago",
          "Saint Lucia", "Saint Kitts and Nevis", "Gabon", "Iceland", "Andorra", "San Marino", "Luxembourg", "Taiwan"]

SKIP_SECTIONS = {"People", "Organizations", "Countries", "Topics", "Universities", "Mind maps", "U.S. states", "Media", "Social media",
                 "Financial institutions", "Line items", "Related versions", "Original document", "Ties to vault notes",
                 "Passing mentions (not tagged)", "Related maps", "Related reports", "Ties to documents", "Excluded false matches",
                 "People named", "Countries mentioned", "Video"}


def pattern(name):
    region, alias = C[name]
    alts = sorted([re.escape(name)] + alias, key=len, reverse=True)
    return re.compile(r"(?<![\w])(?:" + "|".join(alts) + r")(?![\w])")


PATS = {n: pattern(n) for n in C}
EXCL = {n: re.compile("|".join(v)) for n, v in EXCLUDE.items() if v}


def flat(text):
    text = text.replace("\u200b", "").replace("\u00ad", "")
    text = re.sub(r"\\([^\w\s])", r"\1", text)
    return re.sub(r"\s+", " ", text)


def split_note(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1).split("\n"), text[m.end():]


def fm_get(fm, key):
    for l in fm:
        if l.startswith(key + ":"):
            v = l[len(key) + 1:].strip()
            try:
                return json.loads(v)
            except ValueError:
                return v
    return None


def scan_text(body):
    parts = re.split(r"(?m)^(## .*)$", body)
    keep = [parts[0]]
    for i in range(1, len(parts), 2):
        if parts[i][3:].strip() not in SKIP_SECTIONS:
            keep.append(parts[i] + "\n" + parts[i + 1])
    t = "\n".join(keep)
    t = re.sub(r"!\[\[[^\]]*\]\]", " ", t)
    t = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", t)
    t = re.sub(r"\[\[([^\]]+)\]\]", r"\1", t)
    return flat(t)


def snippet(text, s, e, width=110):
    a, b = max(0, s - width), min(len(text), e + width)
    while a > 0 and text[a - 1] != " " and s - a < width + 25:
        a -= 1
    while b < len(text) and text[b] != " " and b - e < width + 25:
        b += 1
    q = text[a:s] + "**" + text[s:e] + "**" + text[e:b]
    return ("…" if a > 0 else "") + q.strip() + ("…" if b < len(text) else "")


def md(s):
    s = s.replace("$", r"\$").replace("[[", "[ [").replace("]]", "] ]").replace("<", "&lt;").replace("#", r"\#")
    s = s.replace("|", r"\|").replace("==", "= =").replace("`", "'").replace("%%", "% %").replace("~~", "~ ~").replace("^", r"\^")
    return s


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def fmt_date(d):
    if not d or not isinstance(d, str):
        return ""
    m = re.match(r"(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?$", d)
    if not m:
        return d
    y, mo, da = m.groups()
    if da:
        return f"{int(da)} {MONTHS[int(mo) - 1]} {y}"
    if mo:
        return f"{MONTHS[int(mo) - 1]} {y}"
    return y


def load_sources():
    out = []
    for folder, emoji in SOURCES:
        d = os.path.join(VAULT, folder)
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            if not f.endswith(".md"):
                continue
            name = f[:-3]
            text = open(os.path.join(d, f), encoding="utf-8").read()
            fm, body = split_note(text)
            if folder == "USAID" and fm_get(fm, "type") != "usaid-source":
                continue  # hub and list notes aren't sources
            tags = fm_get(fm, "tied_notes" if folder == "Maps" else "countries") or []
            subj = {re.sub(r"^\[\[|\]\]$", "", x).split("|")[0] for x in tags}
            out.append(dict(name=name, folder=folder, emoji=emoji, title=fm_get(fm, "title") or name, date=fm_get(fm, "date") or "",
                            kind=fm_get(fm, "doc_type") or fm_get(fm, "report_type") or fm_get(fm, "source_kind") or ("Mind map" if folder == "Maps" else ""),
                            subject=subj, text=scan_text(body)))
    return out


def find(src, text=None):
    """country -> (count, first quote, matches)"""
    res = {}
    for n, pat in PATS.items():
        t = src["text"] if text is None else text
        if n in EXCL:
            t = EXCL[n].sub(lambda m: "\u2423" * len(m.group(0)), t)
        ms = list(pat.finditer(t))
        if ms:
            res[n] = (len(ms), snippet(src["text"] if text is None else text, ms[0].start(), ms[0].end()), ms)
    return res


def entry(src, extra=""):
    d = fmt_date(src["date"])
    k = f" — *{src['kind']}*" if src["kind"] else ""
    return f"- {d + ' · ' if d else ''}[[{src['name']}|{src['emoji']} {src['title']}]]{k}{extra}"


def sort_key(src):
    return (src["date"] or "9999", src["title"])


def grouped(srcs, fn):
    lines = []
    for folder, _ in SOURCES:
        g = sorted([s for s in srcs if s["folder"] == folder], key=sort_key)
        if g:
            lines += ["", f"**{GROUP_LABEL[folder]} ({len(g)})**", ""]
            for s in g:
                lines += fn(s)
    return lines


def country_sections(name, subj, ment):
    out = ["## Subject of", f"Notes that are about {name}: tagged with it when they were compiled, or named in the title."]
    if subj:
        out += grouped(subj, lambda s: [entry(s)])
    else:
        out += ["", f"None. No note in the collection is about {name}; it is only mentioned."]
    out += ["", "## Mentioned in", f"Notes that name {name} in their text but are not about it. Each quotes the first mention."]
    if ment:
        def fn(s):
            cnt, q = s["hits"][name][:2]
            return [entry(s, f" · {cnt} mention{'s' if cnt > 1 else ''}"), f"    - {md(q)}"]
        out += grouped(ment, fn)
    else:
        out += ["", "None."]
    return "\n".join(out) + "\n"


def lead(region, n_subj, n_ment):
    return f"> {region}. Subject of {n_subj} note{'s' if n_subj != 1 else ''}; mentioned in {n_ment} other{'s' if n_ment != 1 else ''}."


OLD_SECTIONS = ["Documents", "Mind maps", "Reports", "OIG reports", "Subject of", "Mentioned in"]


def update_country(name, region, subj, ment):
    path = os.path.join(VAULT, "Countries", name + ".md")
    new_note = not os.path.exists(path)
    if new_note:
        fm = ["cssclasses: [\"type-country\"]", "type: \"country\"", f"region: {json.dumps(region)}", "document_count: 0",
              f"tags: {json.dumps(['country', slug(region)])}", f"added: {json.dumps(COMPILED)}", f"compiled: {json.dumps(COMPILED)}"]
        body = f"\n# {E} {name}\n\n{lead(region, 0, 0)}\n"
        text = None
    else:
        text = open(path, encoding="utf-8").read()
        fm, body = split_note(text)
        region = fm_get(fm, "region") or region
    fm = [l for l in fm if not l.startswith(("subject_count:", "mention_count:", "mentioned_in:"))]
    i = next((k for k, l in enumerate(fm) if l.startswith("document_count:")), 2) + 1
    fm[i:i] = [f"subject_count: {len(subj)}", f"mention_count: {len(ment)}",
               "mentioned_in: " + json.dumps([f"[[{s['name']}]]" for s in sorted(ment, key=sort_key)], ensure_ascii=False)]
    body = re.sub(r"(?m)^> [^\n]*?\. (?:Named in \d+ documents?|Subject of \d+ notes?; mentioned in \d+ others?)\.$",
                  lead(region, len(subj), len(ment)), body, count=1)
    # drop the old per-type sections and any previous run's sections, remembering where the first one was
    pats = [re.compile(rf"\n## {re.escape(h)}\n.*?(?=\n## |\Z)", re.S) for h in OLD_SECTIONS]
    starts = [m.start() for p in pats for m in [p.search(body)] if m]
    pos = min(starts) if starts else None
    for p in pats:
        body = p.sub("", body, count=1)
    if pos is None:
        m = re.search(r"\n## ", body)
        pos = m.start() if m else len(body.rstrip())
    sec = country_sections(name, subj, ment)
    body = body[:pos].rstrip("\n") + "\n\n" + sec + body[pos:]
    new = "---\n" + "\n".join(fm) + "\n---\n" + body.rstrip("\n") + "\n"
    if new != text and not DRY:
        open(path, "w", encoding="utf-8", newline="\n").write(new)
    return any(l.startswith("added:") for l in fm), region


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower().replace("&", "")).strip("-")


def update_source(src, mentioned):
    path = os.path.join(VAULT, src["folder"], src["name"] + ".md")
    text = open(path, encoding="utf-8").read()
    fm, body = split_note(text)
    fm = [l for l in fm if not l.startswith("countries_mentioned:")]
    body = re.sub(r"\n## Countries mentioned\n.*?(?=\n## |\Z)", "", body, flags=re.S)
    if mentioned:
        i = next((k for k, l in enumerate(fm) if l.startswith("compiled:")), len(fm))
        fm.insert(i, "countries_mentioned: " + json.dumps([f"[[{n}]]" for n in mentioned], ensure_ascii=False))
        items = [f"[[{n}|{E} {n}]] ({src['hits'][n][0]})" for n in mentioned]
        sec = "\n## Countries mentioned\nNamed in the text but not a subject of this note (number of mentions in brackets).\n\n" + ", ".join(items) + "\n"
        anchors = ["Topics"] if src["folder"] == "Documents" else []
        anchors += ["Line items", "Original document", "Map outline", "Extracted text"]
        for a in anchors:
            m = re.search(rf"\n## {re.escape(a)}\n", body)
            if m:
                body = body[:m.start()] + sec + body[m.start():]
                break
        else:
            body = body.rstrip("\n") + "\n" + sec
    new = "---\n" + "\n".join(fm) + "\n---\n" + body
    if new != text and not DRY:
        open(path, "w", encoding="utf-8", newline="\n").write(new)


def replace_section(text, heading, new, before):
    pat = re.compile(rf"\n## {re.escape(heading)}\n.*?(?=\n## |\Z)", re.S)
    if pat.search(text):
        return pat.sub(lambda m: "\n" + new.rstrip("\n") + "\n", text, count=1)
    i = text.index(f"\n## {before}\n")
    return text[:i] + "\n" + new.rstrip("\n") + "\n" + text[i:]


def update_home_readme(stats, n_new, n_src):
    by_region = collections.defaultdict(list)
    for n, (region, ns, nm) in stats.items():
        by_region[region].append((n, ns, nm))
    lines = ["## Countries by region",
             f"Every country named in the collection ({len(stats)}). Numbers: notes it is the subject of / notes that only mention it. "
             "Each country note splits its sources into **Subject of** and **Mentioned in**.", ""]
    for r in REGIONS:
        xs = sorted(by_region.get(r, []), key=lambda x: (-x[1], -x[2], x[0]))
        if xs:
            lines.append(f"- **{r}:** " + ", ".join(f"[[{n}|{E} {n}]] ({ns}/{nm})" for n, ns, nm in xs))
    p = os.path.join(VAULT, "Home.md")
    t = open(p, encoding="utf-8").read()
    t = re.sub(r"- 🟢 Countries \(\d+\)", f"- 🟢 Countries ({len(stats)})", t, count=1)
    t = replace_section(t, "Countries by region", "\n".join(lines) + "\n", "Document types")
    if not DRY:
        open(p, "w", encoding="utf-8", newline="\n").write(t)
    p = os.path.join(VAULT, "README.md")
    t = open(p, encoding="utf-8").read()
    t = re.sub(r"(?m)^- `Countries/`: .*$",
               "- `Countries/`: every country named anywhere in the collection, grouped by region on [[Home]]. Each note splits its sources into \"Subject of\" and \"Mentioned in\" (see Countries group below).", t, count=1)
    sec = f"""## Countries group
- Criterion: presence of the name. On 4 Dec 2026 the text of every Documents, OIG Reports, Reports and Maps note ({n_src} notes: summaries, findings, extracted text and map outlines, not the generated link sections) was searched for every country's name and common aliases (Myanmar for Burma, Czechia for the Czech Republic, Türkiye for Turkey, U.S. for the United States, Britain and UK for the United Kingdom, and so on). {n_new} countries that were named but had no note got one (they have an `added` property), for {len(stats)} in all.
- Each country note has two sections:
    - **Subject of**: notes that are about the country. These are the notes tagged with it when they were compiled (`countries` on documents, OIG reports and reports; `tied_notes` on mind maps) and the notes whose title names it (this catches notes about countries that had no note to tag at the time, such as the OIG audits of West Bank and Gaza). They replace the old Documents, Mind maps, Reports and OIG reports sections on country notes.
    - **Mentioned in**: notes that name the country in their text but aren't tagged with it. Each entry gives the number of mentions and quotes the first one, with the name in bold.
- Country notes have `subject_count`, `mention_count` and `mentioned_in` properties. `document_count` still counts only the documents the country is the subject of. Source notes have a `countries_mentioned` property and a "Countries mentioned" section next to their tags.
- Only the country's name counts, not adjectives ("Finnish", "Irish") or cities. A mention can be incidental (a citation, a list of NATO members, a publication's name such as the South China Morning Post); the quote shows which.
- Ambiguous names: Georgia skips clear U.S.-state contexts (see [[Georgia (U.S. state)]]); "Northern Ireland" doesn't count for Ireland, "New Mexico" for Mexico, "South Sudan" for Sudan or "Niger Delta" for Niger. A bare "Korea" counts as South Korea and a bare "Congo" as the Democratic Republic of the Congo. Matches of names that are also people's names or other places were checked by hand, and false ones are excluded in the script: Rep. Jim Jordan and other people named Jordan, the author Nick Monaco, Antigua (Guatemala), U.S.-state lists that include Georgia. "Lake Chad" counts for Chad.
- West Bank and Gaza (also matched as Palestine, Gaza and West Bank), Kosovo, Taiwan and Vatican City have notes; territories and cities (Hong Kong, Puerto Rico, Greenland) don't.
- The "Passing mentions (not tagged)" lists on OIG report, report and map notes were written before the new country notes existed; the "Countries mentioned" section on those notes supersedes them for countries.
- `_Sources/Scripts/add_countries.py` builds all of this and is safe to re-run. Run it after the other `add_*.py` scripts (add_oig.py and add_reports.py re-add their own sections to country notes) and before add_line_items.py. `--report` prints every match of the ambiguous names for checking.
"""
    t = replace_section(t, "Countries group", sec, "Maps group")
    if not DRY:
        open(p, "w", encoding="utf-8", newline="\n").write(t)


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    srcs = load_sources()
    for s in srcs:
        s["hits"] = find(s)
        s["subject"] = (s["subject"] & set(C)) | (set(find(s, flat(s["title"]))) - {"United States"})  # tagged, or named in the title ("U.S." in titles is an adjective)
    if REPORT:
        only = [a for a in sys.argv[2:] if not a.startswith("--")] or REVIEW
        for n in only:
            print(f"=== {n}")
            for s in srcs:
                if n in s["hits"]:
                    for m in s["hits"][n][2]:
                        t = s["text"]
                        print(f"  [{s['folder'][:3]}] {s['name'][:60]} :: {t[max(0, m.start() - 70):m.end() + 70]}")
        return
    existing = {f[:-3] for f in os.listdir(os.path.join(VAULT, "Countries")) if f.endswith(".md")}
    stats, n_new = {}, 0
    named = set()
    for s in srcs:
        named |= set(s["hits"]) | (s["subject"] & set(C))
    for n in existing - set(C):
        print("WARNING: country note not in table:", n)
    for n in sorted(named | existing):
        if n not in C:
            continue
        subj = [s for s in srcs if n in s["subject"]]
        ment = [s for s in srcs if n in s["hits"] and n not in s["subject"]]
        is_new, region = update_country(n, C[n][0], subj, ment)
        n_new += is_new
        stats[n] = (region, len(subj), len(ment))
        if is_new and "--verbose" in sys.argv:
            print(f"new: {n} ({region}) mentioned in {len(ment)}")
    for s in srcs:
        update_source(s, sorted(n for n in s["hits"] if n not in s["subject"]))
    update_home_readme(stats, n_new, len(srcs))
    print(f"{len(stats)} countries, {n_new} added by this script, {sum(1 for s in srcs if any(n not in s['subject'] for n in s['hits']))} sources with mentions")


if __name__ == "__main__":
    main()
