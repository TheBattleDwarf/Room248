"""Harvest USAID OIG press releases and announcements from oig.usaid.gov as .mhtml files.

Scope: every item on https://oig.usaid.gov/news/pressreleases (press releases and announcements) dated 2020-2026.
Older items are listed in the inventory as "out of range" and not downloaded.

Steps (each is safe to re-run and resumes where it stopped):
  python -I harvest_oig_press.py list               # build the inventory; downloads nothing
  python -I harvest_oig_press.py download --batch 20 # save the next 20 pending pages as .mhtml
  python -I harvest_oig_press.py status

Pages are saved by Google Chrome (headless, a throwaway profile) through the DevTools protocol
(Page.captureSnapshot), the same MHTML format as Chrome's "Save page as". mhtml_capture.mjs (Node) drives Chrome.
Files go to _Sources/External Sources/ as "USAID OIG Press Release - <date> - <title>.mhtml";
the inventory is _Sources/External Sources/oig_press_inventory.csv.
"""
import codecs
import csv
import datetime
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.request

BASE = "https://oig.usaid.gov"
HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(VAULT, "_Sources", "External Sources")
INV = os.path.join(OUT, "oig_press_inventory.csv")
UA = "Mozilla/5.0 (compatible; research-archive)"
DELAY = 1.5
START, END = datetime.date(2020, 1, 1), datetime.date(2026, 12, 31)
OTHER = re.compile(r"\b(MCC|Millennium Challenge|USADF|African Development Foundation|IAF|Inter-American Foundation|OPIC|"
                   r"Overseas Private Investment|DFC|Development Finance Corporation)\b")
CHROME = next((p for p in [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                           r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                           r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"] if os.path.exists(p)), None)
FIELDS = ["date", "item_type", "title", "page_url", "scope", "status", "file", "bytes", "sha256"]


def _cp1252(err):
    return err.object[err.start:err.end].decode("cp1252", "replace"), err.end


codecs.register_error("cp1252_fallback", _cp1252)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            time.sleep(DELAY)
            return data.decode("utf-8", "cp1252_fallback")
        except Exception as e:  # noqa: BLE001
            if attempt == 2:
                raise
            print(f"  retry after error: {e}")
            time.sleep(10 * (attempt + 1))


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def load():
    if not os.path.exists(INV):
        return []
    with open(INV, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(rows):
    os.makedirs(OUT, exist_ok=True)
    with open(INV + ".tmp", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    os.replace(INV + ".tmp", INV)


def filename(r):
    t = re.sub(r'[<>:"/\\|?*#^\[\]]', "-", r["title"])
    t = re.sub(r"\s+", " ", t).strip(" .-")[:110].rstrip(" .-")
    return f"USAID OIG Press Release - {r['date']} - {t}.mhtml"


def build_list():
    rows = load()
    seen = {r["page_url"] for r in rows}
    page = 0
    while True:
        listing = get(f"{BASE}/news/pressreleases?page={page}")
        chunks = re.split(r'<div class="views-row', listing)[1:]
        print(f"page {page}: {len(chunks)} items")
        if not chunks:
            break
        oldest = None
        for c in chunks:
            m = re.search(r'href="([^"]+)"', c)
            t = text(re.split(r"</article>|<nav|Pagination", c)[0])
            dm = re.search(r"([A-Z][a-z]{2} \d{2}, \d{4})", t)
            if not (m and dm):
                continue
            d = datetime.datetime.strptime(dm.group(1), "%b %d, %Y").date()
            oldest = d if oldest is None else min(oldest, d)
            rest = t.split(dm.group(1), 1)[1].strip(' ">')
            km = re.search(r"\s(Press Release|Announcement|Statement|Testimony|Other)(?: \d{4})?$", rest)
            kind = km.group(1) if km else ""
            title = rest[:km.start()].strip() if km else rest
            url = m.group(1) if m.group(1).startswith("http") else BASE + m.group(1)
            if url in seen:
                continue
            seen.add(url)
            scope = "in scope" if START <= d <= END else "out of range"  # all agencies; dated 2020-2026
            rows.append(dict(date=d.isoformat(), item_type=kind, title=title, page_url=url, scope=scope,
                             status="pending" if scope == "in scope" else "skipped", file="", bytes="", sha256=""))
        save(rows)
        if not re.search(rf'href="\?[^"]*page={page + 1}\b', listing.replace("&amp;", "&")):
            break
        page += 1
    report(rows)


def download(batch):
    if not CHROME:
        raise SystemExit("Chrome or Edge not found")
    rows = load()
    todo = [r for r in rows if r["status"] in ("pending", "error")][:batch]
    if not todo:
        print("Nothing pending.")
        return report(rows)
    jobs = [{"url": r["page_url"], "out": os.path.join(OUT, filename(r))} for r in todo]
    tmp = tempfile.mkdtemp(prefix="oigpress-")
    jf = os.path.join(tmp, "jobs.json")
    json.dump(jobs, open(jf, "w", encoding="utf-8"))
    res = subprocess.run(["node", os.path.join(HERE, "mhtml_capture.mjs"), CHROME, jf, os.path.join(tmp, "profile")],
                         capture_output=True, text=True, encoding="utf-8")
    print(res.stdout.strip())
    if res.returncode:
        print(res.stderr.strip())
    for r, j in zip(todo, jobs):
        p = j["out"]
        if os.path.exists(p) and os.path.getsize(p) > 1000 and open(p, "rb").read(4000).find(b"MIME-Version") >= 0:
            data = open(p, "rb").read()
            r.update(status="downloaded", file=os.path.basename(p), bytes=str(len(data)), sha256=hashlib.sha256(data).hexdigest())
        else:
            r["status"] = "error"
    save(rows)
    report(rows)


def report(rows):
    from collections import Counter
    print(f"\nInventory: {INV}")
    print("By scope:", dict(Counter(r["scope"] for r in rows)))
    ins = [r for r in rows if r["scope"] == "in scope"]
    print("In scope by status:", dict(Counter(r["status"] for r in ins)))
    print("In scope by type:", dict(Counter(r["item_type"] for r in ins)))
    print("In scope by year:", dict(sorted(Counter(r["date"][:4] for r in ins).items())))
    print("Skipped (other agency):", [r["title"][:80] for r in rows if r["scope"] == "other agency"])


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "list":
        build_list()
    elif cmd == "download":
        download(int(sys.argv[sys.argv.index("--batch") + 1]) if "--batch" in sys.argv else 20)
    else:
        report(load())
