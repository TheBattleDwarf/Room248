"""Financial Institutions group: banks and other financial institutions referenced in the collection.

Scans document text (summary + extracted text), mind map outlines and report text for a
curated list of financial institutions: commercial, investment, central and development
banks, multilateral lenders, securities firms and brokers, stock exchanges, asset managers
and hedge funds, insurers, sovereign and public funds, payment companies, and private-equity
and venture-capital firms. Matching uses each institution's names and aliases only, so a bare
"bank" never counts ("West Bank", "W.BANKGAZA", "Theresa Banks", "investment banking").

Writes one 🏦 note per institution in "Financial Institutions/", a `financial_institutions`
property and a "Financial institutions" section on each referencing document, map and report,
a "Financial institutions based here" list on country notes, and a Home section.
World Bank and Asian Development Bank move from Organizations/ (keeping their content).

Safe to re-run. Usage: python -I add_financial.py <vault folder> [--dry]
"""
import json, os, re, shutil, sys

VAULT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(os.path.dirname(__file__), "..", ".."))
DRY = "--dry" in sys.argv
FOLDER = "Financial Institutions"
FDIR = os.path.join(VAULT, FOLDER)
COMPILED = "2026-11-29"
E = "🏦"

# kinds, in display order
CB, MDB, COM, INV, BRK, EXC, AM, HF, INS, SWF, PAY, LEA, HOLD, PE, VC = (
    "Central bank", "Multilateral or development finance institution", "Commercial bank",
    "Investment bank or securities firm", "Broker or trading firm", "Stock exchange", "Asset manager",
    "Hedge fund", "Insurer", "Sovereign or public fund", "Payments company", "Leasing company",
    "Financial or investment holding company", "Private equity firm", "Venture capital firm")
KIND_ORDER = [CB, MDB, COM, INV, BRK, EXC, AM, HF, INS, SWF, PAY, LEA, HOLD, PE, VC]

US, CN, CH, UK, DE, NL = "United States", "China", "Switzerland", "United Kingdom", "Germany", "Netherlands"


def f(name, kind, country, hq, pat, note="", moved=None, only=None):
    return dict(name=name, kind=kind, country=country, hq=hq, pat=pat, note=note, moved=moved, only=only or {})


