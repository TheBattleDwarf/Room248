"""Social Media group: platforms, named influencers and accounts, and named programs that use social media.

Scans document text (summary + extracted text), mind map outlines and report text for a curated
list of entities in four families:
  - platforms (social networks, video platforms, messaging apps, analytics tools)
  - influencers, and named social media accounts and channels
  - named programs, campaigns and activities that the text ties to social media, whether run by a
    platform (Meta's Trusted Partner Program, YouTube Creator Cohorts), by USAID or its partners
    (the Summit for Democracy influencer campaign, El Kul, Fruits of Heroism), or by adversaries
    (Internet Research Agency, the "Bitter Truth" Telegram channel)
  - an index note, "Social Media Use Index", that collects every explicit reference to using social
    media (posting, boosting, ad buys, campaigns, pages and accounts, hashtags), named or not.

Writes one 📱 note per entity in "Social Media/", a `social_media` property and a "Social media"
section on each referencing document, map and report, a "Social media" list on country notes, and
a Home section. Platform notes move from Organizations/ and Anatoly Shariy moves from Media/,
keeping their content.

Safe to re-run. Usage: python -I add_social.py <vault folder> [--dry]
"""
import json, os, re, shutil, sys

VAULT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(os.path.dirname(__file__), "..", ".."))
DRY = "--dry" in sys.argv
FOLDER = "Social Media"
SDIR = os.path.join(VAULT, FOLDER)
COMPILED = "2026-11-29"
E = "📱"
OLD_EMOJI = {"Organizations": "🔵", "Media": "📰"}

SN, VID, MSG, MICRO, PRO, FORUM, LIVE, BLOG, TOOL = (
    "Social network", "Video platform", "Messaging app", "Microblogging platform", "Professional network",
    "Forum or community platform", "Livestreaming platform", "Blogging platform", "Social media analytics tool")
INF, ACCT = "Influencer", "Social media account or channel"
PPROG, UPROG, IO = "Platform program", "USAID or partner program or campaign", "Influence operation"
IDX = "Index"
KIND_ORDER = [SN, VID, MSG, MICRO, PRO, FORUM, LIVE, BLOG, TOOL, INF, ACCT, PPROG, UPROG, IO, IDX]
FAMILY = {k: "platform" for k in (SN, VID, MSG, MICRO, PRO, FORUM, LIVE, BLOG, TOOL)}
FAMILY.update({INF: "influencer", ACCT: "account", PPROG: "program", UPROG: "program", IO: "influence-operation", IDX: "index"})
US, CN = "United States", "China"

PLAT = r"(?:social media|social network\w*|Facebook|FB|Instagram|Twitter|YouTube|Youtube|YT|TikTok|WhatsApp|Telegram|Meta)"


def s(name, kind, country, pat, note="", moved=None, title_pat=None, title_extra=None, parent=None):
    """title_pat/title_extra: in sources whose name matches title_pat, title_extra also counts."""
    return dict(name=name, kind=kind, country=country, pat=pat, note=note, moved=moved,
                title_pat=title_pat, title_extra=title_extra, parent=parent)


