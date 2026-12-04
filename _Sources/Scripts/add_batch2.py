"""Add the second batch of PDFs (211 files, added 3 Dec 2026) to the vault.

What it does, in order:
  1. Renames each new PDF in _Sources/PDFs from its original name to the vault's
     `<slug>-<first 12 hex of sha256>.pdf` convention (skipped if already renamed).
  2. Extracts the text (pdftotext; cached Windows OCR text for pages with no text layer)
     and writes one note per PDF in Documents/, using the metadata in batch2_data.json.
  3. Creates People, Organizations and Countries notes that don't exist yet.
  4. Rebuilds the generated sections (document lists and co-occurrence lists, counts,
     first/last dates) of every person, organization, country and topic note from the
     frontmatter of all Documents notes. Sections added by the add_*.py scripts are kept.
  5. Regenerates Timeline.md and the generated sections of Home.md.

Safe to re-run. Run the other add_*.py scripts afterwards (reports, states, media,
financial, social, then oig) so the new documents get their sections too.

Usage:  python -I _Sources/Scripts/add_batch2.py [vault]   (add --dry to only report)
"""
import collections, glob, hashlib, json, os, re, subprocess, sys

VAULT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(os.path.dirname(__file__), "..", ".."))
DRY = "--dry" in sys.argv
DATA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch2_data.json"), encoding="utf-8"))
COMPILED = DATA["added"]
PDFDIR = os.path.join(VAULT, "_Sources", "PDFs")
MONS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
CORE = ("People", "Organizations", "Countries", "Topics")
FOLDERS = ["People", "Organizations", "Countries", "Topics", "Media", "Social Media", "Financial Institutions",
           "Universities", "States", "Documents", "Maps", "Reports", "OIG Reports"]


def disp(d):
    if not d:
        return "Undated"
    p = d.split("-")
    if len(p) == 3:
        return f"{int(p[2])} {MONS[int(p[1]) - 1]} {p[0]}"
    if len(p) == 2:
        return f"{MONS[int(p[1]) - 1]} {p[0]}"
    return p[0]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def fm_parse(t):
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    d = {}
    for line in m.group(1).split("\n"):
        if ": " in line:
            k, v = line.split(": ", 1)
            try:
                d[k] = json.loads(v)
            except ValueError:
                d[k] = v
    return d


def unlink(x):
    return x[2:-2] if x.startswith("[[") else x


def q(v):
    return json.dumps(v, ensure_ascii=False)


def write(p, text):
    if DRY:
        return
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(text)


# ---------------------------------------------------------------- 1. rename PDFs
def rename_pdfs():
    n = 0
    for d in DATA["documents"]:
        src, dst = os.path.join(PDFDIR, d["original_filename"]), os.path.join(PDFDIR, d["source_file"])
        if os.path.exists(dst):
            continue
        if not os.path.exists(src):
            raise SystemExit(f"missing PDF: {d['original_filename']}")
        assert hashlib.sha256(open(src, "rb").read()).hexdigest()[:12] == d["sha12"], src
        if not DRY:
            os.rename(src, dst)
        n += 1
    print(f"renamed {n} PDFs")


# ---------------------------------------------------------------- 2. document notes
def extract(d):
    p = os.path.join(PDFDIR, d["source_file"] if os.path.exists(os.path.join(PDFDIR, d["source_file"])) else d["original_filename"])
    raw = subprocess.run(["pdftotext", "-enc", "UTF-8", p, "-"], capture_output=True).stdout.decode("utf-8", "replace")
    pages = raw.split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    ocr = DATA["ocr"].get(d["sha12"], {})
    out = []
    for i, pg in enumerate(pages):
        o = ocr.get(str(i + 1))
        if len(pg.strip()) < 40 and o and len(o.strip()) > len(pg.strip()):
            out.append((o, True))
        else:
            out.append((pg, False))
    return out