ENT = [
    # central banks
    f("Federal Reserve", CB, US, "Washington, D.C.", r"Federal Reserve(?! Bank of New York)(?: System| Board)?",
      "The U.S. central bank system. The Federal Reserve Bank of New York has its own note."),
    f("Federal Reserve Bank of New York", CB, US, "New York", r"Federal Reserve Bank of New York|\bNY Fed\b"),
    f("European Central Bank", CB, "", "Frankfurt, Germany", r"European Central Bank|\bECB\b"),
    f("Deutsche Bundesbank", CB, DE, "Frankfurt", r"\bBundesbank\b|\bBUNDESBANK\b"),
    f("People's Bank of China", CB, CN, "Beijing", r"People[’']s Bank of China|\bPBO[Cc]\b"),
    # multilateral and development finance
    f("World Bank", MDB, "", "Washington, D.C.", r"World Bank(?: Group)?|(?<![@\w.-])(?:https?://)?(?:[\w-]+\.)*worldbank\.org",
      "Matches include links to worldbank.org.", moved="Organizations"),
    f("International Finance Corporation", MDB, "", "Washington, D.C.", r"International Finance Corporation|\bIFC\b",
      "The World Bank Group's private-sector arm."),
    f("International Monetary Fund", MDB, "", "Washington, D.C.", r"International Monetary Fund|\bIMF\b|(?<![@\w.-])(?:https?://)?(?:www\.)?imf\.org",
      "\"IMF\" also abbreviates Internews' Initiative for Media Freedom in some documents; those uses are not counted."),
    f("Bank for International Settlements", MDB, "", "Basel, Switzerland", r"Bank for International Settlements|\bBIS\b"),
    f("Asian Development Bank", MDB, "", "Manila, Philippines", r"Asian Development Bank|\bADB\b", moved="Organizations"),
    f("African Development Bank", MDB, "", "Abidjan, Côte d'Ivoire", r"African Development Bank|\bAfDB\b|(?<![@\w.-])(?:https?://)?(?:www\.)?afdb\.org",
      "Matches include links to afdb.org."),
    f("Inter-American Development Bank", MDB, "", "Washington, D.C.", r"Inter-American Development Bank|\bIDB(?= Group| Invest)",
      "Includes IDB Invest, its private-sector arm."),
    f("Development Bank of Latin America (CAF)", MDB, "", "Caracas, Venezuela", r"Development Bank of Latin America",
      "Only the full name counts: \"CAF\" in the documents usually means Central America Forward."),
    f("U.S. International Development Finance Corporation", MDB, US, "Washington, D.C.", r"(?:U\.S\. )?International Development Finance Corporation"),
    # commercial and universal banks
    f("Bank of China", COM, CN, "Beijing", r"(?<!People's )(?<!People’s )Bank of China"),
    f("China Construction Bank", COM, CN, "Beijing", r"China Construction Bank", "Includes its subsidiary China Construction Bank Investment Co."),
    f("Industrial and Commercial Bank of China", COM, CN, "Beijing", r"\bICBC\b|Industrial and Commercial Bank of China"),
    f("China Development Bank", COM, CN, "Beijing", r"China Development Bank", "A state policy bank."),
    f("China Merchants Bank", COM, CN, "Shenzhen", r"(?:China )?Merchants Bank"),
    f("China Minsheng Bank", COM, CN, "Beijing", r"(?:China )?Minsheng Bank(?:ing)?"),
    f("Shenzhen Development Bank", COM, CN, "Shenzhen", r"Shenzhen Development Bank"),
    f("Shanghai Huarui Bank", COM, CN, "Shanghai", r"(?:Shanghai )?Huarui Bank"),
    f("Zhejiang Mintai Commercial Bank", COM, CN, "Taizhou, Zhejiang", r"(?:Zhejiang )?Mintai Commercial Bank"),
    f("Wing Lung Bank", COM, CN, "Hong Kong", r"Wing Lung Bank"),
    f("Wealth One Bank of Canada", COM, "Canada", "Toronto", r"Wealth One Bank(?: of Canada)?"),
    f("Alfa-Bank Belarus", COM, "Belarus", "Minsk", r"Alfa[- ]Bank(?: Belarus)?"),
    f("Bank of Tokyo", COM, "Japan", "Tokyo", r"Bank of Tokyo"),
    f("Royal Bank of Canada", COM, "Canada", "Toronto", r"Royal Bank of Canada|\bRBC\b"),
    f("HSBC", COM, UK, "London", r"\bHSBC\b|\bhsbc\b", "Matches include news-story links that name the bank."),
    f("Barclays", COM, UK, "London", r"\bBarclays\b|\bbarclays\b", "Named only in a news-story link."),
    f("Citigroup", COM, US, "New York", r"Citigroup|Citibank|\bCiti\b"),
    f("Banque Paribas", COM, "France", "Paris", r"Banque Paribas", "Now part of BNP Paribas."),
    f("Crédit Agricole Indosuez", COM, "France", "Paris", r"(?:Banque|Crédit Agricole|Credit Agricole) Indosuez", "Includes its predecessor Banque Indosuez."),
    # investment banks and securities firms
    f("Goldman Sachs", INV, US, "New York", r"Goldman,? Sachs"),
    f("Morgan Stanley", INV, US, "New York", r"Morgan Stanley", "Includes its private-equity arm, Morgan Stanley Capital Partners."),
    f("JPMorgan Chase", INV, US, "New York", r"J\.? ?P\.? ?Morgan|JPMorgan(?: Chase)?"),
    f("Merrill Lynch", INV, US, "New York", r"Merrill Lynch", "Now part of Bank of America."),
    f("Lehman Brothers", INV, US, "New York", r"Lehman Brothers|LEHMAN BROTHERS|\bLEHMAN\b"),
    f("Donaldson, Lufkin & Jenrette", INV, US, "New York", r"Donaldson, Lufkin,? &? ?Jenrette|\bDLJ\b"),
    f("Jefferies", INV, US, "New York", r"Jefferies(?: & Company| Group)?"),
    f("Credit Suisse", INV, CH, "Zurich", r"Credit Suisse"),
    f("UBS", INV, CH, "Zurich and Basel", r"\bUBS\b(?! Securities)|Union Bank of Switzerland",
      "Includes UBS Group AG, UBS AG, UBS Asset Management and the predecessor Union Bank of Switzerland. UBS Securities has its own note."),
    f("UBS Securities", INV, "", "", r"UBS Securities",
      "The mind maps use this name for two different firms: UBS Securities LLC, UBS's U.S. broker-dealer, and "
      "UBS Securities Co., Ltd., UBS's Beijing joint venture (the reorganized Beijing Securities). Read each passage to see which one is meant."),
    f("Beijing Securities", INV, CN, "Beijing", r"Beijing Securities", "Reorganized in 2006 as UBS Securities Co., Ltd."),
    f("China International Capital Corporation", INV, CN, "Beijing", r"China International Capital Corp\w*|\bCICC\b"),
    f("China Galaxy Securities", INV, CN, "Beijing", r"China Galaxy Securities"),
    f("Haitong Securities", INV, CN, "Shanghai", r"Haitong Securities"),
    f("Capital Securities", INV, CN, "", r"(?<!UBS )(?<!Beijing )(?<!Galaxy )\bCapital Securities\b"),
    f("Greenwich Capital Markets", INV, US, "Greenwich, Connecticut", r"Greenwich Capital(?: Markets)?"),
    f("National Bank Financial", INV, "Canada", "Montreal", r"National Bank Financial|First Marathon Securities", "Includes its predecessor First Marathon Securities."),
    # brokers and trading firms
    f("Charles Schwab", BRK, US, "Westlake, Texas", r"Charles Schwab"),
    f("Ameritrade", BRK, US, "Omaha, Nebraska", r"Ameritrade"),
    f("Datek Online", BRK, US, "", r"Datek Online(?: Holdings)?"),
    f("Instinet", BRK, US, "New York", r"\bInstinet\b"),
    f("Virtu Financial", BRK, US, "New York", r"Virtu Financial"),
    # stock exchanges
    f("New York Stock Exchange", EXC, US, "New York", r"New York Stock Exchange|\bNYSE\b"),
    f("Nasdaq", EXC, US, "New York", r"\bNASDAQ\b|\bNasdaq\b|\bnasdaq\b", "Matches include ticker labels such as \"NASDAQ: SWI\"."),
    f("Chicago Stock Exchange", EXC, US, "Chicago", r"Chicago Stock Exchange"),
    f("Euronext", EXC, NL, "Amsterdam and Paris", r"\bEuronext\b"),
    f("Hong Kong Exchanges and Clearing", EXC, CN, "Hong Kong", r"Hong Kong [Ss]tock [Ee]xchange|Hong Kong Exchanges(?: and Clearing)?|\bHKE[Xx]\b",
      "Includes the Hong Kong Stock Exchange."),
    f("Shenzhen Stock Exchange", EXC, CN, "Shenzhen", r"Shenzhen [Ss]tock [Ee]xchange"),
    f("Shanghai Stock Exchange", EXC, CN, "Shanghai", r"Shanghai [Ss]tock [Ee]xchange"),
    f("Singapore Exchange", EXC, "Singapore", "Singapore", r"Singapore [Ss]tock [Ee]xchange|\bSGX\b"),
    f("Australian Securities Exchange", EXC, "Australia", "Sydney", r"Australian (?:Stock|Securities) [Ee]xchange|\bASX\b",
      "Matches include ticker labels such as \"ASX:IRI\"."),
    # asset managers
    f("BlackRock", AM, US, "New York", r"BlackRock|Blackrock|Black Rock|\bblackrock\b", "The ⚪ Black Rock mind map is about this firm."),
    f("China Asset Management", AM, CN, "Beijing", r"China Asset Management"),
    f("China Merchants Fund", AM, CN, "Shenzhen", r"China Merchants Fund(?: Management)?"),
    f("Beijing Guoxiang Asset Management", AM, CN, "Beijing", r"Beijing Guoxiang Asset Management"),
    f("DTC Investment Management", AM, CN, "Beijing", r"DTC Investment(?: Management)?|\bDTCIM\b|(?<=Blue Ridge China, )DTC\b"),
    f("Beijing Dingtian Investment Management", AM, CN, "Beijing", r"(?:Beijing )?Dingtian Investment(?: Management)?"),
    f("Noah Private Wealth Management", AM, CN, "Shanghai", r"Noah Private Wealth Management"),
    f("Fullerton Fund Management", AM, "Singapore", "Singapore", r"Fullerton Fund(?: Management)?(?: Company)?|FFMC Holdings"),
    f("Topiary Finance", AM, UK, "London", r"Topiary Finance"),
    # hedge funds
    f("Blue Ridge Capital", HF, US, "New York", r"Blue Ridge (?:Capital|China)", "Includes its China fund, Blue Ridge China."),
    f("GLG Partners", HF, UK, "London", r"GLG Partners"),
    f("Bracebridge Capital", HF, US, "Boston", r"Bracebridge Capital"),
    # insurers
    f("Zurich Insurance Group", INS, CH, "Zurich", r"Zurich Insurance(?: Group)?|Zurich Group|Zurich[’']s (?:Regional|Group)|(?<=Chief Operating Officer of the )Europe General Insurance|(?<=CEO of the )Europe General Insurance"),
    f("Allianz", INS, DE, "Munich", r"\bAllianz\b"),
    f("Prudential Financial", INS, US, "Newark, New Jersey", r"Prudential Financial"),
    f("China Life Insurance", INS, CN, "Beijing", r"(?<!New )China Life(?: Insurance)?"),
    f("New China Life Insurance", INS, CN, "Beijing", r"New China Life(?: Insurance)?"),
    f("Chang'an Liability Insurance", INS, CN, "Beijing", r"Chang[’']an Liability Insurance"),
    f("Australian Reinsurance Pool Corporation", INS, "Australia", "Sydney", r"Australian Reinsurance Pool(?: Corporation)?"),
    # sovereign and public funds
    f("1Malaysia Development Berhad", SWF, "Malaysia", "Kuala Lumpur", r"1Malaysia Development Berhad|\b1MDB\b"),
    f("GIC (Singapore)", SWF, "Singapore", "Singapore", r"Government Investment Corporation|\bGIC\b", "Singapore's sovereign wealth fund."),
    f("Thrift Savings Plan", SWF, US, "Washington, D.C.", r"Thrift Savings Plan", "The U.S. federal employees' retirement savings plan."),
    f("China Development and Investment Corporation", SWF, CN, "", r"China Development and Investment Corporation", "Named as a founding shareholder of UBS Securities Co., Ltd."),
    f("China Guodian Capital Holdings", SWF, CN, "", r"China Guodian Capital Holdings", "Named as a shareholder of UBS Securities Co., Ltd."),
    # payments
    f("Visa", PAY, US, "San Francisco", r"Visa Inc\.?|\bVisa\b(?= (?:across|and|in|Inc))|(?<=at |of |to )Visa\b|VISA Asia"),
    f("Mastercard", PAY, US, "Purchase, New York", r"Master[Cc]ard"),
    f("PayPal", PAY, US, "San Jose, California", r"PayPal"),
    f("Stripe", PAY, US, "San Francisco", r"\bStripe\b"),
    f("Ant Group", PAY, CN, "Hangzhou", r"Ant (?:Group|Financial)", "Formerly Ant Financial."),
    f("Fidelity National Information Services", PAY, US, "Jacksonville, Florida", r"Fidelity National Information Services"),
    f("Mercury Payment Systems", PAY, US, "Durango, Colorado", r"Mercury Payment Systems"),
    f("Blackhawk Network", PAY, US, "Pleasanton, California", r"Blackhawk Network(?: Holdings)?"),
    # leasing
    f("Minsheng Financial Leasing", LEA, CN, "Tianjin", r"Minsheng Financial Leasing", "A subsidiary of China Minsheng Bank."),
    f("Dezhong International Finance Leasing", LEA, CN, "", r"Dezhong International Finance Leasing"),
    # holding companies
    f("Shenglin Financial Group", HOLD, "Canada", "Toronto", r"Shenglin Financial(?: Group)?"),
    f("CITIC Group", HOLD, CN, "Beijing", r"\bCITIC\b(?! Capital| Private)|\bCitic\b(?! Capital| Private)", "A state-owned financial and industrial conglomerate. CITIC Capital and CITIC Private Equity have their own notes."),
    # private equity
    f("The Carlyle Group", PE, US, "Washington, D.C.", r"Carlyle(?: Group)?"),
    f("KKR", PE, US, "New York", r"\bKKR\b|Kohlberg,? Kravis,? Roberts(?: & Co\w*)?"),
    f("Blackstone", PE, US, "New York", r"\bBlackstone\b"),
    f("Bain Capital", PE, US, "Boston", r"Bain Capital"),
    f("TPG", PE, US, "Fort Worth, Texas", r"\bTPG(?: Capital)?\b"),
    f("Silver Lake", PE, US, "Menlo Park, California", r"Silver Lake(?: Partners)?|SILVER LAKE", "The 📑 SILVER LAKE outline report and the ⚪ Solar Winds map are about this firm."),
    f("Thoma Bravo", PE, US, "Chicago", r"Thoma Bravo|THOMA BRAVO"),
    f("GTCR", PE, US, "Chicago", r"Golder,? Thoma,? Cressey,? Rauner|\bGTCR\b", "Golder, Thoma, Cressey, Rauner."),
    f("Cressey & Company", PE, US, "Chicago", r"Cressey & Company"),
    f("Summit Partners", PE, US, "Boston", r"Summit Partners"),
    f("Providence Equity Partners", PE, US, "Providence, Rhode Island", r"Providence Equity(?: Partners)?"),
    f("Thomas H. Lee Partners", PE, US, "Boston", r"Thomas H\. Lee Partners"),
    f("Saban Capital Group", PE, US, "Los Angeles", r"Saban Capital(?: Group)?"),
    f("Cerberus Capital Management", PE, US, "New York", r"Cerberus(?: Capital(?: Management)?)?"),
    f("Staple Street Capital", PE, US, "New York", r"Staple Street(?: Capital)?", "The private-equity firm that bought Dominion Voting Systems in 2018."),
    f("State Street Capital", PE, "", "", r"State Street Capital",
      "Named once in the Dominion and GA VOTE FRAUD maps as the general partner of the issuer in a Staple Street Capital filing. "
      "It is not State Street Corporation, and the map may mean Staple Street Capital."),
    f("First Chicago Venture Capital", PE, US, "Chicago", r"First Chicago (?:Equity Group|Investment Corporation|Venture Capital)",
      "The private-equity arm of First Chicago bank, also called First Chicago Equity Group and First Chicago Investment Corporation."),
    f("Primavera Capital Group", PE, CN, "Hong Kong and Beijing", r"Primavera Capital(?: Group)?"),
    f("Hony Capital", PE, CN, "Beijing", r"Hony Capital"),
    f("CDH Investments", PE, CN, "Beijing", r"CDH Investments|\bCDH\b"),
    f("CITIC Capital", PE, CN, "Hong Kong", r"CITIC Capital|Citic Capital"),
    f("CITIC Private Equity", PE, CN, "Beijing", r"(?:CITIC|Citic) Private Equity(?: Funds?)?(?: Management)?"),
    f("China Equity Group", PE, CN, "Beijing", r"China Equity(?: Group)?"),
    f("GL Capital", PE, CN, "Hong Kong", r"\bGL Capital(?: Group)?"),
    f("Prometheus Capital", PE, CN, "Beijing", r"Prometheus Capital"),
    f("AE Industrial Partners", PE, US, "Boca Raton, Florida", r"AE Industrial Partners"),
    f("AFV Partners", PE, US, "", r"AFV Partners"),
    f("Arbor Investments", PE, US, "Chicago", r"Arbor Investments"),
    f("Aterian Investment Partners", PE, US, "New York", r"Aterian Investment(?: Partners)?"),
    f("Brighton Park Capital", PE, US, "Greenwich, Connecticut", r"Brighton Park Capital"),
    f("Capitol Peak Partners", PE, US, "", r"Capitol Peak Partners"),
    f("Clearview Capital", PE, US, "Stamford, Connecticut", r"Clearview Capital"),
    f("EW Healthcare Partners", PE, US, "New York", r"EW Healthcare(?: Partners)?"),
    f("Emerald Lake Capital", PE, US, "", r"Emerald Lake Capital"),
    f("Harbour Point Capital", PE, US, "", r"Harbour Point Capital"),
    f("Hidden Harbor Capital Partners", PE, US, "Boca Raton, Florida", r"Hidden Harbor Capital(?: Partners)?"),
    f("Kingswood Capital Management", PE, US, "Los Angeles", r"Kingswood Capital(?: Management)?"),
    f("Landmark Partners", PE, US, "Simsbury, Connecticut", r"Landmark Partners"),
    f("Leeds Equity Partners", PE, US, "New York", r"Leeds Equity Partners"),
    f("Levine Leichtman Capital Partners", PE, US, "Los Angeles", r"Levine Leichtman Capital Partners"),
    f("McCarthy Capital", PE, US, "Omaha, Nebraska", r"McCarthy Capital"),
    f("Millpond Equity Partners", PE, US, "", r"Millpond Equity(?: Partners)?"),
    f("NexPhase Capital", PE, US, "New York", r"NexPhase Capital"),
    f("O2 Investment Partners", PE, US, "", r"O2 Investment Partners"),
    f("Periscope Equity", PE, US, "Chicago", r"Periscope Equity"),
    f("Primus Capital", PE, US, "Cleveland, Ohio", r"Primus Capital"),
    f("Rockbridge Growth Equity", PE, US, "Detroit, Michigan", r"Rockbridge Growth Equity"),
    f("Rotunda Capital Partners", PE, US, "", r"Rotunda Capital Partners"),
    # venture capital
    f("Sequoia Capital", VC, US, "Menlo Park, California", r"Sequoia Capital(?: China)?|SEQUOIA CAPITAL",
      "Only \"Sequoia Capital\" counts: a bare \"Sequoia\" in the Dominion maps means Sequoia Voting Systems.",
      only={"China Entrepreneur Club AKA China Inc": r"Founder of Sequoia\b"}),
    f("Northern Light Venture Capital", VC, CN, "Beijing", r"Northern Light (?:Venture Capital|VC)"),
    f("Legend Capital", VC, CN, "Beijing", r"Legend Capital"),
    f("China Broadband Capital", VC, CN, "Beijing", r"China Broadband Capital(?: Partners)?"),
    f("CenterPoint Ventures", VC, US, "Dallas", r"CenterPoint Ventures"),
    f("Integral Capital Partners", VC, US, "Menlo Park, California", r"Integral Capital Partners"),
    f("JetBlue Technology Ventures", VC, US, "", r"JetBlue Technology Ventures"),
]