ENT = [
    # platforms
    s("Facebook", SN, US, r"Facebook|(?<![@\w.])\bFB\b(?!\.com)|(?<![@\w])facebook\.com", "Owned by Meta, which has its own 🔵 note.", moved="Organizations"),
    s("Facebook Messenger", MSG, US, r"(?:Facebook |FB )?Messenger\b|FACEBOOK MESSENGER"),
    s("Instagram", SN, US, r"Instagram|INSTAGRAM", "Owned by Meta.", moved="Organizations"),
    s("WhatsApp", MSG, US, r"Whats[Aa]pp|WHATSAPP|WHATSPP", "Owned by Meta.", moved="Organizations"),
    s("Twitter", MICRO, US, r"Twitter|TWITTER|\b[Tt]weet\w*|(?<![@\w])twitter\.com|\bX \(formerly Twitter\)", "Renamed X in 2023. Matches include \"tweet\".", moved="Organizations"),
    s("TikTok", VID, CN, r"Tik ?Tok|TIKTOK|Douyin", "Owned by ByteDance (China).", moved="Organizations"),
    s("YouTube", VID, US, r"You ?Tube|Youtube|YOUTUBE|\bYT\b|(?<![@\w])youtube\.com|youtu\.be", "Owned by Google (Alphabet). Matches include the abbreviation \"YT\".", moved="Organizations"),
    s("Telegram", MSG, "", r"\bTelegram\b|TELEGRAM", moved="Organizations"),
    s("Signal", MSG, US, r"\bSignal\b(?! of)", moved="Organizations"),
    s("Viber", MSG, "", r"\bViber\b|\bVIBER\b"),
    s("WeChat", MSG, CN, r"WeChat|WECHAT|Weixin"),
    s("Weibo", MICRO, CN, r"Weibo"),
    s("LINE", MSG, "", r"\bLINE \(\d+\)|LINE messaging|Line app"),
    s("imo", MSG, "", r"\bIMO \(\d+\)"),
    s("KakaoTalk", MSG, "South Korea", r"Kakao ?Talk|KAKAOTALK"),
    s("Zalo", MSG, "Vietnam", r"\bZalo\b|\bZALO\b"),
    s("VKontakte", SN, "Russia", r"VKontakte|\bVK\b|(?<![@\w])vk\.com"),
    s("Momo", SN, CN, r"\bMomo\b"),
    s("Snapchat", SN, US, r"Snapchat"),
    s("Reddit", FORUM, US, r"\bReddit\b|(?<![@\w])reddit\.com"),
    s("LinkedIn", PRO, US, r"Linked[Ii]n|(?<![@\w])linkedin\.com", "Owned by Microsoft. In the mind maps, \"From LinkedIn\" marks profile details copied from LinkedIn."),
    s("Pinterest", SN, US, r"Pinterest"),
    s("Discord", FORUM, US, r"\bDiscord\b"),
    s("Twitch", LIVE, US, r"\bTwitch\b"),
    s("Parler", SN, US, r"\bParler\b"),
    s("Tumblr", BLOG, US, r"Tumblr"),
    s("Medium", BLOG, US, r"(?<![@\w])medium\.com|\bon Medium\b|Medium post"),
    s("CrowdTangle", TOOL, US, r"Crowd ?Tangle", "Meta's social media monitoring tool, shut down in August 2024.", moved="Organizations"),
    # influencers and accounts
    s("Anatoly Shariy", INF, "Ukraine", r"Anatol(?:y|ii) Shari[yi]|Shariy", "The documents describe him as a popular pro-Kremlin blogger with about 1 million views per video on YouTube and TikTok.", moved="Media"),
    s("Mutya Bautista", ACCT, "Philippines", r"Mutya Bautista", "A sock-puppet Facebook account that Rappler found using a Korean pop star's photo."),
    s("Bitter Truth (Ачуу чындык)", ACCT, "Kyrgyzstan", r"Ачуу чындык|Bitter Truth",
      "A Telegram channel, with an affiliated YouTube channel and TikTok account, that posted allegations about USAID's Kyrgyzstan Mission Director. The FMI content package calls it a foreign malign influence channel."),
    s("Media Unlocked", ACCT, CN, r"Media Unlocked", "China Daily's TikTok account. China Daily alleged that USAID funds campaigns against it."),
    s("BlueSky_Report", ACCT, "", r"BlueSky_Report", "A Twitter account whose posts the Dominion and GA VOTE FRAUD maps cite as sources."),
    # platform programs
    s("Meta Trusted Partner Program", PPROG, US,
      r"Trusted Partners? (?:Program|Programme|Network)|\bTPP\b|(?:Meta|Facebook|FB)(?:'s|’s)? Trusted Partners?|Trusted Partners? (?:of|with|for) (?:Meta|Facebook)",
      "Meta's channel for vetted civil society groups to report harmful content and account problems. Also called the Trusted Partners Program and Trusted Partner Network.",
      title_pat=r"Trusted Partner|TPP", title_extra=r"Trusted Partners?"),
    s("Meta Third-Party Fact-Checking Program", PPROG, US, r"[Tt]hird[- ][Pp]arty [Ff]act[- ]?[Cc]heck\w*(?: [Pp]rogram)?|\b3PFC\b"),
    s("Meta Cross Check Program", PPROG, US, r"Cross Check Program|[Cc]ross-[Cc]heck [Pp]rogram|XCheck", "A program that gives extra review to posts from listed accounts, such as vetted media outlets."),
    s("Meta ThreatExchange", PPROG, US, r"Threat ?Exchange", "Meta's platform for sharing threat signals."),
    s("Facebook Information Hubs", PPROG, US, r"(?:Facebook|Meta)(?:'s|’s)? Information Hubs?"),
    s("Boost Your Cause", PPROG, "El Salvador", r"Boost Your Cause", "A Meta training for civil society organizations, held in early 2023 under USAID's Citizens Empowered Activity."),
    s("MetaDay", PPROG, "Mexico", r"MetaDay", "A Meta event in Villahermosa, Tabasco (Aug 2023) on training small businesses to use WhatsApp, Instagram and Facebook."),
    s("We Think Digital", PPROG, "Indonesia", r"We Think Digital|\bWTD\b", "Meta's digital literacy program, run in Indonesia with Love Frankie and USAID."),
    s("Meta University Challenge (Saring Daring)", PPROG, "Indonesia", r"Saring Daring|University Challenge", "A We Think Digital student challenge on digital literacy.", parent="We Think Digital"),
    s("Facebook for Health Behavior Change", PPROG, "Jordan", r"Facebook for Health Behavio(?:u)?r Change", "A six-week Facebook training that USAID Jordan health staff took."),
    s("YouTube Creator Cohorts", PPROG, "", r"[Cc]reat(?:or|ive) [Cc]ohorts?",
      "A proposed co-branded USAID-YouTube program to give about 25 creators and journalists per region startup funds, equipment and training."),
    s("YouTube Trusted Flagger Program", PPROG, US, r"[Tt]rusted [Ff]laggers?(?: [Pp]rogram)?"),
    s("YouTube Partner Program", PPROG, US, r"YouTube(?:'s|’s)? Partner(?:ship)? Pro[gq]ram|\bYPP\b", "YouTube's program that lets creators monetize their videos."),
    s("Twitter Birdwatch", PPROG, US, r"Birdwatch", "Twitter's crowdsourced note feature, later renamed Community Notes."),
    # USAID and partner programs and campaigns
    s("Second Summit for Democracy Social Media Influencer Campaign", UPROG, US,
      r"Social Media Call to Action Influencer Campaign|Call to Action Influencer|Social Media Influencer (?:Campaign|Outreach)|#SummitForDemocracy|CALL TO ACTION MESSAGE",
      "A USAID-State Department campaign (March 2023) asking missions to invite non-U.S. influencers to post #SummitForDemocracy videos for possible amplification on U.S. government accounts."),
    s("Anti-Viral Media Squad", UPROG, "Moldova", r"Anti-Viral Media Squad", "A USAID \"Advancing Integrity in Media\" pilot that trains a network of media creators to answer disinformation on social media."),
    s("United Against Coronavirus", UPROG, "Libya", r"United Against Coronavirus", "A COVID-19 prevention campaign that OTI's Libya Transition Initiative amplified through billboards, text messages, videos and Facebook."),
    s("El Kul", UPROG, "Libya", r"El Kul\b", "A Facebook page for Libyan audiences that BBC Media Action runs with USAID support."),
    s("Fruits of Heroism", UPROG, "Georgia", r"Fruits of Heroism", "A social media campaign that the Georgia Information Integrity Project developed with Georgian partners."),
    s("Georgia Information Integrity Project", UPROG, "Georgia", r"Georgia(?:n|’s|'s)? Information Integrity (?:Project|Program)|\bGIIP\b", "Developed the Fruits of Heroism social media campaign."),
    s("Media Initiatives and Partnerships Support (MIPS)", UPROG, "", r"Media Initiatives and Partnerships Support|\bMIPS\b",
      "A USAID media literacy program in Serbia that ran a social media campaign and trained social media influencers."),
    s("Media Program in Ukraine (MPU)", UPROG, "Ukraine", r"Media Program in Ukraine|\bMPU\b",
      "Supported a blogger whose disinformation videos reached 1.3 million views on TikTok and 1.8 million on YouTube, and partner outlets' YouTube shows such as Unscammed."),
    s("Unscammed", UPROG, "Ukraine", r"Unscammed", "A Bihus.info YouTube show that exposed a bribery scheme in the Ukrainian Navy (March 2021)."),
    s("Media-Gorod", UPROG, "Kazakhstan", r"Media-Gorod|quizmediagorod",
      "A media literacy quiz by USAID's Central Asia Media Program (MediaCAMP), promoted on the @quizmediagorod Instagram account."),
    s("Advancing Media Literacy for New Digital Arrivals", UPROG, "Indonesia",
      r"Media Literacy for New Digital Arrivals|\(AML(?:’s|'s)?\)|\bthe AML\b|\bAML(?:’s|'s) ",
      "A USAID media literacy activity (2018-2022, with Moonshot) aimed at people who recently began using social media. Also called AML."),
    s("Flower Speech Campaign (Panzagar)", UPROG, "Burma", r"Flower Speech|Panzagar", "A Myanmar civil society campaign against hate speech on social media, founded in 2014 by Nay Phone Latt."),
    s("Twitter Spaces Event with Administrator Power (May 2022)", UPROG, "Ukraine", r"Twitter Spaces",
      "A Twitter Spaces conversation between Administrator Power and Ukrainian journalists on World Press Freedom Day, 3 May 2022, arranged with Twitter."),
    # influence operations
    s("Internet Research Agency", IO, "Russia", r"Internet Research Agency|(?<=\()IRA(?=\))", "Russia's \"troll farm\", which ran fake accounts on Twitter and other platforms."),
    s("Dragonbridge", IO, CN, r"Dragonbridge|DRAGONBRIDGE", "A China-linked influence network tracked by Google's Threat Analysis Group."),
    s("Myanmar Military Network", IO, "Burma", r"M(?:ya|ny)n?mar Military Network", "A Facebook network linked to Myanmar's military, documented by Graphika (2020)."),
]