def clean_page(t):
    lines = []
    for line in t.replace("\r", "").split("\n"):
        line = line.rstrip()
        if re.match(r"^\s*#", line) or re.match(r"^\s*[-=_*]{2,}\s*$", line) or re.match(r"^\s*>", line):
            line = "\\" + line.lstrip()
        lines.append(line)
    t = "\n".join(lines).strip("\n")
    return re.sub(r"\n{3,}", "\n\n", t)


def note_name(title):
    return re.sub(r'[\\/:*?"<>|#^\[\]]', "-", title)


class Labels:
    def __init__(self):
        self.path, self.cache = {}, {}
        for f in FOLDERS:
            for p in glob.glob(os.path.join(VAULT, f, "*.md")):
                self.path.setdefault(os.path.basename(p)[:-3], p)

    def label(self, n, default_emoji="🔵"):
        if n not in self.cache:
            p = self.path.get(n)
            lab = f"{default_emoji} {n}"
            if p:
                m = re.search(r"^# (.+)$", open(p, encoding="utf-8").read(), re.M)
                if m:
                    lab = m.group(1).strip()
            self.cache[n] = lab
        return self.cache[n]

    def link(self, n, emoji="🔵"):
        return f"[[{n}|{self.label(n, emoji)}]]"


def write_documents(L):
    by_sha = {d["sha12"]: d for d in DATA["documents"]}
    rel = collections.defaultdict(list)
    for r in DATA["related"]:
        rel[r["a"]].append((r["b"], r["a_in_b"], r["b_in_a"]))
        rel[r["b"]].append((r["a"], r["b_in_a"], r["a_in_b"]))
    for d in DATA["documents"]:
        name = note_name(d["title"])
        pages = extract(d)
        n_ocr = sum(1 for _, o in pages if o)
        method = "PDF text layer" + (f" + OCR ({n_ocr} page{'s' if n_ocr != 1 else ''})" if n_ocr else "")
        fm = [("cssclasses", ["type-document"]), ("type", "document"), ("title", d["title"]), ("date", d["date"]),
              ("doc_type", d["doc_type"]), ("people", [f"[[{x}]]" for x in d["people"]]),
              ("organizations", [f"[[{x}]]" for x in d["organizations"]]), ("countries", [f"[[{x}]]" for x in d["countries"]]),
              ("topics", [f"[[{x}]]" for x in d["topics"]]), ("source_file", d["source_file"]),
              ("original_filename", d["original_filename"]), ("pages", len(pages)), ("text_extraction", method),
              ("tags", ["document", slug(d["doc_type"]), "batch-2"]), ("batch", 2), ("compiled", COMPILED)]
        # keep fields that the add_*.py scripts added on an earlier run
        p = os.path.join(VAULT, "Documents", name + ".md")
        extra_fm, extra_secs = [], ""
        if os.path.exists(p):
            old = open(p, encoding="utf-8").read()
            keys = {k for k, _ in fm}
            for line in re.match(r"---\n(.*?)\n---\n", old, re.S).group(1).split("\n"):
                if ": " in line and line.split(": ", 1)[0] not in keys:
                    extra_fm.append(line)
            m = re.search(r"\n## Topics\n.*?\n(?=## )", old, re.S)
            tail = old[m.end():] if m else ""
            cut = re.search(r"^## (Related versions|Original document)$", tail, re.M)
            extra_secs = tail[:cut.start()] if cut else ""
        src = f"_Sources/PDFs/{d['source_file']}"
        b = [f"# 🟠 {d['title']}", "", f"> {d['summary']}", "", "| Field | Value |", "|---|---|",
             f"| Date | {disp(d['date'])} |", f"| Document type | {d['doc_type']} |",
             f"| Original file | [[{src}\\|{d['source_file']}]] |", f"| File name as received | `{d['original_filename']}` |",
             f"| Pages | {len(pages)} |", f"| Text extraction | {method} |", f"| Added | Batch 2, {disp(COMPILED)} |", ""]
        for head, key, emo in (("People", "people", "🔴"), ("Organizations", "organizations", "🔵"),
                               ("Countries", "countries", "🟢"), ("Topics", "topics", "🟣")):
            if d[key]:
                b += [f"## {head}", ", ".join(L.link(x, emo) for x in d[key]), ""]
        body = "\n".join(b) + "\n"
        if extra_secs.strip():
            body += extra_secs.strip("\n") + "\n\n"
        if rel[d["sha12"]]:
            r = ["## Related versions", "Other files in this batch that share much of this document's text (drafts, copies, or attachments):", ""]
            for other, mine_in, theirs_in in sorted(rel[d["sha12"]], key=lambda x: -max(x[1], x[2])):
                od = by_sha[other]
                r.append(f"- [[{note_name(od['title'])}|🟠 {od['title']}]] — {round(mine_in * 100)}% of this document's text appears there; "
                         f"{round(theirs_in * 100)}% of its text appears here")
            body += "\n".join(r) + "\n\n"
        body += f"## Original document\n![[{src}#height=700]]\n\n"
        if n_ocr:
            body += ("> [!note] OCR\n> Some or all of this text was produced by optical character recognition of scanned pages. "
                     "Expect misread characters, especially in names, email addresses and tables. Check the original PDF above before quoting.\n\n")
        body += "## Extracted text\n"
        for i, (t, o) in enumerate(pages):
            t = clean_page(t)
            body += f"\n**— Page {i + 1}{' · OCR' if o else ''} —**\n\n" + (t if t.strip() else "*(no text on this page)*") + "\n"
        out = "---\n" + "\n".join(f"{k}: {q(v)}" for k, v in fm) + ("\n" + "\n".join(extra_fm) if extra_fm else "") + "\n---\n\n" + body
        write(p, out.rstrip() + "\n")
    print(f"wrote {len(DATA['documents'])} document notes")


