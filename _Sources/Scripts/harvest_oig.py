"""Harvest USAID OIG report files (.pdf, .xlsx, .xlsm) from oig.usaid.gov.

Scope: USAID only, fiscal years 2020-2024 (first run) and 2025-2027 (second run: calendar 2025-2026), from the two listings that filter by fiscal year and organization:
  /our-work/audits-memos  and  /our-work/Overseas-Contingency-Operations

Steps (each is safe to re-run and resumes where it stopped):
  python -I harvest_oig.py list              # build the inventory CSV; downloads nothing
  python -I harvest_oig.py download --batch 20   # download the next 20 pending files
  python -I harvest_oig.py status            # counts by status and fiscal year

Files go to _Sources/OIG Reports/FY<year>/<original file name>. The inventory is
_Sources/OIG Reports/oig_inventory.csv. Only .pdf, .xlsx and .xlsm files are saved; anything else is ignored.
Reports from FY2025 on that already have a vault note, or whose file is already in _Sources/OIG Reports, are marked
"already in vault" and not kept. Downloaded files are checked by content (PDF header or ZIP header) and never opened or run.
"""
import codecs
import csv
import hashlib
import html
import os
import re
import sys
import time
import urllib.parse
import urllib.request

BASE = "https://oig.usaid.gov"
VAULT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT = os.path.join(VAULT, "_Sources", "OIG Reports")
INV = os.path.join(OUT, "oig_inventory.csv")
UA = "Mozilla/5.0 (compatible; research-archive)"
DELAY = 1.5  # seconds between requests
ORG_USAID = "45"
FY = {"2020": "205", "2021": "208", "2022": "211", "2023": "216", "2024": "222", "2025": "223", "2026": "227", "2027": "229"}
# `list --fy 2025,2026,2027` limits a run to those fiscal years (the default is all of them)
SECTIONS = {"Audits and memos": "/our-work/audits-memos",
            "Overseas contingency operations": "/our-work/Overseas-Contingency-Operations"}
EXTS = (".pdf", ".xlsx", ".xlsm")
FIELDS = ["section", "fiscal_year", "date", "report_type", "report_no", "title", "page_url", "file_url", "ext",
          "status", "bytes", "sha256", "local_path"]


def _cp1252_fallback(err):
    """Some pages mix stray Windows-1252 bytes (curly quotes) into UTF-8."""
    bad = err.object[err.start:err.end]
    return bad.decode("cp1252", "replace"), err.end


codecs.register_error("cp1252_fallback", _cp1252_fallback)


