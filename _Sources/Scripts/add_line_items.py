"""Line Items group: one note per monetary item (an amount of money and what it was for) found in the collection.

A "line item" here is a research flag, not a financial record: it tells a reader that a note discusses money,
says what the money was (planned, requested, awarded, spent, estimated, a context figure, a claim...), who and
where it concerns, and links back to every note that mentions it. No totals are calculated.

Input: the hand-curated catalogue in _Sources/Scripts/line_items/*.txt, read in file-name order. Each item is a
block that starts with "## <subject>" and has "key: value" lines:

    amount:  the amount as the source writes it (several may be joined with ";")
    status:  what state the money is in, starting with a plain word (Planned, Requested, Awarded, Spent, ...)
    kind:    one of KINDS below
    place:   optional label for the note title; otherwise built from "where"
    where:   countries or regions, ";"-separated (vault notes are linked, anything else is plain text)
    who:     people, organizations, media, platforms or institutions, ";"-separated (linked where a note exists)
    topics:  vault topic notes, ";"-separated
    when:    period, free text
    what:    one or two sentences on what the money was for
    src:     <source note name> :: <text to find in it>   (the first and main source)
    also:    <source note name> :: <text to find in it>   (repeatable; other places the same item is mentioned)

Source notes are looked up in Documents, OIG Reports, Maps, Reports and USAID. The quote shown for each source is the
sentence (or nearby text) around the "text to find"; the script stops with an error if that text is missing, so
every link is checked against the source.

Writes one 💲 note per item in "Line Items/", a "Line Items Index" note, a `line_items` property and a "Line items"
section on every source note and on every linked people, organization, country, topic, media, state, social media,
financial institution and university note. Also updates Home, README, the type-colors CSS snippet and the graph
color group.

Safe to re-run: it deletes and rewrites the Line Items folder and replaces its own sections. Run it after the other
add_*.py scripts. Usage: python -I add_line_items.py <vault folder> [--dry]
"""
import collections, glob, json, os, re, sys

VAULT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(os.path.dirname(__file__), "..", ".."))
DRY = "--dry" in sys.argv
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "line_items")
FOLDER = "Line Items"
LDIR = os.path.join(VAULT, FOLDER)
INDEX = "Line Items Index"
COMPILED = "2026-12-04"
COLOR = "#ec4899"
E = "💲"
SOURCE_FOLDERS = ["Documents", "OIG Reports", "Maps", "Reports", "USAID"]
ENTITY_FOLDERS = ["People", "Organizations", "Countries", "Topics", "Media", "States", "Social Media", "Financial Institutions", "Universities"]
EMOJI = {"Documents": "🟠", "People": "🔴", "Organizations": "🔵", "Countries": "🟢", "Topics": "🟣", "Maps": "⚪",
         "Universities": "🎓", "Reports": "📑", "OIG Reports": "🔍", "Media": "📰", "States": "🗽",
         "Financial Institutions": "🏦", "Social Media": "📱", "USAID": "🏛️", FOLDER: E}
KINDS = ["USAID program or award", "USAID budget, request or allocation", "USAID communications campaign",
         "Tech platform or private-sector funding", "U.S. government appropriation", "Other government or donor funding",
         "Oversight finding", "Fraud, settlement or recovery", "Table of figures", "Cost or price reference",
         "Context figure", "Claim in mind map or report"]