# ---------------------------------------------------------------- 3. new entity notes
def usaid_people():
    """People whose usaid.gov address appears next to their name in the batch's text."""
    found = set()
    texts = []
    for d in DATA["documents"]:
        p = os.path.join(VAULT, "Documents", note_name(d["title"]) + ".md")
        if os.path.exists(p):
            texts.append(open(p, encoding="utf-8").read())
    blob = "\n".join(texts)
    for d in DATA["documents"]:
        for n in d["people"]:
            if re.search(r"@usaid\.gov>?\s*" + re.escape(n) + r"|" + re.escape(n) + r"\s*<?\S*@usaid\.gov", blob):
                found.add(n)
    return found


def create_entities():
    made = collections.Counter()
    usaid = usaid_people()
    people = {n for d in DATA["documents"] for n in d["people"]}
    for n in sorted(people):
        p = os.path.join(VAULT, "People", n + ".md")
        if any(os.path.exists(os.path.join(VAULT, f, n + ".md")) for f in FOLDERS):
            continue
        info = DATA["people"].get(n, {})
        aff = info.get("affiliation") or ("USAID" if n in usaid else "")
        role = info.get("role", "")
        lead = role or "Named in 0 documents in this collection. No role is recorded here."
        tags = ["person"] + ([slug(aff)] if aff else [])
        t = (f"---\ncssclasses: [\"type-person\"]\ntype: \"person\"\naffiliation: {q(aff)}\nrole: {q(role)}\ndocument_count: 0\n"
             f"first_seen: \"\"\nlast_seen: \"\"\ntags: {q(tags)}\nbatch: 2\ncompiled: {q(COMPILED)}\n---\n\n# 🔴 {n}\n\n> {lead}\n\n"
             f"| Field | Value |\n|---|---|\n| Affiliation | {aff or '—'} |\n| Documents | 0 |\n| First appearance | — |\n| Last appearance | — |\n\n## Documents\n")
        write(p, t)
        made["people"] += 1
    orgs = {n for d in DATA["documents"] for n in d["organizations"]}
    for n in sorted(orgs):
        if any(os.path.exists(os.path.join(VAULT, f, n + ".md")) for f in FOLDERS):
            continue
        info = DATA["organizations"].get(n)
        if not info:
            raise SystemExit(f"no category for new organization {n}")
        cat, desc = info["category"], info["description"]
        t = (f"---\ncssclasses: [\"type-org\"]\ntype: \"organization\"\ncategory: {q(cat)}\ndocument_count: 0\nfirst_seen: \"\"\nlast_seen: \"\"\n"
             f"tags: {q(['organization', slug(cat)])}\nbatch: 2\ncompiled: {q(COMPILED)}\n---\n\n# 🔵 {n}\n\n> {desc} Named in 0 documents in this collection.\n\n"
             f"| Field | Value |\n|---|---|\n| Category | {cat} |\n| Documents | 0 |\n| Date range | — |\n\n## Documents\n")
        write(os.path.join(VAULT, "Organizations", n + ".md"), t)
        made["organizations"] += 1
    countries = {n for d in DATA["documents"] for n in d["countries"]}
    for n in sorted(countries):
        if os.path.exists(os.path.join(VAULT, "Countries", n + ".md")):
            continue
        reg = DATA["countries"].get(n)
        if not reg:
            raise SystemExit(f"no region for new country {n}")
        t = (f"---\ncssclasses: [\"type-country\"]\ntype: \"country\"\nregion: {q(reg)}\ndocument_count: 0\n"
             f"tags: {q(['country', slug(reg)])}\nbatch: 2\ncompiled: {q(COMPILED)}\n---\n\n# 🟢 {n}\n\n> {reg}. Named in 0 documents.\n\n## Documents\n")
        write(os.path.join(VAULT, "Countries", n + ".md"), t)
        made["countries"] += 1
    for k in DATA["documents"]:
        for tp in k["topics"]:
            assert os.path.exists(os.path.join(VAULT, "Topics", tp + ".md")), tp
    print("created", dict(made))


