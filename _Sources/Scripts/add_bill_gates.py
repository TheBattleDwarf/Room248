"""Bill Gates: a person note linked to every note that names him or the Gates Foundation.

- Creates People/Bill Gates.md.
- Lists every note that names Bill Gates, and every note that names or tags the Gates Foundation
  ("Gates Foundation", "Bill & Melinda Gates Foundation", "Bill and Melinda Gates Foundation").
- Ties Organizations/Gates Foundation.md back to him: a `founders` property, aliases for the
  foundation's full names, a Founders row and section, and an "Also named in" section for notes
  that name the foundation without linking it.

Safe to re-run. Run it after the other add_* scripts. Options: --dry (print, write nothing).
"""
import datetime
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import add_countries as ac  # noqa: E402

VAULT = ac.VAULT
DRY = "--dry" in sys.argv
TODAY = datetime.date.today().isoformat()
NAME = "Bill Gates"
ORG = "Gates Foundation"
PERSON_PATH = os.path.join(VAULT, "People", NAME + ".md")
ORG_PATH = os.path.join(VAULT, "Organizations", ORG + ".md")

PAT_PERSON = re.compile(r"(?<![\w])Bill Gates(?![\w])")
PAT_ORG = re.compile(r"(?<![\w])(?:Bill (?:&|and) Melinda )?Gates Foundation(?![\w])")
ORG_ALIASES = ["Bill & Melinda Gates Foundation", "Bill and Melinda Gates Foundation"]

FOLDERS = [("Documents", "🟠", "Documents"), ("OIG Reports", "🔍", "OIG reports"), ("Reports", "📑", "Reports"),
           ("Maps", "⚪", "Mind maps"), ("USAID", "🏛️", "USAID group"), ("People", "🔴", "People")]
# Sections this script writes; the scan skips them so it never counts its own output.
CO_SECTIONS = {"Documents", "Appears most often with", "Organizations in the same documents", "Related organizations",
               "People in the same documents", "Mentioned in", "USAID group", "OIG reports", "Mind maps", "Reports"}
OWN_SECTIONS = {"Named in", "Gates Foundation references", "Founders", "Also named in", "Background", "Gates Foundation"}


def q(v):
    return json.dumps(v, ensure_ascii=False)


def table_links(text):
    return "\n".join(re.sub(r"\[\[([^\]|\\]+)\|", r"[[\1\\|", l) if l.startswith("|") else l for l in text.split("\n"))


def write(path, text):
    text = table_links(text)
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if old == text:
        return False
    if not DRY:
        open(path, "w", encoding="utf-8", newline="\n").write(text)
    return True


def strip_own(body):
    for s in OWN_SECTIONS:
        body = re.sub(r"\n## " + re.escape(s) + r"\n.*?(?=\n## |\Z)", "", body, flags=re.S)
    return body


def tagged(fm):
    """True when a property links the foundation (organizations, tied_notes, ...)."""
    return any(f"[[{ORG}]]" in l or f"[[{ORG}|" in l for l in fm)


def scan():
    person, org = [], []
    for folder, emoji, label in FOLDERS:
        d = os.path.join(VAULT, folder)
        for f in sorted(os.listdir(d)):
            if not f.endswith(".md") or f[:-3] == NAME:
                continue
            name = f[:-3]
            fm, body = ac.split_note(open(os.path.join(d, f), encoding="utf-8").read())
            if folder == "USAID" and ac.fm_get(fm, "type") != "usaid-source":
                continue
            if folder == "People" and not PAT_ORG.search(body):
                continue
            body = strip_own(body)
            if folder == "People":
                # only prose (biographies); the generated lists of co-occurring organizations aren't references
                for s in CO_SECTIONS:
                    body = re.sub(r"\n## " + re.escape(s) + r"\n.*?(?=\n## |\Z)", "", body, flags=re.S)
            text = ac.scan_text(body)
            if folder == "People":
                text = re.sub(r"(?:\s*\\?\|\s*)+", " · ", text)  # biography table rows read as prose
            row = dict(name=name, folder=folder, emoji=emoji, label=label, date=ac.fm_get(fm, "date") or "",
                       kind=ac.fm_get(fm, "doc_type") or ac.fm_get(fm, "report_type") or ac.fm_get(fm, "source_kind")
                       or ac.fm_get(fm, "role") or "")
            ms = list(PAT_PERSON.finditer(text))
            if ms:
                person.append(dict(row, count=len(ms), quote=ac.snippet(text, ms[0].start(), ms[0].end())))
            ms = list(PAT_ORG.finditer(text))
            tag = tagged(fm)
            if ms or tag:
                org.append(dict(row, count=len(ms), tagged=tag,
                                quote=ac.snippet(text, ms[0].start(), ms[0].end()) if ms else ""))
    return person, org