# index of explicit uses of social media
USE = (r"(?:social media|Facebook|FB|Instagram|Twitter|YouTube|Youtube|YT|TikTok|WhatsApp|Telegram) "
       r"(?:campaigns?|ads?|advert\w*|pages?|accounts?|channels?|posts?|live|groups?|presence|outreach|strategy|handles?|influencers?)\b"
       r"|\b(?:boost\w*|promot\w+|amplif\w+|post(?:s|ed|ing)?|publish\w*|disseminat\w+|shar(?:e|ed|ing)|launch\w*|run(?:s|ning)?|upload\w*) "
       r"(?:[\w’'-]+ ){0,5}(?:on|via|through|across) (?:their |our |its |the )?(?:social media|Facebook|FB|Instagram|Twitter|YouTube|TikTok|WhatsApp|Telegram|USG accounts)\b"
       r"|\bad[- ]buy\b|\bpaid promotion\b|\bhashtag\b|\\?#[A-Z][A-Za-z]{3,}\b")
ENT.append(s("Social Media Use Index", IDX, "", USE,
             "Every passage that explicitly refers to using social media: posting, boosting, ad buys, campaigns, pages and accounts, influencers and hashtags. "
             "It covers unnamed activities too, such as USAID's 2022 ad-buy campaign in Kenya."))