# ---------------------------------------------------------------- 4. rebuild generated entity sections
SPEC = {
    "people": [("Documents", None, 0), ("Appears most often with", "people", 12), ("Organizations in the same documents", "orgs", 10), ("Topics", "topics", 10)],
    "orgs": [("Documents", None, 0), ("People in the same documents", "people", 15), ("Related organizations", "orgs", 10), ("Countries", "countries", 10), ("Topics", "topics", 10)],
    "countries": [("Documents", None, 0), ("Organizations", "orgs", 12), ("People", "people", 12), ("Topics", "topics", 10)],
    "topics": [("Documents (chronological)", None, 0), ("Organizations", "orgs", 12), ("People", "people", 12), ("Countries", "countries", 12), ("Related topics", "topics", 8)],
}


def load_docs():
    docs = []
    for p in sorted(glob.glob(os.path.join(VAULT, "Documents", "*.md"))):
        fm = fm_parse(open(p, encoding="utf-8").read())
        docs.append(dict(name=os.path.basename(p)[:-3], title=fm.get("title", ""), date=fm.get("date", "") or "", dtype=fm.get("doc_type", ""),
                         people=[unlink(x) for x in fm.get("people", [])], orgs=[unlink(x) for x in fm.get("organizations", [])],
                         countries=[unlink(x) for x in fm.get("countries", [])], topics=[unlink(x) for x in fm.get("topics", [])]))
    docs.sort(key=lambda d: (d["date"] or "9999", d["name"]))
    return docs