def entry(r, org=False):
    when = ac.fmt_date(r["date"]) if isinstance(r["date"], str) else ""
    kind = r["kind"] if r["folder"] != "People" else "Person note"
    head = (f"{when} · " if when else "") + f"[[{r['name']}|{r['emoji']} {r['name']}]]" + (f" — *{ac.md(kind)}*" if kind else "")
    bits = []
    if org and r["tagged"]:
        bits.append("tags the foundation")
    if r["count"]:
        bits.append(f"{r['count']} mention{'s' if r['count'] > 1 else ''}")
    out = [f"- {head}" + (f" ({', '.join(bits)})" if bits else "")]
    if r["quote"]:
        out.append(f"    - {ac.md(r['quote']).replace(chr(92) + '*' + chr(92) + '*', '**')}")
    return out


def grouped(rows, org=False):
    out = []
    for folder, emoji, label in FOLDERS:
        rs = [r for r in rows if r["folder"] == folder]
        if not rs:
            continue
        rs.sort(key=lambda r: (str(r["date"]) or "9999", r["name"]))
        out += ["", f"**{emoji} {label} ({len(rs)})**"]
        for r in rs:
            out += entry(r, org)
    return out


def bold_fix(s):
    return s.replace(r"\*\*", "**")


def person_note(person, org):
    fm = ['cssclasses: ["type-person"]', 'type: "person"', 'affiliation: "Microsoft; Gates Foundation"',
          'role: "Co-founder of Microsoft; co-founder and chair of the Gates Foundation (the Bill & Melinda Gates Foundation until 2025)."',
          'aliases: ["William H. Gates III", "William Henry Gates III"]',
          f'organizations: ["[[{ORG}]]"]',
          "document_count: 0",
          f"mention_count: {len(person)}",
          "mentioned_in: " + q([f"[[{r['name']}]]" for r in person]),
          f"foundation_reference_count: {len(org)}",
          "foundation_references: " + q([f"[[{r['name']}]]" for r in org]),
          'tags: ["person", "philanthropy"]', 'generated_by: "add_bill_gates"']
    old = open(PERSON_PATH, encoding="utf-8").read() if os.path.exists(PERSON_PATH) else ""
    m = re.search(r'^added: "([\d-]+)"', old, re.M)
    fm += [f'added: "{m.group(1) if m else TODAY}"', f'compiled: "{m.group(1) if m else TODAY}"']
    body = f"""# 🔴 Bill Gates

> Co-founder of Microsoft and co-founder and chair of the [[{ORG}|🔵 Gates Foundation]], called the Bill & Melinda Gates Foundation until 2025. The collection names him directly in {len(person)} notes and names or tags his foundation in {len(org)}.

| Field | Value |
|---|---|
| Full name | William Henry Gates III |
| Born | 28 Oct 1955, Seattle, Washington |
| Known for | Co-founding Microsoft (1975, with Paul Allen) |
| Foundation | [[{ORG}|🔵 Gates Foundation]], co-founded in 2000 with Melinda French Gates |
| Named in | {len(person)} notes |
| Foundation named or tagged in | {len(org)} notes |

## Background
> [!note] General knowledge, not from the collection
> None of the vault's sources describe Bill Gates himself. These facts are background; verify them before quoting.

- Co-founded Microsoft with Paul Allen in 1975. He was its CEO until 2000 and chairman until 2014, and left its board in 2020.
- Co-founded the foundation with Melinda French Gates in 2000, from the merger of the Gates Learning Foundation and the William H. Gates Foundation. It is based in Seattle and is one of the largest private funders of global health and development, often working alongside USAID in vaccines, malaria, agriculture and family planning.
- Melinda French Gates left the foundation in June 2024, and it took the name Gates Foundation, with Bill Gates as chair.
- In May 2025 he announced that the foundation would spend down its endowment, about \\$200 billion over 20 years, and close at the end of 2045. He publicly criticized the 2025 cuts to USAID and U.S. foreign aid.
- He has been a frequent target of disinformation, notably COVID-19 vaccine conspiracy theories. Two of the collection's documents cite a podcast on that theme (see Named in).

## Gates Foundation
- [[{ORG}|🔵 Gates Foundation]]: he co-founded it and chairs it. Every note that names or tags it is listed under Gates Foundation references below.
- [[Rajiv Shah|🔴 Rajiv Shah]], later USAID Administrator (2010–15), worked at the foundation from 2001 to 2009, where he helped create the International Finance Facility for Immunization.

## Named in
Notes that name Bill Gates himself. Each quotes the first mention.
""" + ("\n".join(grouped(person)) if person else "\nNone.") + f"""

## Gates Foundation references
Notes that name the foundation (as "Gates Foundation", "Bill & Melinda Gates Foundation" or "Bill and Melinda Gates Foundation") or tag it in a property. Each quotes the first mention.
""" + "\n".join(grouped(org, True)) + "\n"
    return "---\n" + "\n".join(fm) + "\n---\n\n" + bold_fix(body)