EXCL = re.compile("|".join([
    r"\S+@\S+\.(?:com|org|gov)",       # email addresses (fb.com, google.com staff)
    r"Signal of\b",
    r"Momo Challenge",
]))

NOTES_DIRS = ["People", "Organizations", "Countries", "Topics", "Universities", "Maps", "Reports", "Media", "States", "Documents", "Financial Institutions"]


def slug(x):
    return re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-")


def scan_region(path, kind):
    t = open(path, encoding="utf-8").read()
    summ = re.search(r"^> (.+)$", t, re.M)
    sm = (summ.group(1) + "\n") if summ else ""
    if kind == "Maps":
        i = t.find("## Map outline")
        return sm + (t[i:] if i >= 0 else "")
    for h in ("## Extracted text", "## Spreadsheet contents"):
        i = t.find(h)
        if i >= 0:
            return sm + t[i:]
    return sm


def snippet(text, mt, width=110):
    a, b = max(0, mt.start() - width), min(len(text), mt.end() + width)
    x = re.sub(r"\s+", " ", text[a:b]).strip().replace("|", "/").replace("*", "").replace("_", "").replace("[[", "").replace("]]", "")
    x = re.sub(r"\S+@\S+\.[a-z]{2,};?", "", x)
    x = re.sub(r"\\(?=[\[\]^#$])", "", x)
    x = re.sub(r"(?<![\w&])#(?=\w)", "#\u200b", x)  # keep hashtags from becoming Obsidian tags
    return f"*…{x}…*"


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