def rebuild_entities(L, docs):
    idx = {}
    for kind in SPEC:
        for d in docs:
            for n in d[kind]:
                idx.setdefault((kind, n), []).append(d)
    changed = 0
    for (kind, name), ds in sorted(idx.items()):
        p = L.path.get(name)
        if not p or os.path.basename(os.path.dirname(p)) == "Universities":
            continue
        t = open(p, encoding="utf-8").read()
        secs = []
        for head, field, N in SPEC[kind]:
            if field is None:
                lines = [f"- {disp(d['date'])} · [[{d['name']}|🟠 {d['title']}]] — *{d['dtype']}*" for d in ds]
            else:
                c = collections.Counter()
                for d in ds:
                    for x in d[field]:
                        if not (field == kind and x == name):
                            c[x] += 1
                lines = [f"- {L.link(x)} ({k})" for x, k in c.most_common(N)]
            secs.append((head, lines or ["- —"]))
        heads = [h for h, _, _ in SPEC[kind]]
        pat = re.compile(r"\n## (" + "|".join(re.escape(h) for h in heads) + r")\n.*?(?=\n## |\Z)", re.S)
        m = pat.search(t)
        pos = m.start() if m else len(t.rstrip())
        t2 = pat.sub("", t)
        block = "".join(f"\n## {h}\n" + "\n".join(ls) + "\n" for h, ls in secs)
        rest = t2[pos:].lstrip("\n")
        t2 = t2[:pos].rstrip("\n") + "\n" + block + ("\n" + rest if rest.strip() else "")
        if os.path.basename(os.path.dirname(p)) in CORE:
            n = len(ds)
            dates = [d["date"] for d in ds if d["date"]]
            a, b = (min(dates), max(dates)) if dates else ("", "")
            t2 = re.sub(r"(?m)^document_count: .*$", f"document_count: {n}", t2, count=1)
            t2 = re.sub(r"(?m)^first_seen: .*$", f"first_seen: {q(a)}", t2, count=1)
            t2 = re.sub(r"(?m)^last_seen: .*$", f"last_seen: {q(b)}", t2, count=1)
            t2 = re.sub(r"(?m)^\| Documents \| \d+ \|$", f"| Documents | {n} |", t2, count=1)
            t2 = re.sub(r"(?m)^\| First appearance \| .* \|$", f"| First appearance | {disp(a) if a else '—'} |", t2, count=1)
            t2 = re.sub(r"(?m)^\| Last appearance \| .* \|$", f"| Last appearance | {disp(b) if b else '—'} |", t2, count=1)
            rng = f"{disp(a)} – {disp(b)}" if a else "—"
            t2 = re.sub(r"(?m)^\| Date range \| .* \|$", f"| Date range | {rng} |", t2, count=1)
            s = "s" if n != 1 else ""
            t2 = re.sub(r"(?m)^(> .*?)Named in \d+ documents?", lambda mm: f"{mm.group(1)}Named in {n} document{s}", t2, count=1)
            t2 = re.sub(r"(?m)^\*\*\d+ documents?\*\*, .*$", f"**{n} document{s}**, {rng}", t2, count=1)
        if t2 != t:
            changed += 1
            write(p, t2)
    print(f"entity notes updated: {changed}")


# ---------------------------------------------------------------- 5. Timeline and Home
def write_timeline(L, docs):
    p = os.path.join(VAULT, "Timeline.md")
    t = open(p, encoding="utf-8").read()
    head = t[:t.index("\n## ")]
    groups = collections.OrderedDict()
    for d in docs:
        groups.setdefault(d["date"][:4] if d["date"] else "Undated", []).append(d)
    out = [head.rstrip("\n"), ""]
    for y, ds in groups.items():
        out += [f"## {y}", "", "| Date | Document | Type | Topics |", "|---|---|---|---|"]
        for d in ds:
            tps = ", ".join(f"[[{x}\\|{L.label(x, '🟣')}]]" for x in d["topics"][:3])
            out.append(f"| {disp(d['date'])} | [[{d['name']}\\|🟠 {d['title']}]] | {d['dtype']} | {tps} |")
        out.append("")
    write(p, "\n".join(out).rstrip() + "\n")


def home_section(t, head, body):
    m = re.search(rf"\n## {re.escape(head)}\n.*?(?=\n## |\Z)", t, re.S)
    new = f"\n## {head}\n{body.rstrip()}\n"
    return t[:m.start()] + new + t[m.end():] if m else t.rstrip() + "\n" + new