KIND_NOTES = {
    "USAID program or award": "USAID activities, awards and initiatives, with their award or estimated value.",
    "USAID budget, request or allocation": "Money USAID planned, requested, allocated or had available, including internal funding asks.",
    "USAID communications campaign": "Spending on USAID's own reputation and strategic communications campaigns (mostly Information Resilience Council work).",
    "Tech platform or private-sector funding": "Money from or through tech platforms and other companies: ad credits, grants, co-funding.",
    "U.S. government appropriation": "Appropriations, budgets and program values of the U.S. Government as a whole, or of agencies other than USAID.",
    "Other government or donor funding": "Money from foreign governments, the EU, multilateral funds and other donors.",
    "Oversight finding": "Amounts in OIG audit, evaluation and advisory findings: assets, questioned costs, unsupported balances, payments.",
    "Fraud, settlement or recovery": "Fraud losses, diversions, settlements, recoveries, suspensions and rewards.",
    "Table of figures": "A table of figures in one source, catalogued as a whole. Text extraction often lost the table's labels; check the original.",
    "Cost or price reference": "Prices, fees and regulatory dollar thresholds.",
    "Context figure": "Figures that are not spending by USAID or the U.S. Government: economic data, research estimates, foreign-government spending.",
    "Claim in mind map or report": "Figures in the mind maps and threat reports. These are the authors' claims or copied material; check them independently.",
}


# ---------------------------------------------------------------------------- parsing
def parse():
    items = []
    for path in sorted(glob.glob(os.path.join(DATA, "*.txt"))):
        cur = None
        for n, line in enumerate(open(path, encoding="utf-8"), 1):
            line = line.rstrip("\n")
            if not line.strip() or line.startswith("#") and not line.startswith("## "):
                continue
            if line.startswith("## "):
                cur = {"subject": line[3:].strip(), "also": [], "file": os.path.basename(path), "line": n}
                items.append(cur)
                continue
            k, _, v = line.partition(":")
            k, v = k.strip(), v.strip()
            if cur is None or not _:
                raise SystemExit(f"{path}:{n}: can't parse {line!r}")
            if k == "also":
                cur["also"].append(v)
            elif k in cur:
                raise SystemExit(f"{path}:{n}: duplicate field {k!r}")
            else:
                cur[k] = v
    for it in items:
        where = f"{it['file']}:{it['line']} ({it['subject']})"
        for req in ("amount", "status", "kind", "src"):
            if not it.get(req):
                raise SystemExit(f"{where}: missing {req}")
        if it["kind"] not in KINDS:
            raise SystemExit(f"{where}: unknown kind {it['kind']!r}")
        unknown = set(it) - {"subject", "also", "file", "line", "amount", "status", "kind", "place", "where", "who", "topics", "when", "what", "src"}
        if unknown:
            raise SystemExit(f"{where}: unknown fields {unknown}")
        for k in ("where", "who", "topics"):
            it[k] = [x.strip() for x in it.get(k, "").split(";") if x.strip()]
    return items


# ---------------------------------------------------------------------------- vault lookups
def note_index():
    idx = {}
    for folder in SOURCE_FOLDERS + ENTITY_FOLDERS:
        d = os.path.join(VAULT, folder)
        for f in os.listdir(d):
            if f.endswith(".md"):
                idx.setdefault(f[:-3], folder)
    return idx


def flat(text):
    """Text as a reader sees it: unescaped, one line, single spaces."""
    text = text.replace("\u200b", "").replace("\u00ad", "")
    text = re.sub(r"\\([^\w\s])", r"\1", text)
    return re.sub(r"\s+", " ", text)


BODY_CACHE = {}


def source_body(name, folder):
    if name not in BODY_CACHE:
        t = open(os.path.join(VAULT, folder, name + ".md"), encoding="utf-8").read()
        m = re.match(r"---\n.*?\n---\n", t, re.S)
        body = t[m.end():] if m else t
        body = re.sub(r"\n## Line items\n.*?(?=\n## |\Z)", "\n", body, flags=re.S)
        body = re.sub(r"\n## Original document\n.*?(?=\n## |\Z)", "\n", body, flags=re.S)
        BODY_CACHE[name] = flat(body)
    return BODY_CACHE[name]