def update_org(org):
    text = open(ORG_PATH, encoding="utf-8").read()
    fmtxt = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fm, body = fmtxt.group(1), text[fmtxt.end():]
    # properties; keep whatever YAML style the note has (Obsidian rewrites it to block lists)
    fm = re.sub(r"\n?^founders:.*(?:\n  - .*)*", "", fm, flags=re.M)
    fm = re.sub(r"\n?^aliases:.*(?:\n  - .*)*", "", fm, flags=re.M)
    add = "aliases:\n" + "".join(f'  - "{a}"\n' for a in ORG_ALIASES) + "founders:\n" + f'  - "[[{NAME}]]"'
    m = re.search(r"^compiled:", fm, re.M)
    fm = fm[:m.start()] + add + "\n" + fm[m.start():] if m else fm + "\n" + add
    # body
    body = strip_own(body)
    body = re.sub(r"\n\| Founders \|.*", "", body)
    body = re.sub(r"(\n\| Category \|.*)", r"\1" + f"\n| Founders | [[{NAME}|🔴 {NAME}]] and Melinda French Gates |", body, count=1)
    founders = (f"\n## Founders\n- [[{NAME}|🔴 {NAME}]], co-founder and chair. Melinda French Gates (no vault note) co-chaired until June 2024.\n"
                f"- Also called the Bill & Melinda Gates Foundation (its name until 2025) and the Bill and Melinda Gates Foundation.\n")
    m = re.search(r"\n## ", body)
    body = (body[:m.start()].rstrip("\n") + "\n" + founders + body[m.start():]) if m else body.rstrip("\n") + "\n" + founders
    linked = set(re.findall(r"\[\[([^\]|]+)", body))
    also = [r for r in org if r["name"] not in linked and r["name"] != NAME]
    if also:
        sec = ["", "## Also named in", "Notes that name the foundation but don't tag it. Each quotes the first mention."] + grouped(also, True)
        body = body.rstrip("\n") + "\n" + bold_fix("\n".join(sec)) + "\n"
    return write(ORG_PATH, "---\n" + fm + "\n---\n" + body)


def main():
    person, org = scan()
    print(f"{NAME} named in {len(person)} notes; {ORG} named or tagged in {len(org)} notes.")
    if "--verbose" in sys.argv or DRY:
        for r in person:
            print("  person:", r["folder"], "|", r["name"], r["count"])
        for r in org:
            print("  org:   ", r["folder"], "|", r["name"], r["count"], "tagged" if r["tagged"] else "")
    print("People/Bill Gates.md:", "written" if write(PERSON_PATH, person_note(person, org)) else "unchanged")
    print("Organizations/Gates Foundation.md:", "written" if update_org(org) else "unchanged")


if __name__ == "__main__":
    main()