def find(e, src):
    text = src["text"]
    bad = [(m.start(), m.end()) for m in EXCL.finditer(text)]
    ms = list(e["rx"].finditer(text))
    if e["title_rx"] and e["title_rx"].search(src["name"]):
        ms += list(e["extra_rx"].finditer(text))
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
        e["title_rx"] = re.compile(e["title_pat"]) if e["title_pat"] else None
        e["extra_rx"] = re.compile(e["title_extra"]) if e["title_extra"] else None
    sources = []
    for kind in ("Documents", "Maps", "Reports"):
        for fn in sorted(os.listdir(os.path.join(VAULT, kind))):
            if fn.endswith(".md"):
                p = os.path.join(VAULT, kind, fn)
                t = open(p, encoding="utf-8").read()
                sources.append(dict(kind=kind, name=fn[:-3], path=p, text=re.sub(r"\s+", " ", scan_region(p, kind)), date=fm_get(t, "date") or ""))
    hits = {e["name"]: [] for e in ENT}
    for src in sources:
        for e in ENT:
            ms = find(e, src)
            if ms:
                hits[e["name"]].append((src, len(ms), snippet(src["text"], ms[0]), ms))
    if DRY:
        for e in ENT:
            h = hits[e["name"]]
            print(f"{len(h):3d} files  {e['name']}  [{e['kind']}]")
            for src, n, sn, ms in h[:60]:
                forms = sorted({m.group(0) for m in ms})
                print(f"        {src['kind'][:3]} {src['name'][:52]} ({n}) {forms[:6]}")
        print("zero-hit:", [e["name"] for e in ENT if not hits[e["name"]]])
        return
    write_all(sources, hits)


def remove_additions(t):
    t = re.sub(r"(?m)^social_media: .*\n", "", t)
    t = re.sub(r"\n## Social media\n.*?(?=\n## |\Z)", "", t, flags=re.S)
    return t.rstrip() + "\n"


def write_all(sources, hits):
    os.makedirs(SDIR, exist_ok=True)
    active = [e for e in ENT if hits[e["name"]]]
    names = {e["name"] for e in active}
    for e in active:
        src = os.path.join(VAULT, e["moved"] or "", e["name"] + ".md")
        if e["moved"] and os.path.exists(src):
            shutil.move(src, os.path.join(SDIR, e["name"] + ".md"))
            old = OLD_EMOJI[e["moved"]]
            for root, _, files in os.walk(VAULT):
                if ".obsidian" in root or "_Sources" in root:
                    continue
                for fn in files:
                    if fn.endswith(".md"):
                        p = os.path.join(root, fn)
                        t = open(p, encoding="utf-8").read()
                        t2 = t.replace(f"|{old} {e['name']}]]", f"|{E} {e['name']}]]").replace(f"|{old} {e['name']}\\]]", f"|{E} {e['name']}\\]]")
                        if t2 != t:
                            open(p, "w", encoding="utf-8", newline="\n").write(t2)
    for fn in os.listdir(SDIR):
        t = open(os.path.join(SDIR, fn), encoding="utf-8").read()
        if fn[:-3] not in names and 'generated_by: "add_social"' in t:
            os.remove(os.path.join(SDIR, fn))
    for e in active:
        write_entity(e, hits[e["name"]])
    by_src = {}
    for e in active:
        for src, *_ in hits[e["name"]]:
            by_src.setdefault(src["path"], []).append(e)
    order = {k: i for i, k in enumerate(KIND_ORDER)}
    for src in sources:
        t0 = open(src["path"], encoding="utf-8").read()
        t = remove_additions(t0)
        es = sorted(by_src.get(src["path"], []), key=lambda e: (order[e["kind"]] >= order[INF], e["kind"] == IDX, e["name"].lower()))
        if es:
            fm_end = t.index("\n---\n", 4)
            t = t[:fm_end] + "\nsocial_media: " + json.dumps([f"[[{e['name']}]]" for e in es], ensure_ascii=False) + t[fm_end:]
            plats = [e for e in es if FAMILY[e["kind"]] == "platform"]
            rest = [e for e in es if FAMILY[e["kind"]] != "platform"]
            lines = []
            if plats:
                lines.append("**Platforms:** " + ", ".join(f"[[{e['name']}|{E} {e['name']}]]" for e in plats))
            if rest:
                lines.append("**Programs, accounts and uses:** " + ", ".join(f"[[{e['name']}|{E} {e['name']}]]" for e in rest))
            anchors = ["\n## Original document", "\n## Map outline", "\n## Extracted text", "\n## Spreadsheet contents", "\n## Video"]
            pos = min([t.find(a) for a in anchors if t.find(a) >= 0] or [len(t)])
            t = t[:pos].rstrip("\n") + "\n\n## Social media\n" + "\n".join(lines) + "\n\n" + t[pos:].lstrip("\n")
        if t != t0:
            open(src["path"], "w", encoding="utf-8", newline="\n").write(t)
    by_country = {}
    for e in active:
        if e["country"]:
            by_country.setdefault(e["country"], []).append(e)
    for fn in os.listdir(os.path.join(VAULT, "Countries")):
        p = os.path.join(VAULT, "Countries", fn)
        t0 = open(p, encoding="utf-8").read()
        t = remove_additions(t0)
        es = sorted(by_country.get(fn[:-3], []), key=lambda e: e["name"].lower())
        if es:
            pl = [e for e in es if FAMILY[e["kind"]] == "platform"]
            ot = [e for e in es if FAMILY[e["kind"]] != "platform"]
            lines = ["", "## Social media"]
            if pl:
                lines.append("- **Platforms based here:** " + ", ".join(f"[[{e['name']}|{E} {e['name']}]]" for e in pl))
            if ot:
                lines.append("- **Programs, accounts and influencers here:** " + ", ".join(f"[[{e['name']}|{E} {e['name']}]]" for e in ot))
            t = t.rstrip() + "\n" + "\n".join(lines) + "\n"
        if t != t0:
            open(p, "w", encoding="utf-8", newline="\n").write(t)
    write_home(active, hits)
    print(json.dumps({"total": len(active), "by_kind": {k: sum(1 for e in active if e["kind"] == k) for k in KIND_ORDER},
                      "sources_tagged": len(by_src), "zero_hit": [e["name"] for e in ENT if not hits[e["name"]]]}, ensure_ascii=False))