def quote(name, folder, key):
    body = source_body(name, folder)
    k = flat(key).strip()
    i = body.find(k)
    if i < 0:
        i = body.lower().find(k.lower())
    if i < 0:
        return None
    j = i + len(k)
    # extend back to the start of the sentence, at most 260 characters
    lo = max(0, i - 260)
    starts = [m.end() for m in re.finditer(r"(?:[.!?][\"”)]?\s|\*\*\s|—\s|\|\s)", body[lo:i])]
    s = lo + starts[-1] if starts else lo
    if not starts and lo > 0:
        s = body.find(" ", s) + 1
    # extend forward to the end of the sentence, at most 260 characters
    m = re.search(r"[.!?][\"”)]?(?=\s|$)|\s\*\*|\s—\s", body[j:j + 260])
    e = j + m.end() if m else min(len(body), j + 200)
    if not m and e < len(body):
        e = body.rfind(" ", j, e) if body.rfind(" ", j, e) > j else e
    # a very short sentence ("$300 m.") needs the one before it for context
    if e - s < 70 and len(starts) >= 2:
        s = lo + starts[-2]
    q = body[s:e].strip(" |#*-")
    if len(q) > 480:
        a = max(0, i - s - 200)
        q = q[a:a + 480]
        q = ("…" if a else "") + q.strip() + "…"
    else:
        q = ("…" if s > lo and not starts else "") + q + ("…" if not m else "")
    return q


def md_escape(s):
    s = s.replace("\\", "\\\\")
    for ch in "$*_[]`<>~=":
        s = s.replace(ch, "\\" + ch)
    return s


def table_escape(s):
    return s.replace("|", "\\|")


def fname_amount(a):
    a = a.split(";")[0]
    a = re.sub(r"\s*\(.*$", "", a).strip()
    a = re.split(r"\s+for\s+", a)[0]
    a = re.sub(r"\bUS\s?\$\s?|\bUSD\s*\$\s*|\$\s?", "USD ", a)
    a = a.replace("€", "EUR ").replace("£", "GBP ").replace("¥", "JPY/CNY ").replace("₹", "INR ").replace("₽", "RUB ").replace("₩", "KRW ").replace("₣", "CHF ").replace("₿", "BTC ")
    a = re.sub(r"\bUSD\s+USD\b", "USD", a)
    a = re.sub(r"\s+", " ", a).strip()
    return a


def safe(s):
    s = re.sub(r'[\\/:*?"<>|#^\[\]]', "-", s)
    s = re.sub(r"\s+", " ", s).strip(" .-")
    return s


def place_label(it):
    if it.get("place"):
        return it["place"]
    w = it["where"]
    if not w:
        return "Unspecified"
    if len(w) == 1:
        return w[0]
    if len(w) == 2:
        return f"{w[0]} and {w[1]}"
    return "Multiple countries"


def link(name, idx, table=False, alias=None):
    folder = idx.get(name)
    if not folder:
        return md_escape(name)
    bar = "\\|" if table else "|"
    return f"[[{name}{bar}{EMOJI[folder]} {alias or name}]]"


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ---------------------------------------------------------------------------- build
def build(items, idx):
    titles = collections.Counter()
    errors = []
    for it in items:
        base = safe(f"Line Item - {it['subject']} ({fname_amount(it['amount'])}) - {place_label(it)}")
        if len(base) > 180:
            base = safe(f"Line Item - {it['subject']} ({fname_amount(it['amount'])})")[:180]
        titles[base] += 1
        it["title"] = base if titles[base] == 1 else f"{base} ({titles[base]})"
        refs = []
        for role, spec in [("src", it["src"])] + [("also", a) for a in it["also"]]:
            name, sep, key = spec.partition("::")
            name, key = name.strip(), key.strip()
            folder = idx.get(name)
            if not sep or not key:
                errors.append(f"{it['file']}:{it['line']} {it['subject']}: bad source spec {spec!r}")
                continue
            if folder not in SOURCE_FOLDERS:
                errors.append(f"{it['file']}:{it['line']} {it['subject']}: no source note {name!r}")
                continue
            q = quote(name, folder, key)
            if q is None:
                errors.append(f"{it['file']}:{it['line']} {it['subject']}: {key!r} not found in {name!r}")
                continue
            refs.append({"role": role, "name": name, "folder": folder, "quote": q})
        it["refs"] = refs
        for k in ("who", "topics"):
            for x in it[k]:
                if k == "topics" and idx.get(x) != "Topics":
                    errors.append(f"{it['file']}:{it['line']} {it['subject']}: topic {x!r} has no note")
    if errors:
        raise SystemExit("\n".join(errors))
    return items