def update_home(L, docs):
    p = os.path.join(VAULT, "Home.md")
    t = open(p, encoding="utf-8").read()
    cnt = {k: collections.Counter(x for d in docs for x in d[k]) for k in SPEC}
    # topics
    t = home_section(t, "Topics", "\n".join(f"- {L.link(n)} ({c})" for n, c in cnt["topics"].most_common()))
    # organizations by category (category from the note, or the category the note had before it moved)
    oldcat = {}
    m = re.search(r"\n## Organizations\n(.*?)(?=\n## [^#])", t, re.S)
    if m:
        for cat, body in re.findall(r"### ([^\n]+)\n(.*?)(?=\n### |\Z)", m.group(1), re.S):
            for n in re.findall(r"\[\[([^|\]]+)\|", body):
                oldcat[n] = cat
    cats = ["Tech company", "USAID unit", "US Government", "NGO / implementer", "Other"]
    by = collections.defaultdict(list)
    for n, c in cnt["orgs"].most_common():
        folder = os.path.basename(os.path.dirname(L.path[n])) if n in L.path else ""
        if folder == "Media":
            continue  # listed in the Media section of Home
        cat = fm_parse(open(L.path[n], encoding="utf-8").read()).get("category") if folder == "Organizations" else None
        by[cat if cat in cats else oldcat.get(n, "Tech company" if folder == "Social Media" else "Other")].append((n, c))
    body = []
    for cat in cats:
        items = by.get(cat, [])
        shown = [f"{L.link(n)} ({c})" for n, c in items if c > 1]
        once = sum(1 for _, c in items if c == 1)
        body += [f"### {cat}", ", ".join(shown) if shown else "—"]
        if once:
            body.append(f"*…and {once} more mentioned once (see the `Organizations` folder).*")
        body.append("")
    t = home_section(t, "Organizations", "\n".join(body))
    # key people
    lines = []
    for n, c in cnt["people"].most_common():
        if c < 5:
            break
        role = fm_parse(open(L.path[n], encoding="utf-8").read()).get("role", "") if n in L.path else ""
        short = re.split(r";|\. ", role)[0].strip().rstrip(".") if role else ""
        lines.append(f"- {L.link(n)} ({c})" + (f" — {short}" if short else ""))
    nppl = len(glob.glob(os.path.join(VAULT, "People", "*.md")))
    lines += ["", f"All {nppl} people are in the `People` folder. Journalists and media figures are in the `Media` folder.", ""]
    t = home_section(t, "Key people (5+ documents)", "\n".join(lines))
    # countries by region
    regions = ["Latin America & Caribbean", "Europe & Eurasia", "Asia", "Middle East & North Africa", "Sub-Saharan Africa", "North America"]
    byr = collections.defaultdict(list)
    for n, c in cnt["countries"].most_common():
        reg = fm_parse(open(L.path[n], encoding="utf-8").read()).get("region", "") if n in L.path else ""
        byr[reg].append(f"{L.link(n)} ({c})")
    t = home_section(t, "Countries by region", "\n".join(f"- **{r}:** " + ", ".join(byr[r]) for r in regions if byr[r]) + "\n")
    # document types
    dt = collections.Counter(d["dtype"] for d in docs)
    t = home_section(t, "Document types", "\n".join(f"- {k} ({v}): tag `#{slug(k)}`" for k, v in dt.most_common()))
    # counts in the color key and intro
    nd = len(docs)
    for folder, label in (("People", "People"), ("Organizations", "Organizations"), ("Countries", "Countries"), ("Topics", "Topics")):
        k = len(glob.glob(os.path.join(VAULT, folder, "*.md")))
        t = re.sub(rf"(?m)^(- \S+ {label}) \(\d+\)", rf"\g<1> ({k})", t, count=1)
    t = re.sub(r"(?m)^- 🟠 Documents \(\d+\)", f"- 🟠 Documents ({nd})", t, count=1)
    dates = sorted(d["date"] for d in docs if d["date"])
    intro = (f"Entry point for the vault: {nd} documents. 248 source files (PDFs, spreadsheets and videos) came from `usaid-files`; "
             f"211 more PDFs were added on {disp(COMPILED)} (batch 2, mostly Information Resilience Council records). "
             f"Documents are dated {disp(dates[0])} to {disp(dates[-1])}.")
    t = re.sub(r"(?m)^Entry point for the vault: [^.]*\.(?: [^.]*\.)*? (?=The files cover)", intro + " ", t, count=1)
    write(p, t)