# Spans that never count.
EXCL = re.compile("|".join([
    r"Initiative for Media Freedom \(IMF\)", r"Internews IMF", r"organized by IMF",
    r"Sequoia Voting Systems",
    r"Vanguard Field Strategies",
    r"Federal Reserve Bank of New York(?= and similar)",  # README-style phrase, safety only
]))

NOTES_DIRS = ["People", "Organizations", "Countries", "Topics", "Universities", "Maps", "Reports", "Media", "States", "Documents"]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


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
    text = s["text"]
    bad = [(m.start(), m.end()) for m in EXCL.finditer(text)]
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


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    seen = set()
    for e in ENT:
        assert not re.search(r'[\\/:*?"<>|]', e["name"]), f"not a valid file name: {e['name']}"
        assert e["name"] not in seen, f"duplicate: {e['name']}"
        seen.add(e["name"])
        for d in NOTES_DIRS:
            if d != e["moved"]:
                assert not os.path.exists(os.path.join(VAULT, d, e["name"] + ".md")), f"name clash: {d}/{e['name']}"
        e["rx"] = re.compile(e["pat"])
        e["only"] = {k: re.compile(v) for k, v in e["only"].items()}
    sources = []
    for kind in ("Documents", "Maps", "Reports"):
        for fn in sorted(os.listdir(os.path.join(VAULT, kind))):
            if fn.endswith(".md"):
                p = os.path.join(VAULT, kind, fn)
                t = open(p, encoding="utf-8").read()
                sources.append(dict(kind=kind, name=fn[:-3], path=p, text=re.sub(r"\s+", " ", scan_region(p, kind)), date=fm_get(t, "date") or ""))
    hits = {e["name"]: [] for e in ENT}
    for s in sources:
        for e in ENT:
            ms = find(e, s)
            if ms:
                hits[e["name"]].append((s, len(ms), snippet(s["text"], ms[0]), ms))
    if DRY:
        for e in ENT:
            h = hits[e["name"]]
            print(f"{len(h):3d} files  {e['name']}  [{e['kind']}]")
            for s, n, sn, ms in h:
                forms = sorted({m.group(0) for m in ms})
                print(f"        {s['kind'][:3]} {s['name'][:48]} ({n}) {forms[:5]}")
        print("zero-hit:", [e["name"] for e in ENT if not hits[e["name"]]])
        return
    write_all(sources, hits)