def note_text(it, idx):
    srcs = list(dict.fromkeys(r["name"] for r in it["refs"]))
    ents = [x for x in it["where"] + it["who"] + it["topics"] if idx.get(x) in ENTITY_FOLDERS]
    fm = {
        "cssclasses": ["type-line-item"], "type": "line-item", "title": it["title"],
        "amount": it["amount"], "status": it["status"], "kind": it["kind"],
        "where": [f"[[{x}]]" if idx.get(x) else x for x in it["where"]] or None,
        "who": [f"[[{x}]]" if idx.get(x) else x for x in it["who"]] or None,
        "topics": [f"[[{x}]]" for x in it["topics"]] or None,
        "period": it.get("when"),
        "sources": [f"[[{s}]]" for s in srcs],
        "source_count": len(srcs),
        "tags": ["line-item", f"line-item/{slug(it['kind'])}"],
        "compiled": COMPILED,
    }
    out = ["---"] + [f"{a}: {json.dumps(b, ensure_ascii=False)}" for a, b in fm.items() if b not in ("", None, [])] + ["---", ""]
    head = f"Line Item: {it['subject']} ({it['amount'].split(';')[0].strip()}) - {place_label(it)}"
    out += [f"# {E} {md_escape(head)}", ""]
    lead = f"> **Line item:** {md_escape(it['amount'])}. **Status:** {md_escape(it['status'])}."
    if it.get("what"):
        lead += f" {md_escape(it['what'])}"
    out += [lead, "", "| Field | Value |", "|---|---|",
            f"| Amount | {table_escape(md_escape(it['amount']))} |",
            f"| Status | {table_escape(md_escape(it['status']))} |",
            f"| Kind | {table_escape(it['kind'])} |"]
    if it["where"]:
        out.append(f"| Where | {', '.join(link(x, idx, True) for x in it['where'])} |")
    if it["who"]:
        out.append(f"| Who | {', '.join(link(x, idx, True) for x in it['who'])} |")
    if it.get("when"):
        out.append(f"| When | {table_escape(md_escape(it['when']))} |")
    if it["topics"]:
        out.append(f"| Topics | {', '.join(link(x, idx, True) for x in it['topics'])} |")
    out.append(f"| Mentioned in | {len(srcs)} note{'s' if len(srcs) != 1 else ''} |")
    main = it["refs"][0]
    out += ["", "## Source", f"- {link(main['name'], idx)}: “{md_escape(main['quote'])}”"]
    also = it["refs"][1:]
    if also:
        out += ["", "## Also mentioned in",
                "Other passages that give this item, as identified when the catalogue was compiled. Figures can differ between drafts and reports; the quotes show each one as written."]
        for r in also:
            same = " (same note)" if r["name"] == main["name"] else ""
            out.append(f"- {link(r['name'], idx)}{same}: “{md_escape(r['quote'])}”")
    out += ["", "## About line items",
            f"Line items flag a passage that discusses money and say what that money is. They are a research aid, not financial records: amounts are copied as written, not converted, added up or checked against accounts. See [[{INDEX}|{E} {INDEX}]]."]
    return "\n".join(out) + "\n", ents, srcs