def write_home(active, hits):
    p = os.path.join(VAULT, "Home.md")
    if not os.path.exists(p):
        return
    cnt = {e["name"]: len(hits[e["name"]]) for e in active}
    fam = lambda f: [e for e in active if FAMILY[e["kind"]] == f]
    lines = ["## Social media",
             f"{len(active)} notes: {len(fam('platform'))} platforms, {len(fam('influencer'))} named influencer(s), {len(fam('account'))} named accounts or channels, "
             f"{len(fam('program'))} named programs and campaigns that use social media, {len(fam('influence-operation'))} influence operations, and an index of every "
             "explicit reference to using social media. Counts are the number of documents, maps and reports that name each one. "
             "Programs are included only where the text itself ties them to social media. Document, map and report notes have a `social_media` property "
             "and a Social media section.", ""]
    for k in KIND_ORDER:
        ks = sorted([e for e in active if e["kind"] == k], key=lambda e: (-cnt[e["name"]], e["name"].lower()))
        if ks:
            lines.append(f"**{k} ({len(ks)}):** " + ", ".join(f"[[{e['name']}|{E} {e['name']}]] ({cnt[e['name']]})" for e in ks))
            lines.append("")
    h = open(p, encoding="utf-8").read()
    h = re.sub(r"## Social media\n.*?(?=\n## )", "", h, flags=re.S)
    anchor = "\n## Financial institutions\n" if "\n## Financial institutions\n" in h else "\n## Topics\n"
    h = h.replace(anchor, "\n" + "\n".join(lines) + anchor, 1)
    h = re.sub(r"(?m)^- 📱 .*\n", "", h)
    line = f"- {E} Social media ({len(active)})\n"
    if re.search(r"(?m)^- 🏦 .*\n", h):
        h = re.sub(r"(?m)^(- 🏦 .*\n)", lambda m: m.group(1) + line, h, count=1)
    else:
        h = re.sub(r"(?m)^(- 🗽 .*\n)", lambda m: m.group(1) + line, h, count=1)
    # keep folder counts in the color key current
    for emo, folder in (("🔵", "Organizations"), ("📰", "Media")):
        n = sum(1 for f in os.listdir(os.path.join(VAULT, folder)) if f.endswith(".md"))
        h = re.sub(rf"(?m)^(- {emo} {folder} )\(\d+\)", lambda m: m.group(1) + f"({n})", h, count=1)
    h = re.sub(r"\n{3,}", "\n\n", h)
    open(p, "w", encoding="utf-8", newline="\n").write(h)