def remove_additions(t):
    t = re.sub(r"(?m)^financial_institutions: .*\n", "", t)
    t = re.sub(r"\n## Financial institutions(?: based here)?\n.*?(?=\n## |\Z)", "", t, flags=re.S)
    return t.rstrip() + "\n"


def write_all(sources, hits):
    os.makedirs(FDIR, exist_ok=True)
    active = [e for e in ENT if hits[e["name"]]]
    names = {e["name"] for e in active}
    # move existing notes (one time) and retarget their link aliases across the vault
    for e in active:
        src = os.path.join(VAULT, e["moved"] or "", e["name"] + ".md")
        if e["moved"] and os.path.exists(src):
            shutil.move(src, os.path.join(FDIR, e["name"] + ".md"))
            for root, _, files in os.walk(VAULT):
                if ".obsidian" in root or "_Sources" in root:
                    continue
                for fn in files:
                    if fn.endswith(".md"):
                        p = os.path.join(root, fn)
                        t = open(p, encoding="utf-8").read()
                        t2 = t.replace(f"|🔵 {e['name']}]]", f"|{E} {e['name']}]]")
                        if t2 != t:
                            open(p, "w", encoding="utf-8", newline="\n").write(t2)
    for fn in os.listdir(FDIR):
        t = open(os.path.join(FDIR, fn), encoding="utf-8").read()
        if fn[:-3] not in names and 'generated_by: "add_financial"' in t:
            os.remove(os.path.join(FDIR, fn))
    for e in active:
        write_entity(e, hits[e["name"]])
    # documents, maps, reports
    by_src = {}
    for e in active:
        for s, *_ in hits[e["name"]]:
            by_src.setdefault(s["path"], []).append(e)
    for s in sources:
        t0 = open(s["path"], encoding="utf-8").read()
        t = remove_additions(t0)
        es = sorted(by_src.get(s["path"], []), key=lambda e: e["name"].lower())
        if es:
            fm_end = t.index("\n---\n", 4)
            t = t[:fm_end] + "\nfinancial_institutions: " + json.dumps([f"[[{e['name']}]]" for e in es], ensure_ascii=False) + t[fm_end:]
            links = ", ".join(f"[[{e['name']}|{E} {e['name']}]]" for e in es)
            anchors = ["\n## Original document", "\n## Map outline", "\n## Extracted text", "\n## Spreadsheet contents", "\n## Video"]
            pos = min([t.find(a) for a in anchors if t.find(a) >= 0] or [len(t)])
            t = t[:pos].rstrip("\n") + "\n\n## Financial institutions\n" + links + "\n\n" + t[pos:].lstrip("\n")
        if t != t0:
            open(s["path"], "w", encoding="utf-8", newline="\n").write(t)
    # countries
    by_country = {}
    for e in active:
        if e["country"]:
            by_country.setdefault(e["country"], []).append(e["name"])
    for fn in os.listdir(os.path.join(VAULT, "Countries")):
        p = os.path.join(VAULT, "Countries", fn)
        t0 = open(p, encoding="utf-8").read()
        t = remove_additions(t0)
        ns = sorted(by_country.get(fn[:-3], []), key=str.lower)
        if ns:
            t = t.rstrip() + "\n\n## Financial institutions based here\n" + ", ".join(f"[[{n}|{E} {n}]]" for n in ns) + "\n"
        if t != t0:
            open(p, "w", encoding="utf-8", newline="\n").write(t)
    write_home(active, hits)
    counts = {e["name"]: [sum(1 for x in hits[e["name"]] if x[0]["kind"] == k) for k in ("Documents", "Maps", "Reports")] for e in active}
    print(json.dumps({"total": len(active), "by_kind": {k: sum(1 for e in active if e["kind"] == k) for k in KIND_ORDER},
                      "zero_hit": [e["name"] for e in ENT if not hits[e["name"]]], "counts": counts}, ensure_ascii=False))