def index_text(items, idx):
    by_kind = collections.defaultdict(list)
    for it in items:
        by_kind[it["kind"]].append(it)
    srcs = {r["name"] for it in items for r in it["refs"]}
    out = ["---", 'cssclasses: ["type-line-item"]', 'type: "line-item-index"', f"line_item_count: {len(items)}",
           'tags: ["line-item", "index"]', f'compiled: "{COMPILED}"', "---", "",
           f"# {E} Line Items Index", "",
           f"> {len(items)} line items: every passage in the collection that names an amount of money, catalogued by what the money is. They are drawn from {len(srcs)} notes. Each line item says what state the money is in (planned, requested, awarded, spent, estimated and so on), who and where it concerns, and links to every note that mentions it.", "",
           "Line items are a research aid for finding money in the collection. They are not financial records, and no totals are calculated. Amounts are copied as the sources write them.", "",
           "## By kind"]
    for k in KINDS:
        if by_kind.get(k):
            out.append(f"- [[#{k}]] ({len(by_kind[k])}): {KIND_NOTES[k]}")
    for k in KINDS:
        lst = by_kind.get(k)
        if not lst:
            continue
        out += ["", f"## {k}", KIND_NOTES[k], ""]
        groups = collections.defaultdict(list)
        for it in lst:
            groups[place_label(it)].append(it)
        for place in sorted(groups, key=lambda p: (p in ("Global", "Unspecified"), p.lower())):
            out.append(f"**{md_escape(place)}**")
            for it in sorted(groups[place], key=lambda x: x["subject"].lower()):
                out.append(f"- [[{it['title']}|{E} {it['subject']}]]: {md_escape(it['amount'])} · {md_escape(it['status'])}")
            out.append("")
    return "\n".join(out).rstrip() + "\n"


# ---------------------------------------------------------------------------- ties on existing notes
def split_note(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1).split("\n"), text[m.end():]


def li_line(it):
    return f"- [[{it['title']}|{E} {it['subject']}]]: {md_escape(it['amount'])} · {md_escape(it['status'])}"


def update_note(path, its, source):
    text = open(path, encoding="utf-8").read()
    fm, body = split_note(text)
    fm = [l for l in fm if not l.startswith("line_items:")]
    body = re.sub(r"\n## Line items\n.*?(?=\n## |\Z)", "", body, flags=re.S)
    if its:
        idx = next((i for i, l in enumerate(fm) if l.startswith("compiled:")), len(fm))
        fm.insert(idx, "line_items: " + json.dumps([f"[[{it['title']}]]" for it in its], ensure_ascii=False))
        intro = ("Amounts of money in this note, each catalogued as a line item." if source
                 else "Line items (amounts of money in the collection) that concern this note.")
        sec = "\n".join(["", "## Line items", intro, ""] + [li_line(it) for it in its]) + "\n"
        anchors = [m.start() for h in ("Original document", "Map outline", "Extracted text") for m in re.finditer(rf"\n## {re.escape(h)}\n", body)]
        if source and anchors:
            i = min(anchors)
            body = body[:i] + sec + body[i:]
        else:
            body = body.rstrip() + "\n" + sec
    new = "---\n" + "\n".join(fm) + "\n---\n" + body
    if new != text and not DRY:
        open(path, "w", encoding="utf-8", newline="\n").write(new)


def replace_section(text, heading, new, before):
    pat = re.compile(rf"\n## {re.escape(heading)}\n.*?(?=\n## |\Z)", re.S)
    if pat.search(text):
        return pat.sub(lambda m: "\n" + new.rstrip("\n") + "\n", text, count=1)
    i = text.index(f"\n## {before}\n")
    return text[:i] + "\n" + new.rstrip("\n") + "\n" + text[i:]