def write_entity(e, h):
    path = os.path.join(SDIR, e["name"] + ".md")
    docs = sorted([x for x in h if x[0]["kind"] == "Documents"], key=lambda x: (x[0]["date"] or "9999", x[0]["name"]))
    maps = [x for x in h if x[0]["kind"] == "Maps"]
    reps = sorted([x for x in h if x[0]["kind"] == "Reports"], key=lambda x: x[0]["date"])
    c = e["country"]
    clink = f"[[{c}|🟢 {c}]]" if c and os.path.exists(os.path.join(VAULT, "Countries", c + ".md")) else (c or "—")
    parts = []
    for n, w in ((len(docs), "document"), (len(maps), "mind map"), (len(reps), "report")):
        if n:
            parts.append(f"{n} {w}{'s' if n > 1 else ''}")
    refs = " and ".join([", ".join(parts[:-1]), parts[-1]] if len(parts) > 1 else parts)
    lead = e["kind"] + (f", {c}" if c and e["kind"] != IDX else "") + f". Referenced in {refs}." + (f" {e['note']}" if e["note"] else "")
    fm = {"cssclasses": ["type-social"], "type": "social media", "social_kind": e["kind"], "country": c,
          "document_count": len(docs), "map_count": len(maps), "report_count": len(reps),
          "documents": [f"[[{x[0]['name']}]]" for x in docs], "mind_maps": [f"[[{x[0]['name']}]]" for x in maps],
          "reports": [f"[[{x[0]['name']}]]" for x in reps],
          "tags": list(dict.fromkeys(["social-media", "social-media/" + FAMILY[e["kind"]], "social-media/" + slug(e["kind"])])), "generated_by": "add_social", "compiled": COMPILED}
    if e["parent"]:
        fm["part_of"] = f"[[{e['parent']}]]"
    gen = ["| Field | Value |", "|---|---|", f"| Kind | {e['kind']} |"]
    if e["kind"] != IDX:
        gen.append(f"| Country | {clink} |")
    if e["parent"]:
        gen.append(f"| Part of | [[{e['parent']}|{E} {e['parent']}]] |")
    gen += [f"| Documents | {len(docs)} |", f"| Mind maps | {len(maps)} |", f"| Reports | {len(reps)} |"]
    expl = ("Each entry shows the number of explicit references to using social media and the first one." if e["kind"] == IDX
            else "Each entry shows the number of matches and the first matching passage.")
    sec = ["", "## References in the collection", expl, ""]
    for label, group, emo in (("Documents", docs, "🟠"), ("Mind maps", maps, "⚪"), ("Reports", reps, "📑")):
        if not group:
            continue
        sec += [f"### {label}", ""]
        for src, n, sn, _ in group:
            d = disp_date(src["date"]) + " · " if label != "Mind maps" else ""
            sec.append(f"- {d}[[{src['name']}|{emo} {src['name']}]] — {n} match{'es' if n > 1 else ''}")
            sec.append(f"    - {sn}")
        sec.append("")
    fm_lines = [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fm.items()]
    if e["moved"] and os.path.exists(path) and 'generated_by: "add_social"' not in open(path, encoding="utf-8").read().split("\n---", 1)[0]:
        t = open(path, encoding="utf-8").read()
        mm = re.match(r"---\n(.*?)\n---\n", t, re.S)
        body = t[mm.end():]
        old = dict(l.split(": ", 1) for l in mm.group(1).split("\n") if ": " in l)
        fm["moved_from"] = e["moved"]
        drop = ("cssclasses", "type", "category", "tags", "moved_from", "generated_by", "media_kind", "domains")
        keep = {k: v for k, v in old.items() if k not in fm and k not in drop and v != '""'}
        tags = [x for x in json.loads(old.get("tags", "[]")) if x not in ("organization", "other", "person") and not x.startswith(("social-media", "media"))]
        fm["tags"] = fm["tags"] + tags
        del fm["generated_by"]
        fm_lines = [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fm.items()] + [f"{k}: {v}" for k, v in keep.items()]
        body = re.sub(r"^# [🔵📰📱] ", f"# {E} ", body, count=1, flags=re.M)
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