def write_home(active, hits):
    p = os.path.join(VAULT, "Home.md")
    if not os.path.exists(p):
        return
    cnt = {e["name"]: len(hits[e["name"]]) for e in active}
    nd = sum(1 for e in active if any(x[0]["kind"] == "Documents" for x in hits[e["name"]]))
    lines = ["## Financial institutions",
             f"{len(active)} banks and other financial institutions are named in the documents, mind maps or reports. "
             f"{nd} of them appear in the documents themselves; most of the rest come from the China Entrepreneur Club, "
             "Dominion, GA VOTE FRAUD and Solar Winds maps and the reports. Counts are the number of documents, maps and "
             "reports that name each one. Matching uses each institution's names and aliases, so a bare \"bank\" never counts. "
             "Document, map and report notes have a `financial_institutions` property and a Financial institutions section.", ""]
    for k in KIND_ORDER:
        ks = sorted([e for e in active if e["kind"] == k], key=lambda e: (-cnt[e["name"]], e["name"].lower()))
        if ks:
            lines.append(f"**{k} ({len(ks)}):** " + ", ".join(f"[[{e['name']}|{E} {e['name']}]] ({cnt[e['name']]})" for e in ks))
            lines.append("")
    h = open(p, encoding="utf-8").read()
    h = re.sub(r"## Financial institutions\n.*?(?=\n## )", "", h, flags=re.S)
    h = h.replace("\n## Topics\n", "\n" + "\n".join(lines) + "\n## Topics\n", 1)
    h = re.sub(r"(?m)^- 🏦 .*\n", "", h)
    h = re.sub(r"(?m)^(- 🗽 .*\n)", lambda m: m.group(1) + f"- {E} Financial institutions ({len(active)})\n", h, count=1)
    h = re.sub(r"\n{3,}", "\n\n", h)
    open(p, "w", encoding="utf-8", newline="\n").write(h)