def home_section(items, n_src):
    cnt = collections.Counter(it["kind"] for it in items)
    lines = ["## Line items",
             f"{len(items)} {E} line items catalogue every passage in the collection that names an amount of money: what the money is (planned, requested, awarded, spent, estimated, a context figure or a claim), who and where it concerns, and links to the {n_src} notes that mention it. "
             f"They are a research aid, not financial records; no totals are calculated. Start at [[{INDEX}|{E} {INDEX}]]. Source, country, organization, people and topic notes list their line items in a Line items section.", ""]
    lines.append(" · ".join(f"{k} ({cnt[k]})" for k in KINDS if cnt[k]))
    return "\n".join(lines) + "\n"


def readme_section(items, n_src, n_ent):
    cnt = collections.Counter(it["kind"] for it in items)
    kinds = "\n".join(f"    - {k} ({cnt[k]}): {KIND_NOTES[k]}" for k in KINDS if cnt[k])
    return f"""## Line items group
- `{FOLDER}/` holds {len(items)} {E} line item notes (pink, `{COLOR}`) and the [[{INDEX}]], added on 4 Dec 2026. A line item flags a passage that discusses money and says what that money is. It is a research aid for moving through the collection, not a financial record: amounts are copied as written, never converted or added up.
- Each note's title gives the subject, the amount (with the currency written as a code, e.g. `USD 15 million`, because Obsidian reads `$...$` as math) and the place. The note gives the amount as written, its **status** (planned, requested, allocated, awarded, obligated, spent, estimated, reported, questioned, claimed and so on), its **kind**, who and where it concerns, the period, a short description, the source passage quoted, and "Also mentioned in" quotes from the other notes that give the same item.
- Kinds:
{kinds}
- Scope: every currency amount (\\$, €, £, ¥, ₹, ₽, ₩, ₣/CHF, ₿, and USD/EUR/GBP written out) in the text of Documents, OIG Reports, Maps, Reports and the USAID group sources was read in context and catalogued. Amounts that the Media, Social Media, States and Financial Institutions notes quote from those sources are covered by the source's line item. Two OCR artifacts that only look like amounts ("\\$38 AM", "US£ 6l") are left out.
- One line item per item, not per mention: where several documents give the same program or budget, they are listed under "Also mentioned in". Repeated amounts that are different items (two separate \\$6 million programs, say) get separate line items. Where sources disagree on a figure (a program given as \\$6.5 million in one memo and \\$7.5 million in another), both are quoted.
- Large tables (financial statements, asset inventories, award lists by country) are catalogued as one "Table of figures" line item each, because text extraction lost most of their row and column labels. Use the original PDF for those.
- Statuses and descriptions were written by Claude from the source passages and can contain mistakes; check the quoted passage and the original before relying on one.
- {n_src} source notes and {n_ent} people, organization, country, topic, media, platform and institution notes have a `line_items` property and a "Line items" section. On source notes the section sits above the original document.
- `_Sources/Scripts/add_line_items.py` builds all of this from the catalogue in `_Sources/Scripts/line_items/*.txt` and is safe to re-run. It checks that every quoted passage is still in its source. Run it after the other `add_*.py` scripts, which rewrite notes it adds sections to.
"""


def update_home_readme(items, n_src, n_ent):
    p = os.path.join(VAULT, "Home.md")
    t = open(p, encoding="utf-8").read()
    t = re.sub(r"\n- 💲 Line items \(\d+\)", "", t)
    t = re.sub(r"(- 🔍 OIG reports \(\d+\)\n)", lambda m: m.group(1) + f"- {E} Line items ({len(items)})\n", t, count=1)
    t = replace_section(t, "Line items", home_section(items, n_src), "Media")
    if not DRY:
        open(p, "w", encoding="utf-8", newline="\n").write(t)
    p = os.path.join(VAULT, "README.md")
    t = open(p, encoding="utf-8").read()
    t = t.replace(f" · {E} Line items", "").replace("🔍 OIG reports · ", f"🔍 OIG reports · {E} Line items · ", 1)
    t = replace_section(t, "Line items group", readme_section(items, n_src, n_ent), "Media group")
    if not DRY:
        open(p, "w", encoding="utf-8", newline="\n").write(t)