# ---------------------------------------------------------------- 6. universities named in the batch
UNI_INTRO = "Each entry shows the first matching passage. 📚 marks a citation of the university's press rather than the university itself."


def uni_snippet(text, m, width=110):
    a, b = max(0, m.start() - width), min(len(text), m.end() + width)
    s = re.sub(r"\s+", " ", text[a:b]).strip().replace("|", "/").replace("*", "").replace("_", "").replace("[[", "").replace("]]", "")
    s = re.sub(r"\S+@\S+\.[a-z]{2,};?", "", s)
    return f"*…{s}…*"


def add_universities():
    """Match university notes (name, plus the units/centers each note lists) in the batch's extracted text,
    the same way the original build counted them (e.g. NORC at the University of Chicago, Oxford Internet Institute)."""
    unis = {}
    for p in glob.glob(os.path.join(VAULT, "Universities", "*.md")):
        t = open(p, encoding="utf-8").read()
        m = re.search(r"(?m)^\| Units / centers referenced \| (.*) \|$", t)
        pats = [os.path.basename(p)[:-3]] + ([u.strip() for u in m.group(1).split(",") if len(u.strip()) > 6] if m else [])
        unis[os.path.basename(p)[:-3]] = (p, re.compile("|".join(r"(?<![\w@.])" + re.escape(x) + r"(?!\w)" for x in pats)))
    batch = {note_name(d["title"]): d for d in DATA["documents"]}
    hits = collections.defaultdict(list)  # uni -> [(docname, n, snippet)]
    for name, d in batch.items():
        p = os.path.join(VAULT, "Documents", name + ".md")
        t = open(p, encoding="utf-8").read()
        body = t[t.find("## Extracted text"):]
        found = []
        for u, (_, rx) in unis.items():
            ms = list(rx.finditer(body))
            if ms:
                found.append(u)
                hits[u].append((name, len(ms), uni_snippet(body, ms[0])))
        # document note: frontmatter + section right after Topics
        t = re.sub(r"(?m)^universities: .*\n", "", t)
        t = re.sub(r"\n## Universities\n.*?(?=\n## )", "", t, flags=re.S)
        if found:
            found.sort(key=str.lower)
            end = t.index("\n---\n", 4)
            t = t[:end] + "\nuniversities: " + q([f"[[{u}]]" for u in found]) + t[end:]
            m = re.search(r"\n## Topics\n.*?\n(?=\n## )", t, re.S)
            sec = "\n## Universities\n" + ", ".join(f"[[{u}|🎓 {u}]]" for u in found) + "\n"
            t = t[:m.end()] + sec + t[m.end():]
        write(p, t)
    # university notes
    for u, (p, _) in unis.items():
        t = open(p, encoding="utf-8").read()
        fm = fm_parse(t)
        docs = [unlink(x) for x in fm.get("documents", [])]
        kept = [x for x in docs if x not in batch]
        if not hits.get(u) and kept == docs:
            continue
        dates = {}
        for x in kept + [h[0] for h in hits[u]]:
            dp = os.path.join(VAULT, "Documents", x + ".md")
            dates[x] = (fm_parse(open(dp, encoding="utf-8").read()).get("date") or "") if os.path.exists(dp) else ""
        alld = sorted(kept + [h[0] for h in hits[u]], key=lambda x: (dates[x] or "9999", x))
        n = len(alld)
        t = re.sub(r"(?m)^documents: .*$", "documents: " + q([f"[[{x}]]" for x in alld]), t, count=1)
        t = re.sub(r"(?m)^document_count: .*$", f"document_count: {n}", t, count=1)
        t = re.sub(r"(?m)^\| Documents \| \d+ \|$", f"| Documents | {n} |", t, count=1)
        nm = int(fm.get("map_count", 0) or 0)
        parts = [f"{c} {w}{'s' if c != 1 else ''}" for c, w in ((n, "document"), (nm, "mind map")) if c]
        if parts:
            t = re.sub(r"(?m)^(> [^.]*\.) Referenced in [^.]*\.", lambda mm: f"{mm.group(1)} Referenced in {' and '.join(parts)}.", t, count=1)
        # documents section: drop old batch entries, add new ones, keep chronological order
        m = re.search(r"\n## Documents\n(.*?)(?=\n## |\Z)", t, re.S)
        entries = []
        if m:
            for e in re.findall(r"(?ms)^- .*?(?=^- |\Z)", m.group(1)):
                nm_ = re.search(r"\[\[([^|\]]+)\|", e)
                if nm_ and nm_.group(1) not in batch:
                    entries.append((nm_.group(1), e.rstrip("\n")))
        for name, c, sn in hits[u]:
            d = batch[name]
            entries.append((name, f"- {d['date'] or 'Undated'} · [[{name}|🟠 {d['title']}]] — {c} mention{'s' if c > 1 else ''}\n    - {sn}"))
        entries.sort(key=lambda e: (dates.get(e[0]) or "9999", e[0]))
        sec = "\n## Documents\n" + UNI_INTRO + "\n\n" + "\n".join(e for _, e in entries) + "\n"
        if m:
            t = t[:m.start()] + sec + t[m.end():]
        else:
            m2 = re.search(r"\n## (Mind maps|Reports)\n", t)
            t = t[:m2.start()] + sec + t[m2.start():] if m2 else t.rstrip() + "\n" + sec
        write(p, t)
    print("universities matched in batch:", {u: len(h) for u, h in hits.items()})
    # Home: universities summary
    hp = os.path.join(VAULT, "Home.md")
    t = open(hp, encoding="utf-8").read()
    rows = []
    for p in glob.glob(os.path.join(VAULT, "Universities", "*.md")):
        f = fm_parse(open(p, encoding="utf-8").read())
        rows.append((os.path.basename(p)[:-3], int(f.get("document_count", 0) or 0), int(f.get("map_count", 0) or 0), int(f.get("report_count", 0) or 0)))
    ind = sorted([r for r in rows if r[1]], key=lambda r: (-r[1], r[0].lower()))
    maps_only = sorted([r for r in rows if not r[1] and r[2]], key=lambda r: r[0].lower())
    rep_only = sorted([r for r in rows if not r[1] and not r[2] and r[3]], key=lambda r: r[0].lower())
    body = (f"{len(rows)} universities and colleges are referenced in the collection: {len(ind)} in the documents (some also in mind maps or reports), "
            f"{len(maps_only)} only in the mind maps (mostly executive biographies), and {len(rep_only)} only in the reports (mostly the CEC brochure's biographies). "
            "Each university note lists the passages that mention it.\n\n"
            "**Referenced in documents:** " + ", ".join(f"[[{r[0]}|🎓 {r[0]}]] ({r[1]})" for r in ind) + "\n\n"
            "**Mind maps only:** " + ", ".join(f"[[{r[0]}|🎓 {r[0]}]]" for r in maps_only) + "\n\n"
            "**Reports only:** " + ", ".join(f"[[{r[0]}|🎓 {r[0]}]]" for r in rep_only) + "\n")
    write(hp, home_section(t, "Universities", body))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    rename_pdfs()
    L = Labels()
    write_documents(L)
    create_entities()
    L = Labels()
    docs = load_docs()
    rebuild_entities(L, docs)
    write_timeline(L, docs)
    update_home(L, docs)
    add_universities()
    print(f"documents in vault: {len(docs)}")


if __name__ == "__main__":
    main()