def get(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
                time.sleep(DELAY)
                return (data, r.headers.get("Content-Type", "")) if binary else data.decode("utf-8", "cp1252_fallback")
        except Exception as e:  # noqa: BLE001
            if attempt == 2:
                raise
            print(f"  retry {attempt + 1} after error: {e}")
            time.sleep(10 * (attempt + 1))


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def parse_rows(page):
    rows = []
    for chunk in re.split(r'<div class="views-row', page)[1:]:
        m = re.search(r'href="(/node/\d+|/[^"]+)"', chunk)
        if not m:
            continue
        t = text(chunk.split("</article>")[0] if "</article>" in chunk else chunk[:3000])
        dm = re.search(r"([A-Z][a-z]{2} \d{2}, \d{4})", t)
        nm = re.search(r"(?:Audit Report|Report|Memorandum|Inspection|Evaluation|Review)?\s*((?:[0-9A-Z]{1,3}-){2,}[0-9A-Z]{1,4}-[A-Z]{1,2})\b", t)
        rows.append(dict(page_url=BASE + m.group(1), raw=t, date=dm.group(1) if dm else "", report_no=nm.group(1) if nm else ""))
    return rows


def split_title(raw, date, no):
    t = raw.replace(date, "", 1).strip() if date else raw
    rtype = ""
    if no and no in t:
        before = t[:t.index(no)].strip()
        for kind in ("Audit Report", "Inspection Report", "Evaluation Report", "Memorandum", "Review", "Report", "Other"):
            if before.endswith(kind):
                rtype, before = kind, before[: -len(kind)].strip()
                break
        t = before
    return t.strip(' ">'), rtype


def load():
    if not os.path.exists(INV):
        return []
    with open(INV, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(rows):
    os.makedirs(OUT, exist_ok=True)
    tmp = INV + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, INV)


ONLY_FY = []


def in_vault():
    """Report numbers with a vault note, and SHA-256 of the OIG PDFs already in _Sources/OIG Reports (outside FY folders)."""
    nos = {f.split(" - ")[0] for f in os.listdir(os.path.join(VAULT, "OIG Reports")) if f.endswith(".md")}
    shas = {hashlib.sha256(open(os.path.join(OUT, f), "rb").read()).hexdigest()
            for f in os.listdir(OUT) if f.lower().endswith(EXTS) and os.path.isfile(os.path.join(OUT, f))}
    return nos, shas


def build_list():
    rows = load()
    seen_pages = {r["page_url"] for r in rows}
    seen_files = {r["file_url"] for r in rows if r["file_url"]}
    for section, path in SECTIONS.items():
        for fy, fid in FY.items():
            if ONLY_FY and fy not in ONLY_FY:
                continue
            page_no = 0
            while True:
                q = urllib.parse.urlencode({"field_organization_target_id": ORG_USAID, "field_fiscal_year_reports_target_id": fid,
                                            "page": page_no})
                listing = get(f"{BASE}{path}?{q}")
                items = parse_rows(listing)
                print(f"{section} FY{fy} page {page_no}: {len(items)} entries")
                if not items:
                    break
                for it in items:
                    if it["page_url"] in seen_pages:
                        continue
                    seen_pages.add(it["page_url"])
                    title, rtype = split_title(it["raw"], it["date"], it["report_no"])
                    files = []
                    if it["page_url"].lower().endswith(EXTS):
                        files = [it["page_url"]]
                    else:
                        node = get(it["page_url"])
                        main = node.split('<main', 1)[-1].split('</main>', 1)[0]
                        for href in re.findall(r'href="([^"]+)"', main):
                            u = urllib.parse.urljoin(BASE, html.unescape(href))
                            if urllib.parse.urlparse(u).path.lower().endswith(EXTS) and u not in files:
                                files.append(u)
                    base = dict(section=section, fiscal_year=fy, date=it["date"], report_type=rtype, report_no=it["report_no"],
                                title=title, page_url=it["page_url"], bytes="", sha256="", local_path="")
                    if not files:
                        rows.append(dict(base, file_url="", ext="", status="no file"))
                    for u in files:
                        if u in seen_files:
                            continue
                        seen_files.add(u)
                        rows.append(dict(base, file_url=u, ext=os.path.splitext(urllib.parse.urlparse(u).path)[1].lower(),
                                         status="pending"))
                save(rows)
                if not re.search(rf'href="\?[^"]*page={page_no + 1}\b', listing.replace("&amp;", "&")):
                    break
                page_no += 1
    report(rows)


def download(batch):
    rows = load()
    todo = [r for r in rows if r["status"] in ("pending", "error")][:batch]
    if not todo:
        print("Nothing pending.")
    nos, shas = in_vault()
    for r in todo:
        name = urllib.parse.unquote(os.path.basename(urllib.parse.urlparse(r["file_url"]).path))
        if r["report_no"] and r["report_no"] in nos and int(r["fiscal_year"]) >= 2025:
            r["status"] = "already in vault"
            print(f"  skip {name}: report {r['report_no']} already has a vault note")
            save(rows)
            continue
        dest = os.path.join(OUT, f"FY{r['fiscal_year']}", name)
        if os.path.exists(dest):
            root, ext = os.path.splitext(name)
            dest = os.path.join(OUT, f"FY{r['fiscal_year']}", f"{root}-{hashlib.sha1(r['file_url'].encode()).hexdigest()[:8]}{ext}")
        try:
            data, ctype = get(r["file_url"], binary=True)
            ok = data[:5] == b"%PDF-" if r["ext"] == ".pdf" else data[:2] == b"PK"
            if not ok:
                r["status"] = f"rejected ({ctype or 'unknown type'})"
                print(f"  REJECTED {name}: not a real {r['ext']} ({ctype})")
                continue
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "wb") as f:
                f.write(data)
            if hashlib.sha256(data).hexdigest() in shas:
                os.remove(dest)
                r.update(status="already in vault", sha256=hashlib.sha256(data).hexdigest())
                print(f"  skip {name}: same file is already in _Sources/OIG Reports")
                continue
            r.update(status="downloaded", bytes=str(len(data)), sha256=hashlib.sha256(data).hexdigest(),
                     local_path=os.path.relpath(dest, VAULT).replace("\\", "/"))
            print(f"  ok {r['fiscal_year']} {name} ({len(data) / 1e6:.1f} MB)")
        except Exception as e:  # noqa: BLE001
            r["status"] = "error"
            print(f"  ERROR {name}: {e}")
        finally:
            save(rows)
    report(rows)


def report(rows):
    from collections import Counter
    print(f"\nInventory: {INV}")
    print("By status:", dict(Counter(r["status"] for r in rows)))
    print("Files by fiscal year:", dict(sorted(Counter(r["fiscal_year"] for r in rows if r["file_url"]).items())))
    print("Files by type:", dict(Counter(r["ext"] for r in rows if r["file_url"])))
    print("Files by section:", dict(Counter(r["section"] for r in rows if r["file_url"])))
    done = sum(int(r["bytes"] or 0) for r in rows if r["status"] == "downloaded")
    print(f"Downloaded so far: {done / 1e6:.1f} MB")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if "--fy" in sys.argv:
        ONLY_FY[:] = sys.argv[sys.argv.index("--fy") + 1].split(",")
    if cmd == "list":
        build_list()
    elif cmd == "download":
        n = int(sys.argv[sys.argv.index("--batch") + 1]) if "--batch" in sys.argv else 20
        download(n)
    else:
        report(load())