def update_css_graph():
    p = os.path.join(VAULT, ".obsidian", "snippets", "type-colors.css")
    css = open(p, encoding="utf-8").read()
    if ".type-line-item" not in css:
        c = COLOR
        css = css.rstrip() + f"""

/* Line items (pink) */
.type-line-item {{ --tc: {c}; }}
.type-line-item .inline-title,
.type-line-item h1, .type-line-item h2, .type-line-item h3,
.type-line-item .cm-header {{ color: {c}; }}
.type-line-item h1, .type-line-item h2 {{ border-bottom: 2px solid {c}55; padding-bottom: 2px; }}
.type-line-item blockquote, .type-line-item .cm-quote {{ border-left: 4px solid {c}; }}
.type-line-item th {{ background: {c}22; border-bottom: 2px solid {c}; }}
.type-line-item .metadata-container {{ border-left: 4px solid {c}; padding-left: 8px; }}
.nav-folder-title[data-path="{FOLDER}"] .nav-folder-title-content {{ color: {c}; font-weight: 600; }}
.nav-file-title[data-path^="{FOLDER}/"] {{ border-left: 3px solid {c}; border-radius: 0; }}
.nav-file-title[data-path^="{FOLDER}/"] .nav-file-title-content {{ color: {c}; }}
"""
        if not DRY:
            open(p, "w", encoding="utf-8", newline="\n").write(css)
    p = os.path.join(VAULT, ".obsidian", "graph.json")
    g = json.load(open(p, encoding="utf-8"))
    q = f'path:"{FOLDER}"'
    if not any(x.get("query") == q for x in g.get("colorGroups", [])):
        g.setdefault("colorGroups", []).append({"query": q, "color": {"a": 1, "rgb": int(COLOR[1:], 16)}})
        if not DRY:
            open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(g, indent=2))


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    idx = note_index()
    items = build(parse(), idx)
    notes = {}
    ties = collections.defaultdict(list)       # note name -> items
    src_names = set()
    for it in items:
        text, ents, srcs = note_text(it, idx)
        notes[it["title"]] = text
        for s in srcs:
            ties[s].append(it)
            src_names.add(s)
        for e in dict.fromkeys(ents):
            ties[e].append(it)
    if not DRY:
        if os.path.isdir(LDIR):
            for f in os.listdir(LDIR):
                if f.endswith(".md"):
                    os.remove(os.path.join(LDIR, f))
        os.makedirs(LDIR, exist_ok=True)
        for title, text in notes.items():
            open(os.path.join(LDIR, title + ".md"), "w", encoding="utf-8", newline="\n").write(text)
        open(os.path.join(LDIR, INDEX + ".md"), "w", encoding="utf-8", newline="\n").write(index_text(items, idx))
    n_ent = 0
    for folder in SOURCE_FOLDERS + ENTITY_FOLDERS:
        d = os.path.join(VAULT, folder)
        for f in os.listdir(d):
            if not f.endswith(".md"):
                continue
            name, p = f[:-3], os.path.join(d, f)
            if idx.get(name) != folder:
                continue
            had = "\nline_items:" in open(p, encoding="utf-8").read().split("\n---", 1)[0]
            if name in ties or had:
                its = sorted(dict((id(x), x) for x in ties.get(name, [])).values(), key=lambda x: (KINDS.index(x["kind"]), x["subject"].lower()))
                update_note(p, its, folder in SOURCE_FOLDERS)
                if its and folder in ENTITY_FOLDERS:
                    n_ent += 1
    update_home_readme(items, len(src_names), n_ent)
    update_css_graph()
    cnt = collections.Counter(it["kind"] for it in items)
    print(json.dumps({"line_items": len(items), "source_notes": len(src_names), "entity_notes": n_ent,
                      "by_kind": {k: cnt[k] for k in KINDS}, "dry_run": DRY}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