def write_entity(e, h):
    path = os.path.join(FDIR, e["name"] + ".md")
    docs = sorted([x for x in h if x[0]["kind"] == "Documents"], key=lambda x: (x[0]["date"] or "9999", x[0]["name"]))
    maps = [x for x in h if x[0]["kind"] == "Maps"]
    reps = sorted([x for x in h if x[0]["kind"] == "Reports"], key=lambda x: x[0]["date"])
    c = e["country"]
    clink = f"[[{c}|🟢 {c}]]" if c and os.path.exists(os.path.join(VAULT, "Countries", c + ".md")) else (c or "International" if e["kind"] == MDB else c or "—")
    parts = []
    for n, w in ((len(docs), "document"), (len(maps), "mind map"), (len(reps), "report")):
        if n:
            parts.append(f"{n} {w}{'s' if n > 1 else ''}")
    refs = " and ".join([", ".join(parts[:-1]), parts[-1]] if len(parts) > 1 else parts)
    where = e["hq"] or c
    lead = f"{e['kind']}" + (f", {where}" if where else "")
    lead = lead + ("" if lead.endswith(".") else ".") + f" Referenced in {refs}." + (f" {e['note']}" if e["note"] else "")
    fm = {"cssclasses": ["type-finance"], "type": "financial institution", "finance_kind": e["kind"], "country": c, "headquarters": e["hq"],
          "document_count": len(docs), "map_count": len(maps), "report_count": len(reps),
          "documents": [f"[[{x[0]['name']}]]" for x in docs], "mind_maps": [f"[[{x[0]['name']}]]" for x in maps],
          "reports": [f"[[{x[0]['name']}]]" for x in reps],
          "tags": ["financial-institution", "finance/" + slug(e["kind"])], "generated_by": "add_financial", "compiled": COMPILED}
    gen = ["| Field | Value |", "|---|---|", f"| Kind | {e['kind']} |", f"| Country | {clink} |"]
    if e["hq"]:
        gen.append(f"| Headquarters | {e['hq']} |")
    gen += [f"| Documents | {len(docs)} |", f"| Mind maps | {len(maps)} |", f"| Reports | {len(reps)} |"]
    sec = ["", "## References in the collection",
           "Each entry shows the number of matches and the first matching passage. Matches use the institution's names and aliases.", ""]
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
    if e["moved"] and os.path.exists(path) and "generated_by" not in open(path, encoding="utf-8").read().split("\n---", 1)[0]:
        # moved note: keep its original content, restyle it, refresh the table and references section
        t = open(path, encoding="utf-8").read()
        mm = re.match(r"---\n(.*?)\n---\n", t, re.S)
        body = t[mm.end():]
        old = dict(l.split(": ", 1) for l in mm.group(1).split("\n") if ": " in l)
        fm["moved_from"] = e["moved"]
        keep = {k: v for k, v in old.items() if k not in fm and k not in ("cssclasses", "type", "category", "tags", "moved_from") and v != '""'}
        tags = [x for x in json.loads(old.get("tags", "[]")) if x not in ("organization", "other") and not x.startswith(("finance", "financial-institution"))]
        fm["tags"] = fm["tags"] + tags
        del fm["generated_by"]
        fm_lines = [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fm.items()] + [f"{k}: {v}" for k, v in keep.items()]
        body = re.sub(r"^# [🔵🏦] ", f"# {E} ", body, count=1, flags=re.M)
        body = re.sub(r"(?m)^> .*$", lambda x: "> " + lead, body, count=1)
        body = re.sub(r"\n## References in the collection\n.*?(?=\n## |\Z)", "", body, flags=re.S).rstrip() + "\n"
        body = re.sub(r"\n\| Field \| Value \|\n\|---\|---\|\n(?:\|.*\|\n)*", "\n", body, count=1)
        body = re.sub(r"(^# .*\n\n> .*\n)", lambda x: x.group(1) + "\n" + "\n".join(gen) + "\n", body, count=1, flags=re.M)
        body = re.sub(r"\n{3,}", "\n\n", body)
        out = "---\n" + "\n".join(fm_lines) + "\n---\n" + body.rstrip() + "\n" + "\n".join(sec)
    else:
        out = "---\n" + "\n".join(fm_lines) + "\n---\n\n" + f"# {E} {e['name']}\n\n> {lead}\n\n" + "\n".join(gen) + "\n" + "\n".join(sec)
    open(path, "w", encoding="utf-8", newline="\n").write(out.rstrip() + "\n")


if __name__ == "__main__":
    main()
