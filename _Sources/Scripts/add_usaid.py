"""USAID group: the agency itself, its leaders and its history.

Input:
  _Sources/PDFs/USAID A Meta History.pdf          compiled history of the agency (Dec 2026)
  _Sources/External Sources/*Shah*.mhtml           five saved web pages on Rajiv Shah (Administrator 2010-15)
  _Sources/Scripts/usaid/*.txt                     their cleaned text (the PDF's administrators table re-aligned;
                                                   site menus and cookie banners removed from the web pages)

Writes, in USAID/:
  USAID.md                      hub note for the agency: status, timeline, leadership, structure, money, oversight
  Administrators of USAID.md    every administrator and acting administrator, deputies and inspectors general named
  one 🏛️ source note per input file (summary, ties, original file, text)

Creates people, organization, university, media and financial institution notes for those the sources name that
had no note. Each new note lists the USAID-group notes that tie it and every other note (documents, OIG reports,
reports, mind maps) whose text names it, with the first mention quoted (the same "presence of name" rule as
Countries). Existing notes that a USAID source ties get a `usaid_notes` property and a "USAID group" section.
Updates Home, README, the type-colors CSS snippet and the graph color group.

Safe to re-run. Run after the other add_*.py scripts and before add_countries.py and add_line_items.py.
Usage: python -I add_usaid.py <vault folder> [--dry] [--report]
"""
import collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import add_countries as ac  # noqa: E402  (text helpers and the source loader)

VAULT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(HERE, "..", ".."))
DRY = "--dry" in sys.argv
REPORT = "--report" in sys.argv
COMPILED = "2026-12-05"
FOLDER = "USAID"
E = "🏛️"
COLOR = "#b45309"
HUB = "USAID"
ADMINS = "Administrators of USAID"
META = "USAID - A Meta History (Dec 2026)"
EMOJI = {"People": "🔴", "Organizations": "🔵", "Countries": "🟢", "Topics": "🟣", "Universities": "🎓", "Media": "📰",
         "States": "🗽", "Social Media": "📱", "Financial Institutions": "🏦", "Maps": "⚪", "Reports": "📑",
         "OIG Reports": "🔍", "Documents": "🟠", "USAID": E, "Line Items": "💲"}
ENTITY_FOLDERS = ["People", "Organizations", "Universities", "Media", "Financial Institutions", "Social Media", "States", "Topics"]

# ---------------------------------------------------------------------------------------------------------------
# New entity notes. name -> dict(folder, lead, fields, aliases (regexes searched in source text), extra frontmatter)
# Roles are as the USAID-group sources state them.

def P(lead, aliases, **kw):
    return dict(folder="People", lead=lead, aliases=aliases, **kw)


ADMIN_ROWS = [  # no., name, tenure, presidents (from the Meta History, re-aligned)
    ("1", "Fowler Hamilton", "Oct 1961 – Dec 1962", "Kennedy"),
    ("2", "David Bell", "1962 – 1966", "Kennedy, Johnson"),
    ("3", "William Gaud", "1966 – Jan 1969", "Johnson"),
    ("4", "John Hannah", "1969 – 1973", "Nixon"),
    ("5", "Daniel Parker", "1973 – Jan 1977", "Nixon, Ford"),
    ("6", "John Gilligan", "1977 – 1979", "Carter"),
    ("7", "Douglas Bennet", "1979 – Jan 1981", "Carter"),
    ("8", "Peter McPherson", "1981 – 1987", "Reagan"),
    ("9", "Alan Woods", "Dec 1987 – 1989", "Reagan, Bush"),
    ("10", "Ronald Roskens", "1990 – 1992", "Bush"),
    ("11", "Brian Atwood", "1993 – 1999", "Clinton"),
    ("12", "J. Brady Anderson", "1999 – Jan 2001", "Clinton"),
    ("13", "Andrew Natsios", "2001 – Jan 2006", "G.W. Bush"),
    ("14", "Randall Tobias", "2006 – Apr 2007", "G.W. Bush"),
    ("15", "Henrietta Fore", "Nov 2007 – Jan 2009", "G.W. Bush"),
    ("–", "Alonzo Fulgham", "2009 – Jan 2010", "Obama"),
    ("16", "Rajiv Shah", "Jan 2010 – Feb 2015", "Obama"),
    ("–", "Alfonso Lenhardt", "2015", "Obama"),
    ("17", "Gayle Smith", "Dec 2015 – Jan 2017", "Obama"),
    ("–", "Wade Warren", "2017", "Trump"),
    ("18", "Mark Green", "Aug 2017 – Apr 2020", "Trump"),
    ("–", "John Barsa", "2020 – Jan 2021", "Trump"),
    ("–", "Gloria Steele", "Jan – May 2021", "Biden"),
    ("19", "Samantha Power", "May 2021 – 20 Jan 2025", "Biden"),
    ("–", "Jason Gray", "20 Jan – 3 Feb 2025", "Trump"),
    ("–", "Marco Rubio", "3 Feb – 29 Aug 2025", "Trump"),
    ("–", "Russ Vought", "29 Aug – 24 Nov 2025", "Trump"),
    ("–", "Eric Ueland", "24 Nov 2025 – present", "Trump"),
]

ALIASES = {
    "Fowler Hamilton": [r"Fowler Hamilton"], "David Bell": [r"David (?:E\. )?Bell"], "William Gaud": [r"William (?:S\. )?Gaud"],
    "John Hannah": [r"John (?:A\. )?Hannah"], "Daniel Parker": [r"Daniel (?:S\. )?Parker"], "John Gilligan": [r"John (?:J\. )?Gilligan"],
    "Douglas Bennet": [r"Douglas (?:J\. )?Bennet"], "Peter McPherson": [r"(?:M\. )?Peter McPherson"], "Alan Woods": [r"Alan (?:C\. )?Woods"],
    "Ronald Roskens": [r"Ronald (?:W\. )?Roskens"], "Brian Atwood": [r"(?:J\. )?Brian Atwood"], "J. Brady Anderson": [r"(?:J\. )?Brady Anderson"],
    "Andrew Natsios": [r"Andrew (?:S\. )?Natsios", r"Natsios"], "Randall Tobias": [r"Randall (?:L\. )?Tobias"],
    "Henrietta Fore": [r"Henrietta (?:H\. )?Fore"], "Alonzo Fulgham": [r"Alonzo Fulgham"],
    "Rajiv Shah": [r"Rajiv (?:J\. )?Shah", r"Raj Shah", r"Administrator Shah"], "Alfonso Lenhardt": [r"Alfonso (?:E\. )?Lenhardt"],
    "Gayle Smith": [r"Gayle (?:E\. )?Smith"], "Wade Warren": [r"Wade Warren"], "Mark Green": [r"Mark (?:Andrew )?Green(?!\w)", r"Administrator Green"],
    "John Barsa": [r"John Barsa", r"Barsa"], "Gloria Steele": [r"Gloria Steele"], "Jason Gray": [r"Jason Gray"],
    "Marco Rubio": [r"Marco Rubio", r"Secretary Rubio", r"Rubio"], "Russ Vought": [r"Russ(?:ell)? (?:T\. )?Vought", r"Vought"],
    "Eric Ueland": [r"Eric (?:M\. )?Ueland", r"Ueland"],
    "Pete Marocco": [r"Pete(?:r)? Marocco", r"Marocco"], "Jeremy Lewin": [r"Jeremy Lewin"], "Kenneth Jackson": [r"Kenneth Jackson", r"Ken Jackson"],
    "Donald Gambatesa": [r"Donald (?:A\. )?Gambatesa", r"Gambatesa"], "Michael Carroll": [r"Michael (?:G\. )?Carroll"],
    "Ann Calvaresi Barr": [r"Ann Calvaresi[- ‐]Barr", r"Calvaresi[- ‐]Barr"], "Thomas Ullom": [r"Thomas (?:J\. )?Ullom", r"Ullom"],
    "Paul Martin": [r"Paul (?:K\. )?Martin"], "Nicole Angarella": [r"Nicole Angarella", r"Angarella"],
    "Toayoa Aldridge": [r"Toayoa Ald(?:g)?ridge"], "Van Nguyen": [r"Van Nguyen"],
}

NEW = {}
for no, name, tenure, pres in ADMIN_ROWS:
    if name in ("Samantha Power",):
        continue
    if no == "–":
        lead = f"Acting Administrator of USAID ({tenure}), under President {pres}."
        pos = "Acting Administrator of USAID"
    else:
        n = int(no)
        suf = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
        lead = f"{n}{suf} Administrator of USAID ({tenure}), under President{'s' if ',' in pres else ''} {pres}."
        pos = "Administrator of USAID"
    NEW[name] = P(lead, ALIASES[name], fields=[("Affiliation", "USAID"), ("Position", pos), ("Tenure", tenure), ("President", pres)])
NEW["Rajiv Shah"]["lead"] = ("16th Administrator of USAID (Jan 2010 – Feb 2015), under President Obama; president of the Rockefeller "
                             "Foundation since 2017.")
NEW["Marco Rubio"]["lead"] = ("Secretary of State and Acting Administrator of USAID (3 Feb – 29 Aug 2025). On 1 July 2025 he announced "
                              "that USAID would stop implementing foreign assistance.")
NEW["Marco Rubio"]["fields"][0] = ("Affiliation", "State Department; USAID (acting)")
NEW["Eric Ueland"]["lead"] = ("Acting Administrator of USAID since 24 Nov 2025; OIG reports address him as performing the duties of "
                              "Administrator. One of the two State Department officials Senate appropriators address on the USAID closeout.")
NEW["Eric Ueland"]["fields"][0] = ("Affiliation", "USAID; State Department")
NEW["Pete Marocco"] = P("Acting Deputy Administrator of USAID until March 2025, when he left (2025 dismantlement team).", ALIASES["Pete Marocco"],
                        fields=[("Affiliation", "USAID"), ("Position", "Acting Deputy Administrator"), ("Tenure", "until Mar 2025")])
NEW["Jeremy Lewin"] = P("DOGE staffer who became USAID Deputy Administrator for Policy and Programs and Chief Operating Officer, running day-to-day "
                        "operations from 20 March 2025. Now one of the two State Department officials Senate appropriators address on closeout.",
                        ALIASES["Jeremy Lewin"], fields=[("Affiliation", "DOGE; USAID; State Department"),
                                                         ("Position", "Deputy Administrator for Policy and Programs; Chief Operating Officer"),
                                                         ("Tenure", "from 20 Mar 2025")])
NEW["Kenneth Jackson"] = P("USAID Deputy Administrator for Management and Resources and Chief Financial Officer (2025 dismantlement team).",
                           ALIASES["Kenneth Jackson"], fields=[("Affiliation", "USAID"),
                                                               ("Position", "Deputy Administrator for Management and Resources; Chief Financial Officer"),
                                                               ("Tenure", "2025")])
IG_ROLE = {"Donald Gambatesa": "Inspector General", "Michael Carroll": "Inspector General or deputy",
           "Ann Calvaresi Barr": "Inspector General", "Thomas Ullom": "Acting Inspector General", "Paul Martin": "Inspector General",
           "Nicole Angarella": "Acting Deputy Inspector General", "Toayoa Aldridge": "Acting Deputy Inspector General",
           "Van Nguyen": "Performing the duties of the Inspector General"}
for n, r in IG_ROLE.items():
    NEW[n] = P(f"USAID Office of Inspector General: {r} (named in its testimony listings; undated in the source).",
               ALIASES[n], fields=[("Affiliation", "USAID Office of Inspector General"), ("Position", r)])
NEW["Toayoa Aldridge"]["note"] = ("The Meta History spells the name \"Toayoa Aldgridge\"; \"Aldridge\" is the usual spelling. Both spellings "
                                  "are searched.")

NEW.update({
    "USAID Office of Inspector General": dict(
        folder="Organizations", category="USAID unit",
        lead="USAID's Inspector General. Created in 1980 by P.L. 96-533 and under the Inspector General Act since 1981; it kept publishing after the agency was emptied. The OIG Reports group holds its reports.",
        aliases=[r"USAID (?:Office of Inspector General|Office of the Inspector General|OIG)", r"USAID[’']s Office of Inspector General",
                 r"Office of Inspector General,? (?:U\.S\. Agency for International Development|USAID)", r"oig\.usaid\.gov", r"USAID/OIG"]),
    "USAID Bureau for Humanitarian Assistance": dict(
        folder="Organizations", category="USAID unit",
        lead="USAID's humanitarian bureau, formed in 2020 by merging OFDA and Food for Peace.",
        aliases=[r"Bureau for Humanitarian Assistance", r"BHA"]),
    "U.S. Global Development Lab": dict(
        folder="Organizations", category="USAID unit",
        lead="USAID unit Rajiv Shah built to connect the agency to new technologies and partners (Cargill, Coca-Cola, Texas A&M, Duke).",
        aliases=[r"(?:U\.S\. )?Global Development Lab"]),
    "Government Accountability Office": dict(
        folder="Organizations", category="US Government",
        lead="Congress's audit agency. Its report GAO-26-108607 tallied USAID's award terminations (Jan 2025 – Mar 2026).",
        aliases=[r"Government Accountability Office", r"GAO"]),
    "Congressional Research Service": dict(
        folder="Organizations", category="US Government",
        lead="Congress's research agency; source of the USAID overview (IF10261) and FY2026 SFOPS report (R48624) the Meta History cites.",
        aliases=[r"Congressional Research Service", r"everycrsreport\.com"]),
    "Department of Government Efficiency": dict(
        folder="Organizations", category="US Government",
        lead="DOGE. Judge Theodore Chuang ruled in March 2025 that its shutdown of USAID likely violated the Constitution; DOGE staffer Jeremy Lewin ran USAID day to day from March 2025.",
        aliases=[r"Department of Government Efficiency", r"DOGE"]),
    "U.S. Department of Agriculture": dict(
        folder="Organizations", category="US Government",
        lead="Rajiv Shah was its chief scientist and Under Secretary for Research, Education, and Economics (2009–10) and created its National Institute of Food and Agriculture.",
        aliases=[r"(?:U\.S\. |United States )?Department of Agriculture", r"USDA"]),
    "Fogarty International Center": dict(
        folder="Organizations", category="US Government",
        lead="The NIH's global health research center. Its Global Health Matters newsletter ran a Q&A with Rajiv Shah as he left USAID (Mar/Apr 2015).",
        aliases=[r"Fogarty International Center", r"Fogarty"]),
    "Rockefeller Foundation": dict(
        folder="Organizations", category="Other",
        lead="Philanthropy led by former USAID Administrator Rajiv Shah since 2017.",
        aliases=[r"(?:The )?Rockefeller Foundation"]),
    "National Geographic Society": dict(
        folder="Organizations", category="Other",
        lead="Nonprofit scientific and educational society; Rajiv Shah is on its Board of Trustees.",
        aliases=[r"National Geographic Society"]),
    "American Academy of Arts and Sciences": dict(
        folder="Organizations", category="Other",
        lead="Honorary society and research center in Cambridge, Massachusetts; elected Rajiv Shah in 2021.",
        aliases=[r"American Academy of Arts (?:and|&) Sciences"]),
    "Trilateral Commission": dict(
        folder="Organizations", category="Other",
        lead="Policy forum of North American, European and Asian leaders; Rajiv Shah is a member.",
        aliases=[r"Trilateral Commission"]),
    "University of Michigan": dict(
        folder="Universities", country="United States", state="Michigan",
        lead="United States. Rajiv Shah's undergraduate university.",
        aliases=[r"University of Michigan"]),
    "Texas A&M University": dict(
        folder="Universities", country="United States", state="Texas",
        lead="United States. A partner of USAID's U.S. Global Development Lab under Rajiv Shah.",
        aliases=[r"Texas A&M(?: University)?"]),
    "Devex": dict(
        folder="Media", media_kind="news outlet",
        lead="News outlet covering global development; the Meta History cites it on USAID's 2025 leadership and on U.S. aid spending over time.",
        aliases=[r"Devex", r"devex\.com"]),
    "UPI": dict(
        folder="Media", media_kind="news agency",
        lead="United Press International, a news agency; the Meta History cites its report that State notified Congress it was dissolving USAID (Mar 2025).",
        aliases=[r"United Press International", r"UPI", r"upi\.com"]),
    "Latitude Capital": dict(
        folder="Financial Institutions", finance_kind="Private equity firm", country="United States", hq="—",
        lead="Private equity firm focused on power, infrastructure and energy projects in Africa and Asia; founded by Rajiv Shah, who was its managing partner (2015–17).",
        aliases=[r"Latitude Capital"]),
})

# Reviewed false matches: text removed before an entity's aliases are searched.
EXCLUDE = {
    "Paul Martin": [r"Paul Martin(?:-| )Rozumi"],
    "Government Accountability Office": [r"GAO(?=[a-z])"],
    "Department of Government Efficiency": [],
}

# ---------------------------------------------------------------------------------------------------------------
# Source notes in USAID/.

SRC = os.path.join(VAULT, "_Sources", "Scripts", "usaid")
SOURCES = [
    dict(name=META, title="USAID: A Meta History", date="2026-12-05", kind="Compiled history (PDF)", author="Steve",
         publisher="Not stated (compiled by \"Steve\")", url="", saved="", file="_Sources/PDFs/USAID A Meta History.pdf", pages=7, text="meta_history.txt",
         lead="A seven-page history of USAID compiled on 5 Dec 2026: how it was founded, who led it, its budgets, Congress's role, oversight, and its emptying in 2025–26.",
         summary=[
             "**Status (Dec 2026):** USAID still exists in statute, but the executive branch has emptied it and the State Department runs its programs. [[Eric Ueland|🔴 Eric Ueland]] has been acting administrator since 24 Nov 2025. Secretary of State [[Marco Rubio|🔴 Marco Rubio]] announced on 1 July 2025 that USAID would stop implementing foreign assistance. No law abolishing USAID has been enacted.",
             "**Inception:** established in 1961 under Executive Order 10973 to implement the Foreign Assistance Act of 1961, as the civilian development agency of the Cold War.",
             "**Leaders:** 19 confirmed administrators and 9 acting ones, from Fowler Hamilton (1961) to Eric Ueland (acting, 2025–). See [[Administrators of USAID|🏛️ Administrators of USAID]]. The 2025 dismantlement team was [[Pete Marocco|🔴 Pete Marocco]], [[Jeremy Lewin|🔴 Jeremy Lewin]] (a DOGE staffer) and [[Kenneth Jackson|🔴 Kenneth Jackson]].",
             "**Budgets:** disbursements rose from \\$18.6B (2014) to \\$33.2B (2022); USAID managed over \\$35B in FY2024. Congress rescinded \\$7.9B in July 2025; the FY2026 act (P.L. 119-75) gives \\$50.0B in total, routed to State. USAID terminated about 6,780 of 7,510 awards (\\$79.1B in obligations) from Jan 2025 to Mar 2026 (GAO-26-108607).",
             "**Congress:** the Foreign Assistance Act (1961) authorized the programs; the 1998 Foreign Affairs Reform and Restructuring Act codified the agency (22 U.S.C. 6563) under the Secretary of State's authority. 2025 bills to abolish USAID (H.R. 1029, H.R. 1123) and to block abolition (H.R. 1196) weren't enacted.",
             "**Oversight:** authorizers, appropriators, GAO and USAID's own [[USAID Office of Inspector General|🔵 Office of Inspector General]]. Judge Theodore Chuang ruled in March 2025 that DOGE's shutdown likely violated the Constitution (outcome not verified by the author). The OIG, created in 1980, kept publishing after the agency was emptied.",
         ],
         caveat="The author marks items taken from general knowledge rather than retrieved sources with \"(background)\" and says to verify them before publication. The PDF's text layer puts the administrators' tenures one row below their names; the table in the extracted text below is re-aligned in order, and the tenures match the source's own rows.",
         people=["Eric Ueland", "Marco Rubio", "Samantha Power", "Paloma Adams-Allen", "Isobel Coleman", "Pete Marocco", "Jeremy Lewin",
                 "Kenneth Jackson", "Joe Biden"] + [r[1] for r in ADMIN_ROWS if r[1] not in ("Samantha Power", "Marco Rubio", "Eric Ueland")]
                + list(IG_ROLE),
         organizations=["State Department", "US Congress", "National Security Council", "USAID Office of Inspector General",
                        "Government Accountability Office", "Congressional Research Service", "Department of Government Efficiency",
                        "USAID Bureau for Humanitarian Assistance", "USAID OTI", "USAID Global Health Bureau", "USAID Office of the Administrator"],
         media=["Devex", "UPI", "PBS", "Associated Press"], universities=[], financial_institutions=[], social_media=[], states=[],
         topics=["USAID Internal Strategy"],
         passing=["Wikipedia (cited for the administrators list)", "Presidents Kennedy, Johnson, Nixon, Ford, Carter, Reagan, Bush, Clinton, G.W. Bush, Obama and Trump (no vault notes)",
                  "Judge Theodore Chuang and Senator Jesse Helms (no vault notes)", "Senate Foreign Relations, House Foreign Affairs, the SFOPS/NSRP appropriations subcommittees and House Oversight Democrats (see [[US Congress|🔵 US Congress]])",
                  "Precursor agencies: Economic Cooperation Administration, MSA, FOA, ICA, Development Loan Fund; ACDA and USIA; OFDA and Food for Peace; PEPFAR"],
         tags=["usaid/history"]),
    dict(name="Web - Rajiv J. Shah (Rockefeller Foundation profile)", title="Dr. Rajiv J. Shah | RF", date="", kind="Web page (saved .mhtml)",
         publisher="Rockefeller Foundation", url="https://www.rockefellerfoundation.org/profiles/rajiv-shah/", saved="2026-12-05",
         file="_Sources/External Sources/Dr Rajiv J Shah _ RF.mhtml", text="rf.txt",
         lead="The Rockefeller Foundation's profile of its president, Rajiv Shah (undated; lists videos from July 2023).",
         summary=[
             "Shah is president of the [[Rockefeller Foundation|🔵 Rockefeller Foundation]], leading \"big bets\" on energy poverty, food, health systems and economic mobility in the U.S.",
             "Appointed USAID Administrator by President Obama in 2009 and unanimously confirmed by the Senate. Reshaped operations in more than 70 countries through innovation, public-private partnerships and a focus on results; led the U.S. response to the Haiti earthquake and the West African Ebola pandemic; served on the [[National Security Council|🔵 National Security Council]].",
             "Earlier at the [[U.S. Department of Agriculture|🔵 U.S. Department of Agriculture]] and the [[Gates Foundation|🔵 Bill & Melinda Gates Foundation]], where he helped create the International Finance Facility for Immunization (1.2 billion children vaccinated, an estimated 20.6 million lives saved).",
             "Published *Big Bets: How Large-Scale Change Really Happens* in October 2023 ([[The Wall Street Journal|📰 The Wall Street Journal]]: \"admirably argues against cynicism\"; on [[JPMorgan Chase|🏦 JP Morgan]]'s Next2024 list).",
             "Raised outside Detroit, [[Michigan|🗽 Michigan]]; graduate of the [[University of Michigan|🎓 University of Michigan]], the [[University of Pennsylvania|🎓 University of Pennsylvania]] School of Medicine and the Wharton School. Married to Shivam Mallick Shah; three children.",
         ],
         people=["Rajiv Shah"], organizations=["Rockefeller Foundation", "National Security Council", "U.S. Department of Agriculture", "Gates Foundation"],
         media=["The Wall Street Journal"], universities=["University of Michigan", "University of Pennsylvania"], financial_institutions=["JPMorgan Chase"],
         social_media=["Twitter", "LinkedIn"], states=["Michigan"], topics=[],
         passing=["Shivam Mallick Shah (spouse; no vault note)", "The Next Big Ideas Club", "Haiti (earthquake response)", "Facebook and Mastodon (page share buttons only)"],
         tags=["usaid/shah"]),
    dict(name="Web - Rajiv J. Shah (Federal Reserve Bank of New York profile)", title="Rajiv J. Shah - FEDERAL RESERVE BANK of NEW YORK", date="2024-01",
         kind="Web page (saved .mhtml)", publisher="Federal Reserve Bank of New York", url="https://www.newyorkfed.org/aboutthefed/orgchart/board/rajivshah",
         saved="2026-12-05", file="_Sources/External Sources/Rajiv J. Shah - FEDERAL RESERVE BANK of NEW YORK.mhtml", text="nyfed.txt",
         lead="Rajiv Shah's biography on the Federal Reserve Bank of New York's board of directors pages (dated January 2024).",
         summary=[
             "Shah's profile sits in the [[Federal Reserve Bank of New York|🏦 Federal Reserve Bank of New York]]'s board org chart.",
             "Before the [[Rockefeller Foundation|🔵 Rockefeller Foundation]] he was founder and managing partner of [[Latitude Capital|🏦 Latitude Capital]], a private equity firm for infrastructure and energy projects in Africa and Asia.",
             "Head of USAID \"from 2009 to 2015\": served on the [[National Security Council|🔵 National Security Council]], led the U.S. responses to the 2010 Haiti earthquake and the 2014 West Africa Ebola pandemic, and secured bipartisan support for the Global Food Security Act and the Electrify Africa Act.",
             "At the [[U.S. Department of Agriculture|🔵 U.S. Department of Agriculture]] he was chief scientist and under secretary for research, education, and economics, and created the National Institute of Food and Agriculture. Earlier a director at the [[Gates Foundation|🔵 Gates Foundation]], where he created the International Financing Facility for Immunization.",
             "Distinguished fellow in residence at [[Georgetown University|🎓 Georgetown University]]; Secretary of State's Distinguished Service Award and U.S. Global Leadership Award.",
         ],
         people=["Rajiv Shah"], organizations=["Rockefeller Foundation", "National Security Council", "U.S. Department of Agriculture", "Gates Foundation"],
         media=[], universities=["University of Michigan", "University of Pennsylvania", "Georgetown University"],
         financial_institutions=["Federal Reserve Bank of New York", "Latitude Capital"], social_media=[], states=["New York"], topics=[],
         passing=["Haiti (2010 earthquake response)", "Africa and Asia (Latitude Capital's markets)"], tags=["usaid/shah"]),
    dict(name="Web - Rajiv J. Shah (American Academy of Arts and Sciences profile)", title="Rajiv J. Shah | American Academy of Arts and Sciences",
         date="2026-11", kind="Web page (saved .mhtml)", publisher="American Academy of Arts and Sciences", url="https://www.amacad.org/person/rajiv-j-shah",
         saved="2026-12-05", file="_Sources/External Sources/Rajiv J. Shah _ American Academy of Arts and Sciences.mhtml", text="amacad.txt",
         lead="Rajiv Shah's member profile at the American Academy of Arts and Sciences (elected 2021; last updated Nov 2026). It gives the most dates.",
         summary=[
             "Member of the [[American Academy of Arts and Sciences|🔵 American Academy of Arts and Sciences]] since 2021 (Leadership, Policy, and Communications; Public Affairs and Public Policy).",
             "President of the [[Rockefeller Foundation|🔵 Rockefeller Foundation]] since 2017. USAID Administrator 2010–15, appointed by Obama and unanimously confirmed; led the Haiti earthquake and West African Ebola responses; served on the [[National Security Council|🔵 National Security Council]].",
             "Earlier roles with dates: [[U.S. Department of Agriculture|🔵 Department of Agriculture]] (2009–10), [[Gates Foundation|🔵 Bill & Melinda Gates Foundation]] (2001–09), co-founder of [[Latitude Capital|🏦 Latitude Capital]] (2015–17), Distinguished Fellow in Residence at [[Georgetown University|🎓 Georgetown University]] (2015).",
             "Member of the [[Trilateral Commission|🔵 Trilateral Commission]], trustee of the [[National Geographic Society|🔵 National Geographic Society]], Board of Advisors member of the [[International Rescue Committee|🔵 International Rescue Committee]].",
             "Awards: Thomas Jefferson Foundation Medal in Citizen Leadership from the [[University of Virginia|🎓 University of Virginia]] and Monticello (2020); Champion for Change Innovation Award from the International Center for Research on Women (2017); Secretary of State's Distinguished Service Award (2013).",
         ],
         people=["Rajiv Shah"], organizations=["American Academy of Arts and Sciences", "Rockefeller Foundation", "National Security Council",
                                               "U.S. Department of Agriculture", "Gates Foundation", "Trilateral Commission", "National Geographic Society",
                                               "International Rescue Committee"],
         media=[], universities=["Georgetown University", "University of Virginia"], financial_institutions=["Latitude Capital"],
         social_media=[], states=["Massachusetts"], topics=[],
         passing=["International Center for Research on Women (award; no vault note)", "Monticello / Thomas Jefferson Foundation (award)", "Haiti (earthquake response)"],
         tags=["usaid/shah"]),
    dict(name="Web - Rajiv Shah (National Geographic Society trustee profile)", title="Rajiv Shah - National Geographic Society", date="",
         kind="Web page (saved .mhtml)", publisher="National Geographic Society", url="https://www.nationalgeographic.org/about/leadership/rajiv-shah",
         saved="2026-12-05", file="_Sources/External Sources/Rajiv Shah - National Geographic Society.mhtml", text="natgeo.txt",
         lead="Rajiv Shah's profile as a member of the National Geographic Society's Board of Trustees (undated).",
         summary=[
             "Trustee of the [[National Geographic Society|🔵 National Geographic Society]] and president of the [[Rockefeller Foundation|🔵 Rockefeller Foundation]].",
             "Appointed USAID administrator by Obama in 2009 and unanimously confirmed; reshaped \"the \\$20 billion agency's operations in more than 70 countries\"; secured passage of the Global Food Security Act and the Electrify Africa Act; led the Haiti earthquake and West African Ebola responses; served on the [[National Security Council|🔵 National Security Council]].",
             "At the [[U.S. Department of Agriculture|🔵 U.S. Department of Agriculture]], chief scientist and under secretary for Research, Education, and Economics; created the National Institute of Food and Agriculture.",
             "*Big Bets* (October 2023) was published by Simon & Schuster's Simon Element imprint.",
             "Founded [[Latitude Capital|🏦 Latitude Capital]] (power and infrastructure projects in Africa and Asia); distinguished fellow at [[Georgetown University|🎓 Georgetown University]]; at the [[Gates Foundation|🔵 Bill and Melinda Gates Foundation]] created the International Financing Facility for Immunization. Raised outside Detroit, [[Michigan|🗽 Michigan]]; [[University of Michigan|🎓 University of Michigan]], [[University of Pennsylvania|🎓 Penn]] School of Medicine, Wharton.",
         ],
         people=["Rajiv Shah"], organizations=["National Geographic Society", "Rockefeller Foundation", "National Security Council", "U.S. Department of Agriculture", "Gates Foundation"],
         media=[], universities=["University of Michigan", "University of Pennsylvania", "Georgetown University"], financial_institutions=["Latitude Capital"],
         social_media=[], states=["Michigan"], topics=[],
         passing=["Simon & Schuster / Simon Element (publisher)", "Shivam Mallick Shah (spouse; no vault note)", "Haiti (earthquake response)"], tags=["usaid/shah"]),
    dict(name="Web - Q and A with Outgoing USAID Administrator Rajiv Shah (Fogarty, Mar-Apr 2015)", title="Q and A with outgoing USAID Administrator Dr Rajiv Shah",
         date="2015-03", kind="Web page (saved .mhtml)", publisher="Fogarty International Center, NIH (Global Health Matters, Vol. 14 No. 2)",
         url="https://www.fic.nih.gov/News/GlobalHealthMatters/march-april-2015/Pages/rajiv-shah-usaid.aspx", saved="2026-12-05",
         file="_Sources/External Sources/Q and A with outgoing USAID Administrator Dr Rajiv Shah - Fogarty International Center @ NIH.mhtml", text="fogarty.txt",
         lead="Q&A with Rajiv Shah as he left USAID, from the NIH Fogarty International Center's Global Health Matters newsletter (Mar/Apr 2015), based on his final speech as Administrator (12 Feb 2015).",
         summary=[
             "Shah stepped down in February 2015 after five years leading nearly 10,000 staff in more than 70 countries. Before USAID: Under Secretary and Chief Scientist at the [[U.S. Department of Agriculture|🔵 U.S. Department of Agriculture]], and eight years at the [[Gates Foundation|🔵 Gates Foundation]].",
             "**Proudest of:** the Haiti earthquake recovery, the effort to stop Ebola in West Africa, and public-private partnerships to end hunger and preventable child death and bring electricity to the hundreds of millions without it.",
             "**How he changed USAID:** shut down 38% of the agency's program activities, including 30 global health programs and about as many agriculture programs, to invest at scale; got Congress to restore budget authority; rebuilt staff; worked with more local and private-sector partners; and built the [[U.S. Global Development Lab|🔵 U.S. Global Development Lab]], with partners such as Cargill, Coca-Cola, [[Texas A&M University|🎓 Texas A&M]] and [[Duke University|🎓 Duke]].",
             "**Lessons:** celebrate development workers as national heroes; keep a strong, accountable development agency; put recent successes into law; keep democracy, rights and governance programming; and close the infrastructure gap (\"a more than \\$1 trillion deficit annually in just Africa alone\").",
             "Page banner at capture (5 Dec 2026, not part of the 2015 article): \"Per Executive Order 14434, federal agencies are now using 'Super Intelligence' (SI) in place of 'Artificial Intelligence' (AI).\"",
         ],
         people=["Rajiv Shah"], organizations=["Fogarty International Center", "U.S. Department of Agriculture", "Gates Foundation", "U.S. Global Development Lab", "US Congress"],
         media=[], universities=["University of Michigan", "University of Pennsylvania", "Texas A&M University", "Duke University"], financial_institutions=[],
         social_media=[], states=[], topics=["USAID Internal Strategy", "Health Information"],
         passing=["Cargill and Coca-Cola (Global Development Lab partners; no vault notes)", "Haiti; West Africa; Africa (infrastructure deficit)"],
         tags=["usaid/shah"]),
]
for s in SOURCES:
    s["text_body"] = open(os.path.join(SRC, s["text"]), encoding="utf-8").read().strip()
    s["ties"] = {"People": s["people"], "Organizations": s["organizations"], "Media": s["media"], "Universities": s["universities"],
                 "Financial Institutions": s["financial_institutions"], "Social Media": s["social_media"], "States": s["states"],
                 "Topics": s["topics"]}

# ---------------------------------------------------------------------------------------------------------------

def q(v):
    return json.dumps(v, ensure_ascii=False)


def exists(folder, name):
    return os.path.exists(os.path.join(VAULT, folder, name + ".md"))


def link(folder, name, alias=None):
    return f"[[{name}|{EMOJI[folder]} {alias or name}]]"


def table_links(text):
    """In table rows, a wikilink's alias pipe must be escaped or Obsidian splits the cell."""
    return "\n".join(re.sub(r"\[\[([^\]|\\]+)\|", r"[[\1\\|", l) if l.startswith("|") else l for l in text.split("\n"))


def write(path, text):
    text = table_links(text)
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if old != text and not DRY:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8", newline="\n").write(text)


def md_text(s):
    """Source text as markdown body: escape what Obsidian would misread, keep headings and list markers."""
    out = []
    for line in s.split("\n"):
        line = line.replace("$", r"\$").replace("[[", "[ [").replace("]]", "] ]").replace("==", "= =")
        line = re.sub(r"(?<!^)#", r"\#", line) if not line.startswith("#") else line
        line = line.replace("|", r"\|") if not re.match(r"^(No\.|Year|\d+|–|FY\d|Award) ", line) else line
        out.append(line)
    # turn "a | b | c" rows into a table
    res, i = [], 0
    while i < len(out):
        if " | " in out[i] and (out[i].startswith("No. |") or out[i].startswith("Year |")):
            hdr = [c.strip() for c in out[i].split(" | ")]
            res += ["| " + " | ".join(hdr) + " |", "|" + "---|" * len(hdr)]
            i += 1
            while i < len(out) and " | " in out[i]:
                res.append("| " + " | ".join(c.strip() for c in out[i].split(" | ")) + " |")
                i += 1
            continue
        res.append(out[i])
        i += 1
    return "\n".join(res)


def source_note(s):
    fm = ["cssclasses: [\"type-usaid\"]", "type: \"usaid-source\"", f"title: {q(s['title'])}"]
    if s["date"]:
        fm.append(f"date: {q(s['date'])}")
    fm += [f"source_kind: {q(s['kind'])}", f"publisher: {q(s['publisher'])}"]
    if s.get("author"):
        fm.append(f"author: {q(s['author'])}")
    if s["url"]:
        fm.append(f"source_url: {q(s['url'])}")
    if s["saved"]:
        fm.append(f"saved: {q(s['saved'])}")
    fm.append(f"source_file: {q(s['file'])}")
    if s.get("pages"):
        fm.append(f"pages: {s['pages']}")
    key = {"People": "people", "Organizations": "organizations", "Media": "media", "Universities": "universities",
           "Financial Institutions": "financial_institutions", "Social Media": "social_media", "States": "states", "Topics": "topics"}
    for folder, names in s["ties"].items():
        fm.append(f"{key[folder]}: " + q([f"[[{n}]]" for n in names if exists(folder, n) or n in NEW]))
    fm += [f"tags: {q(['usaid', 'usaid/source'] + s['tags'])}", f"compiled: {q(COMPILED)}"]
    rows = [("Kind", s["kind"]), ("Publisher", s["publisher"])]
    if s.get("author"):
        rows.append(("Author", s["author"]))
    rows.append(("Date", ac.fmt_date(s["date"]) or "Not dated"))
    if s["url"]:
        rows.append(("Source page", s["url"]))
    if s["saved"]:
        rows.append(("Saved", ac.fmt_date(s["saved"])))
    rows.append(("File", f"`{s['file']}`"))
    body = [f"# {E} {s['name']}", "", f"> {s['lead']}", "", "| Field | Value |", "|---|---|"] + [f"| {a} | {b} |" for a, b in rows]
    body += ["", "## Summary"] + [f"- {x}" for x in s["summary"]]
    if s.get("caveat"):
        body += ["", f"> [!note] About this source", f"> {s['caveat']}"]
    body += ["", "## Ties to vault notes"]
    for folder, names in s["ties"].items():
        ns = [n for n in names if exists(folder, n) or n in NEW]
        if ns:
            body.append(f"- **{ {'Financial Institutions': 'Financial institutions', 'Social Media': 'Social media', 'States': 'U.S. states'}.get(folder, folder)}:** " + ", ".join(link(folder, n) for n in ns))
    body.append(f"- **USAID group:** {link('USAID', HUB)} · {link('USAID', ADMINS)}")
    if s["passing"]:
        body += ["", "## Passing mentions (not tagged)"] + [f"- {x}" for x in s["passing"]]
    body += ["", "## Original document"]
    if s["file"].endswith(".pdf"):
        body += [f"![[{os.path.basename(s['file'])}]]"]
    else:
        body += [f"A saved web page (MHTML). Obsidian can't display it; open the file in a browser, or see the source page: {s['url']}."]
    label = ("PDF text layer, cleaned: the administrators table is re-aligned (see the note above)." if s["file"].endswith(".pdf")
             else "Article text from the saved page; site menus, cookie notices and share buttons are left out.")
    body += ["", "## Extracted text", f"*{label}*", "", md_text(s["text_body"])]
    return "---\n" + "\n".join(fm) + "\n---\n\n" + "\n".join(body) + "\n"


# ---------------------------------------------------------------------------------------------------------------
# Mentions of new entities in the other source notes (presence of name).

def find_mentions(srcs):
    pats = {}
    for n, d in NEW.items():
        alts = sorted(d["aliases"], key=len, reverse=True)
        pats[n] = (re.compile(r"(?<![\w])(?:" + "|".join(alts) + r")(?![\w])"),
                   re.compile("|".join(EXCLUDE[n])) if EXCLUDE.get(n) else None)
    hits = collections.defaultdict(dict)  # entity -> source name -> (count, quote, matches)
    for s in srcs:
        if s["folder"] == FOLDER:
            continue
        if s["folder"] == "OIG Reports" and not s.get("fm_added"):
            # OIG notes keep the addressee, sender and people named in properties, not in the body
            fm, _ = ac.split_note(open(os.path.join(VAULT, s["folder"], s["name"] + ".md"), encoding="utf-8").read())
            extra = []
            for k, label in (("addressed_to", "Addressed to"), ("from", "From"), ("people_named", "People named")):
                v = ac.fm_get(fm, k)
                if v:
                    extra.append(f"{label}: {', '.join(v) if isinstance(v, list) else v}.")
            s["text"] = " ".join(extra) + " " + s["text"]
            s["fm_added"] = True
        for n, (p, ex) in pats.items():
            t = s["text"]
            if ex:
                t = ex.sub(lambda m: "␣" * len(m.group(0)), t)
            ms = list(p.finditer(t))
            if ms:
                hits[n][s["name"]] = (len(ms), ac.snippet(s["text"], ms[0].start(), ms[0].end()), ms)
    return hits


def entry(s, extra=""):
    d = ac.fmt_date(s["date"])
    k = f" — *{s['kind']}*" if s["kind"] else ""
    return f"- {d + ' · ' if d else ''}[[{s['name']}|{s['emoji']} {s['title']}]]{k}{extra}"


def usaid_section(name, tied):
    lines = ["## USAID group", f"Notes in the 🏛️ USAID group that concern {name}.", ""]
    for s in tied:
        lines.append(f"- [[{s['name']}|{E} {s['name']}]] — *{s['kind']}*")
    return "\n".join(lines) + "\n"


def mentioned_section(name, srcs, hits):
    out = ["## Mentioned in", f"Documents, OIG reports, reports and mind maps that name {name}. Each quotes the first mention.", ""]
    found = [s for s in srcs if s["name"] in hits]
    if not found:
        return "\n".join(out + ["None. Only the 🏛️ USAID group sources name them so far."]) + "\n"
    for folder, _ in ac.SOURCES:
        if folder == FOLDER:
            continue
        g = sorted([s for s in found if s["folder"] == folder], key=ac.sort_key)
        if g:
            out += [f"**{ac.GROUP_LABEL[folder]} ({len(g)})**", ""]
            for s in g:
                cnt, qt = hits[s["name"]][:2]
                out += [entry(s, f" · {cnt} mention{'s' if cnt > 1 else ''}"), f"    - {ac.md(qt)}"]
            out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


SHAH_BODY = """## Biography
Compiled from the five 🏛️ USAID-group sources on him. Each fact names its source: **RF** Rockefeller Foundation profile, **NYF** New York Fed profile (Jan 2024), **AAAS** American Academy of Arts and Sciences profile (Nov 2026), **NGS** National Geographic Society profile, **FIC** Fogarty Q&A (Mar/Apr 2015), **MH** USAID: A Meta History (Dec 2026).

| Period | Role | Sources |
|---|---|---|
| — | Raised outside Detroit, [[Michigan|🗽 Michigan]]. Graduate of the [[University of Michigan|🎓 University of Michigan]], the [[University of Pennsylvania|🎓 University of Pennsylvania]] School of Medicine (M.D.) and the Wharton School (M.B.A.) | RF, NYF, NGS, FIC |
| 2001–09 | [[Gates Foundation|🔵 Bill & Melinda Gates Foundation]]: a director; managed work in global health, agriculture and financial services; created (RF: "helped create") the International Finance(ing) Facility for Immunization | AAAS, NYF, RF, FIC ("eight years") |
| 2009–10 | [[U.S. Department of Agriculture|🔵 U.S. Department of Agriculture]]: chief scientist and Under Secretary for Research, Education, and Economics; created the National Institute of Food and Agriculture | AAAS, NYF, NGS, FIC |
| 2009 | Appointed USAID Administrator by President Obama; unanimously confirmed by the Senate | RF, NGS, AAAS |
| Jan 2010 – Feb 2015 | 16th Administrator of USAID (NYF: "from 2009 to 2015"; AAAS: 2010–15). Led nearly 10,000 staff in more than 70 countries (FIC); "the \\$20 billion agency" (NGS). Served on the [[National Security Council|🔵 National Security Council]]; led the U.S. responses to the 2010 Haiti earthquake and the 2014 West Africa Ebola epidemic; won bipartisan support for the Global Food Security Act and the Electrify Africa Act; cut 38% of program activities; built the [[U.S. Global Development Lab|🔵 U.S. Global Development Lab]]. Final speech as Administrator 12 Feb 2015 | MH, RF, NYF, AAAS, NGS, FIC |
| 2015 | Distinguished Fellow in Residence, [[Georgetown University|🎓 Georgetown University]] | AAAS, NYF, NGS |
| 2015–17 | Co-founder, managing partner of [[Latitude Capital|🏦 Latitude Capital]] (private equity; power, infrastructure and energy in Africa and Asia) | AAAS, NYF, NGS |
| 2017– | President, [[Rockefeller Foundation|🔵 Rockefeller Foundation]] | AAAS, RF, NYF, NGS |
| 2021 | Elected to the [[American Academy of Arts and Sciences|🔵 American Academy of Arts and Sciences]] | AAAS |
| Oct 2023 | Published *Big Bets: How Large-Scale Change Really Happens* (Simon & Schuster's Simon Element) | RF, NYF, NGS |
| Jan 2024 | Profile on the [[Federal Reserve Bank of New York|🏦 Federal Reserve Bank of New York]] board of directors pages | NYF |

**Other affiliations:** member of the [[Trilateral Commission|🔵 Trilateral Commission]]; trustee of the [[National Geographic Society|🔵 National Geographic Society]]; Board of Advisors of the [[International Rescue Committee|🔵 International Rescue Committee]] (AAAS, NGS).

**Awards:** Secretary of State's Distinguished Service Award (2013); U.S. Global Leadership Award; Thomas Jefferson Foundation Medal in Citizen Leadership from the [[University of Virginia|🎓 University of Virginia]] and Monticello (2020); Champion for Change Innovation Award, International Center for Research on Women (2017); several honorary degrees (AAAS, NYF, NGS).

**Online:** [[Twitter|📱 Twitter]] (@rajshah) and [[LinkedIn|📱 LinkedIn]], linked from the RF profile.

**Family:** married to Shivam Mallick Shah; three children (RF, NGS).

**Where the sources differ:** the year he became Administrator (appointed in 2009; in office from January 2010); whether he "created" (NYF, NGS) or "helped create" (RF) the immunization facility, and its name ("Finance" in RF, "Financing" in NYF and NGS).
"""


def entity_note(name, d, tied, srcs, hits):
    folder = d["folder"]
    found = [s for s in srcs if s["name"] in hits.get(name, {})]
    m_names = [f"[[{s['name']}]]" for s in sorted(found, key=ac.sort_key)]
    usaid_names = [f"[[{s['name']}]]" for s in tied]
    tag0 = {"People": "person", "Organizations": "organization", "Universities": "university", "Media": "media",
            "Financial Institutions": "financial-institution"}[folder]
    css = {"People": "type-person", "Organizations": "type-org", "Universities": "type-university", "Media": "type-media",
           "Financial Institutions": "type-finance"}[folder]
    typ = {"People": "person", "Organizations": "organization", "Universities": "university", "Media": "media",
           "Financial Institutions": "financial institution"}[folder]
    fm = [f"cssclasses: [\"{css}\"]", f"type: \"{typ}\""]
    rows = []
    if folder == "People":
        aff = dict(d["fields"]).get("Affiliation", "")
        fm += [f"affiliation: {q(aff)}", f"role: {q(d['lead'])}"]
        rows = d["fields"]
        tags = ["person", "usaid" if "USAID" in aff else "other", "usaid/leadership"]
    elif folder == "Organizations":
        fm.append(f"category: {q(d['category'])}")
        rows = [("Category", d["category"])]
        tags = ["organization", ac.slug(d["category"]).replace("-", "-")]
    elif folder == "Universities":
        fm += [f"country: {q(d['country'])}", f"state: {q('[[' + d['state'] + ']]')}"]
        rows = [("Country", link("Countries", d["country"])), ("State", link("States", d["state"]))]
        tags = ["university"]
    elif folder == "Media":
        fm.append(f"media_kind: {q(d['media_kind'])}")
        rows = [("Kind", d["media_kind"])]
        tags = ["media", "media/" + ac.slug(d["media_kind"])]
    else:
        fm += [f"finance_kind: {q(d['finance_kind'])}", f"country: {q(d['country'])}", f"headquarters: {q(d['hq'])}"]
        rows = [("Kind", d["finance_kind"]), ("Country", link("Countries", d["country"])), ("Headquarters", d["hq"])]
        tags = ["financial-institution", "finance/" + ac.slug(d["finance_kind"])]
    fm += ["document_count: " + str(sum(1 for s in found if s["folder"] == "Documents")), f"mention_count: {len(found)}",
           f"mentioned_in: {q(m_names)}", f"usaid_notes: {q(usaid_names)}", f"tags: {q(tags)}", f"generated_by: \"add_usaid\"",
           f"added: {q(COMPILED)}", f"compiled: {q(COMPILED)}"]
    rows = rows + [("Mentioned in", f"{len(found)} other note{'s' if len(found) != 1 else ''}")]
    body = [f"# {EMOJI[folder]} {name}", "", f"> {d['lead']}", "", "| Field | Value |", "|---|---|"] + [f"| {a} | {b} |" for a, b in rows]
    if d.get("note"):
        body += ["", f"*{d['note']}*"]
    text = "\n".join(body) + "\n"
    if name == "Rajiv Shah":
        text += "\n" + SHAH_BODY
    text += "\n" + usaid_section(name, tied) + "\n" + mentioned_section(name, srcs, hits.get(name, {}))
    return text, fm


def merge_new_note(path, fm_new, body_new):
    """Keep sections other scripts added to an existing generated note (Line items, Countries ...) after ours."""
    if os.path.exists(path):
        old = open(path, encoding="utf-8").read()
        ofm, obody = ac.split_note(old)
        keep_fm = [l for l in ofm if l.split(":")[0] in ("line_items", "reports", "oig_reports", "mind_maps", "states", "countries_mentioned")]
        own = {"USAID group", "Mentioned in", "Biography"}
        extra = []
        for m in re.finditer(r"\n(## (.+?)\n.*?)(?=\n## |\Z)", obody, re.S):
            if m.group(2) not in own:
                extra.append(m.group(1).rstrip("\n"))
        i = next((k for k, l in enumerate(fm_new) if l.startswith("generated_by:")), len(fm_new))
        fm_new = fm_new[:i] + keep_fm + fm_new[i:]
        # keep the #oig/... tags add_oig.py puts on tied notes
        otags = [t for t in (ac.fm_get(ofm, "tags") or []) if isinstance(t, str) and t.startswith("oig/")]
        if otags:
            fm_new = [("tags: " + q([t for t in json.loads(l[5:]) if not t.startswith("oig/")] + otags)) if l.startswith("tags:") else l
                      for l in fm_new]
        if extra:
            body_new = body_new.rstrip("\n") + "\n\n" + "\n\n".join(extra) + "\n"
    return "---\n" + "\n".join(fm_new) + "\n---\n\n" + body_new


def tie_existing(folder, name, tied):
    path = os.path.join(VAULT, folder, name + ".md")
    text = open(path, encoding="utf-8").read()
    fm, body = ac.split_note(text)
    # drop the key and, if Obsidian rewrote it as a block list, its "  - " item lines
    keep, skip = [], False
    for l in fm:
        if l.startswith("usaid_notes:"):
            skip = True
            continue
        if skip and l.startswith("  - "):
            continue
        skip = False
        keep.append(l)
    fm = keep
    body = re.sub(r"\n## USAID group\n.*?(?=\n## |\Z)", "", body, flags=re.S)
    if tied:
        i = next((k for k, l in enumerate(fm) if l.startswith("compiled:")), len(fm))
        fm.insert(i, "usaid_notes: " + q([f"[[{s['name']}]]" for s in tied]))
        sec = "\n" + usaid_section(name, tied)
        m = re.search(r"\n## Line items\n", body)
        body = body[:m.start()] + sec + body[m.start():] if m else body.rstrip("\n") + "\n" + sec
    write(path, "---\n" + "\n".join(fm) + "\n---\n" + body)


# ---------------------------------------------------------------------------------------------------------------
# Hub and administrators notes.

def pl(n):
    return link("People", n)


def admins_note():
    rows = []
    for no, name, tenure, pres in ADMIN_ROWS:
        rows.append(f"| {no} | {pl(name)}{' (acting)' if no == '–' else ''} | {tenure} | {pres} |")
    igs = [f"- {pl(n)}: {r}" for n, r in IG_ROLE.items()]
    return f"""---
cssclasses: ["type-usaid"]
type: "usaid"
people: {q(['[[' + r[1] + ']]' for r in ADMIN_ROWS] + ['[[Paloma Adams-Allen]]', '[[Isobel Coleman]]', '[[Pete Marocco]]', '[[Jeremy Lewin]]', '[[Kenneth Jackson]]'] + ['[[' + n + ']]' for n in IG_ROLE])}
sources: ["[[{META}]]"]
tags: ["usaid", "usaid/leadership"]
compiled: "{COMPILED}"
---

# {E} Administrators of USAID

> Nineteen Senate-confirmed administrators and nine acting ones led USAID from 1961 to 2026, plus the deputies and inspectors general the sources name. From {link('USAID', META)}, which takes the list from Wikipedia's "Administrator of USAID" and notes that Hamilton's start date varies by source.

## Administrators
"–" marks an acting administrator.

| No. | Administrator | Tenure | President |
|---|---|---|---|
""" + "\n".join(rows) + f"""

- Randall Tobias was the shortest-serving Senate-confirmed administrator.
- The Meta History names Natsios, Shah and Green as the most consequential reformers (marked "background": general knowledge, not a retrieved source).
- {pl('Rajiv Shah')} has a full biography from five web profiles in this group.
- Since 2017 the administrator has been a permanent member of the [[National Security Council|🔵 National Security Council]] Deputies Committee.

## Deputies
- **Power era:** {pl('Paloma Adams-Allen')} (management and resources) and {pl('Isobel Coleman')} (policy and programming).
- **2025 dismantlement team:** {pl('Pete Marocco')} left as acting deputy administrator in March 2025. {pl('Jeremy Lewin')}, a [[Department of Government Efficiency|🔵 DOGE]] staffer, became deputy administrator for policy and programs and chief operating officer, running day-to-day operations from 20 March 2025. {pl('Kenneth Jackson')} became deputy administrator for management and resources and chief financial officer.
- **After the merger:** Lewin and {pl('Eric Ueland')} are the [[State Department|🔵 State Department]] officials Senate appropriators address on closeout.

## Inspectors General
Named in the [[USAID Office of Inspector General|🔵 Office of Inspector General]]'s testimony listings (undated in the source):
""" + "\n".join(igs) + "\n"


def hub_note(n_new, units):
    unit_links = ", ".join(link("Organizations", u) for u in units)
    srcs = "\n".join(f"- {link('USAID', s['name'])} — *{s['kind']}*" for s in SOURCES)
    return f"""---
cssclasses: ["type-usaid"]
type: "usaid"
aliases: ["United States Agency for International Development", "U.S. Agency for International Development"]
established: "1961"
status: "Emptied; programs run by the State Department (Dec 2026)"
sources: {q(['[[' + s['name'] + ']]' for s in SOURCES])}
tags: ["usaid", "usaid/hub"]
compiled: "{COMPILED}"
---

# {E} USAID

> The United States Agency for International Development. Created in 1961, written into statute in 1998, and emptied in 2025–26, when its programs moved to the State Department. This note is the hub of the 🏛️ USAID group; facts come from {link('USAID', META)} unless marked otherwise.

| Field | Value |
|---|---|
| Established | 1961, by Executive Order 10973, to implement the Foreign Assistance Act of 1961 |
| In statute | 1998 Foreign Affairs Reform and Restructuring Act (22 U.S.C. 6563), under the Secretary of State's direct authority |
| Status (Dec 2026) | Still exists in law; emptied by the executive branch; programs run by the [[State Department|🔵 State Department]] |
| Head | {pl('Eric Ueland')}, acting administrator since 24 Nov 2025 |
| Workforce | More than 10,000 at the end of FY2023, about two-thirds overseas; 60+ missions |
| Reach | About 130 countries in FY2024 |
| Leaders | 19 confirmed administrators, 9 acting: see {link('USAID', ADMINS)} |

> [!note] Sourcing
> The Meta History marks facts drawn from general knowledge rather than a retrieved source as "(background)" and asks that they be verified. They are marked *(background)* here too.

## Timeline
- **1948–1961:** precursors from the Marshall Plan's Economic Cooperation Administration through MSA, FOA, ICA and the Development Loan Fund. *(background)*
- **1961:** Kennedy asks Congress to consolidate aid; the Foreign Assistance Act passes and Executive Order 10973 creates USAID. {pl('Fowler Hamilton')} is the first administrator.
- **1980–81:** the [[USAID Office of Inspector General|🔵 Office of Inspector General]] is created by P.L. 96-533 and comes under the Inspector General Act.
- **1990s:** Senator Jesse Helms tries to abolish USAID; the compromise folds ACDA and USIA into State and keeps USAID. *(background)*
- **1998:** the Foreign Affairs Reform and Restructuring Act codifies USAID.
- **Jan 2010 – Feb 2015:** {pl('Rajiv Shah')} is administrator (Haiti earthquake, West Africa Ebola, U.S. Global Development Lab).
- **2017:** the administrator becomes a permanent member of the [[National Security Council|🔵 National Security Council]] Deputies Committee.
- **2020:** OFDA and Food for Peace merge into the [[USAID Bureau for Humanitarian Assistance|🔵 Bureau for Humanitarian Assistance]]. *(background)*
- **May 2021 – 20 Jan 2025:** [[Samantha Power|🔴 Samantha Power]] is administrator.
- **20 Jan – 3 Feb 2025:** {pl('Jason Gray')} acting; then {pl('Marco Rubio')} acting (3 Feb – 29 Aug 2025).
- **Mar 2025:** {pl('Pete Marocco')} leaves; {pl('Jeremy Lewin')} ([[Department of Government Efficiency|🔵 DOGE]]) runs day-to-day operations from 20 March. Judge Theodore Chuang rules that DOGE's shutdown likely violated the Constitution.
- **1 Jul 2025:** Rubio announces USAID will stop implementing foreign assistance; programs that fit administration policy move to State.
- **Jul 2025:** Congress rescinds \\$7.9B, mostly USAID-administered money.
- **29 Aug 2025:** {pl('Russ Vought')} becomes acting administrator; the administration proposes a further \\$4.9B rescission.
- **24 Nov 2025:** {pl('Eric Ueland')} becomes acting administrator.
- **3 Feb 2026:** the FY2026 act (P.L. 119-75) routes former USAID accounts to State.
- **Jan 2025 – Mar 2026:** about 6,780 of 7,510 awards terminated (\\$79.1B in obligations); about \\$52.1B in active awards now at State ([[Government Accountability Office|🔵 GAO]], GAO-26-108607).
- **24 Jun 2026:** Senate appropriators demand the list of roughly 5,600 terminated contracts, property dispositions and monthly closeout briefings.
- **Sep 2026:** GAO finds State lacks documented guidance for consistent aid decisions.

## Mission
The founding mission was long-range economic and social development under one civilian agency, building stable, friendly, self-sustaining partner states; it drifted with each administration. The modern statement: "promote and demonstrate democratic values abroad, and advance a free, peaceful, and prosperous world." Emphases moved from Cold War anti-communism to humanitarian work and health (PEPFAR), "self-reliance" under {pl('Mark Green')} and localization under [[Samantha Power|🔴 Samantha Power]]. *(background)*

## Structure
USAID's internal organization isn't set in statute, so presidents reshaped it freely. Standing units: regional bureaus, Global Health, Humanitarian Assistance, the Office of Transition Initiatives and the Office of Inspector General. *(background)*

**USAID units with notes in this vault:** {unit_links}

## Money
No clean historical series exists, because some accounts were co-managed with State ([[Congressional Research Service|🔵 CRS]]).
- Disbursements rose from \\$18.6B (2014) to \\$33.2B (2022) ([[Devex|📰 Devex]]); USAID managed over \\$35B in FY2024, more than a third of combined SFOPS and food-aid funding.
- Foreign aid was about 1% of the federal budget (FY2019 framing). The top sector shifted from health (from the early 1990s) to humanitarian aid (FY2022, FY2024) and governance (FY2023, Ukraine). Sector mandates can fix up to two-thirds of the program budget.
- FY2025: funding held at FY2024 levels in March 2025, then \\$7.9B rescinded in July. FY2026: the request cut foreign operations 47.1%; P.L. 119-75 gives \\$50.0B (16% below FY2025), including \\$5.4B for a new humanitarian account, \\$1.2B for Food for Peace and \\$62.5M for oversight of programs now at State.
- These figures are catalogued as 💲 line items; see [[Line Items Index|💲 Line Items Index]].

## Congress and oversight
- **Congress** ([[US Congress|🔵 US Congress]]): authorizers are Senate Foreign Relations and House Foreign Affairs; appropriators are the SFOPS subcommittees (the House's is NSRP in the 119th Congress). Congress never voted to abolish USAID; it ratified the dismantlement only indirectly, through the July 2025 rescission and the FY2026 act. 2025 bills to abolish it (H.R. 1029, H.R. 1123) and to block abolition (H.R. 1196) weren't enacted.
- **GAO** ([[Government Accountability Office|🔵 Government Accountability Office]]): award terminations (GAO-26-108607) and State's aid decisions (Sep 2026).
- **Inspector General** ([[USAID Office of Inspector General|🔵 USAID Office of Inspector General]]): created 1980; testimony to Congress from 2010 through the FY2026 budget hearing; it kept publishing after the agency was emptied. Its audits, evaluations, alerts and Lead IG reports in this vault are the 🔍 OIG reports group (see [[Home]]).
- **Courts:** Judge Theodore Chuang's March 2025 ruling on DOGE's shutdown (outcome not verified by the source).

## Sources in this group
{srcs}

## Related notes
- Leadership: {link('USAID', ADMINS)}; [[USAID Office of the Administrator|🔵 USAID Office of the Administrator]]
- Topic: [[USAID Internal Strategy|🟣 USAID Internal Strategy]]
- Every document in the collection: [[Timeline]]
"""


# ---------------------------------------------------------------------------------------------------------------

def home_section(n_new):
    return f"""## USAID
The agency itself: [[{HUB}|{E} USAID]] (status, timeline, structure, money, oversight) and [[{ADMINS}|{E} Administrators of USAID]] (every administrator, acting administrator, deputy and inspector general named). Sources: {", ".join(link('USAID', s['name']) for s in SOURCES)}.
"""


def readme_section(n_new, tied_existing):
    return f"""## USAID group
- `{FOLDER}/` holds 🏛️ notes (amber, `{COLOR}`) about the agency itself, added on 5 Dec 2026. The group's graph path is `path:{FOLDER}`.
    - [[{HUB}]]: hub note with the agency's status, timeline, mission, structure, money and oversight, and links to every USAID unit note.
    - [[{ADMINS}]]: all 19 confirmed and 9 acting administrators (1961–2026), the deputies and the inspectors general the sources name.
    - Six source notes: [[{META}]] (`_Sources/PDFs/USAID A Meta History.pdf`, compiled 5 Dec 2026) and five saved web pages on Rajiv Shah, Administrator 2010–15, in `_Sources/External Sources/` (Rockefeller Foundation, Federal Reserve Bank of New York, American Academy of Arts and Sciences and National Geographic Society profiles, and a 2015 NIH Fogarty Q&A).
- The Meta History marks facts taken from general knowledge as "(background)"; the hub keeps those marks. Its PDF text layer puts the administrators' tenures one row below their names, so the extracted text on its note re-aligns the table.
- {n_new} new notes for people, organizations, universities, media and financial institutions the sources name: every administrator and acting administrator without a note, the 2025 deputies, the inspectors general, Rajiv Shah (with a sourced biography table), the USAID Office of Inspector General, the Bureau for Humanitarian Assistance, the U.S. Global Development Lab, GAO, CRS, DOGE, USDA, the Fogarty International Center, the Rockefeller Foundation, the National Geographic Society, the American Academy of Arts and Sciences, the Trilateral Commission, the University of Michigan, Texas A&M, Devex, UPI and Latitude Capital. They have an `added` property.
- Each new note lists the USAID-group notes that tie it ("USAID group") and every document, OIG report, report and mind map whose text names it ("Mentioned in"), with the first mention quoted, under the same presence-of-name rule as Countries. For example, Eric Ueland's note lists the OIG reports addressed to him. Matches were checked by hand; Paul Martin-Rozumiłowicz doesn't count for Paul Martin.
- {tied_existing} existing notes that a USAID source ties (State Department, US Congress, Samantha Power, Isobel Coleman, the Federal Reserve Bank of New York, Georgetown and others) have a `usaid_notes` property and a "USAID group" section.
- The source notes count as sources for Countries and Line items: countries they name get "Mentioned in" entries, and their dollar figures are line items.
- `_Sources/Scripts/add_usaid.py` builds all of this from the cleaned text in `_Sources/Scripts/usaid/` and is safe to re-run. Run it after the other `add_*.py` scripts and before add_countries.py and add_line_items.py. `--report` prints every mention of the new entities for checking.
"""


def update_home_readme(n_new, tied_existing):
    p = os.path.join(VAULT, "Home.md")
    t = open(p, encoding="utf-8").read()
    t = re.sub(r"\n- 🏛️ USAID \(\d+\)", "", t)
    n_notes = len([f for f in os.listdir(os.path.join(VAULT, FOLDER)) if f.endswith(".md")]) if os.path.isdir(os.path.join(VAULT, FOLDER)) else len(SOURCES) + 2
    t = re.sub(r"(- 🔍 OIG reports \(\d+\)\n)", lambda m: m.group(1) + f"- {E} USAID ({n_notes})\n", t, count=1)
    t = ac.replace_section(t, "USAID", home_section(n_new), "Maps")
    write(p, t)
    p = os.path.join(VAULT, "README.md")
    t = open(p, encoding="utf-8").read()
    t = t.replace(f" · {E} USAID", "").replace("🔍 OIG reports · ", f"🔍 OIG reports · {E} USAID · ", 1)
    if "- `USAID/`:" not in t:
        t = t.replace("- [[Timeline]]: every document in date order.",
                      "- `USAID/`: the agency itself: hub note, administrators, and sources on its history (see USAID group below).\n- [[Timeline]]: every document in date order.", 1)
    t = ac.replace_section(t, "USAID group", readme_section(n_new, tied_existing), "Countries group")
    write(p, t)


def update_css_graph():
    p = os.path.join(VAULT, ".obsidian", "snippets", "type-colors.css")
    css = open(p, encoding="utf-8").read()
    if ".type-usaid" not in css:
        c = COLOR
        css = css.rstrip() + f"""

/* USAID (amber) */
.type-usaid {{ --tc: {c}; }}
.type-usaid .inline-title,
.type-usaid h1, .type-usaid h2, .type-usaid h3,
.type-usaid .cm-header {{ color: {c}; }}
.type-usaid h1, .type-usaid h2 {{ border-bottom: 2px solid {c}55; padding-bottom: 2px; }}
.type-usaid blockquote, .type-usaid .cm-quote {{ border-left: 4px solid {c}; }}
.type-usaid th {{ background: {c}22; border-bottom: 2px solid {c}; }}
.type-usaid .metadata-container {{ border-left: 4px solid {c}; padding-left: 8px; }}
.nav-folder-title[data-path="{FOLDER}"] .nav-folder-title-content {{ color: {c}; font-weight: 600; }}
.nav-file-title[data-path^="{FOLDER}/"] {{ border-left: 3px solid {c}; border-radius: 0; }}
.nav-file-title[data-path^="{FOLDER}/"] .nav-file-title-content {{ color: {c}; }}
"""
        write(p, css + "\n" if not css.endswith("\n") else css)
    p = os.path.join(VAULT, ".obsidian", "graph.json")
    g = json.load(open(p, encoding="utf-8"))
    qq = f"path:{FOLDER}"
    if not any(x.get("query") == qq for x in g.get("colorGroups", [])):
        g.setdefault("colorGroups", []).append({"query": qq, "color": {"a": 1, "rgb": int(COLOR[1:], 16)}})
        write(p, json.dumps(g, indent=2))


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    # 1. source notes, hub and administrators
    for s in SOURCES:
        write(os.path.join(VAULT, FOLDER, s["name"] + ".md"), source_note(s))
    units = sorted([f[:-3] for f in os.listdir(os.path.join(VAULT, "Organizations")) if f.startswith("USAID ") and f.endswith(".md")]
                   + [n for n, d in NEW.items() if d["folder"] == "Organizations" and n.startswith("USAID ") and not exists("Organizations", n)]
                   + ["U.S. Global Development Lab"])
    units = sorted(set(units))
    write(os.path.join(VAULT, FOLDER, ADMINS + ".md"), admins_note())
    # 2. mentions of new entities in the other sources
    srcs = ac.load_sources()
    hits = find_mentions(srcs)
    if REPORT:
        for n in sorted(hits):
            print(f"=== {n} ({len(hits[n])} notes)")
            for sname, (cnt, _, ms) in sorted(hits[n].items()):
                s = next(x for x in srcs if x["name"] == sname)
                for m in ms[:3]:
                    print(f"  [{s['folder'][:3]}] {sname[:50]} :: {s['text'][max(0, m.start() - 60):m.end() + 60]}")
        return
    # 3. who ties what
    tied = collections.defaultdict(list)  # (folder, name) -> [source]
    for s in SOURCES:
        for folder, names in s["ties"].items():
            for n in names:
                tied[(folder, n)].append(s)
    for n in [r[1] for r in ADMIN_ROWS] + ["Paloma Adams-Allen", "Isobel Coleman", "Pete Marocco", "Jeremy Lewin", "Kenneth Jackson"] + list(IG_ROLE):
        tied[("People", n)] = tied[("People", n)] or []
    admin_people = {r[1] for r in ADMIN_ROWS} | {"Paloma Adams-Allen", "Isobel Coleman", "Pete Marocco", "Jeremy Lewin", "Kenneth Jackson"} | set(IG_ROLE)
    hub_stub = dict(name=HUB, kind="Hub note")
    adm_stub = dict(name=ADMINS, kind="Administrators, deputies and inspectors general")
    n_new = 0
    tied_existing = 0
    for (folder, n), ss in sorted(tied.items(), key=lambda x: x[0]):
        ss = list(ss)
        if folder == "People" and n in admin_people:
            ss = [adm_stub] + ss
        if n in ("Eric Ueland", "Marco Rubio", "Rajiv Shah", "USAID Office of Inspector General", "Government Accountability Office",
                 "Department of Government Efficiency", "Jeremy Lewin", "State Department", "US Congress", "Samantha Power"):
            ss = [hub_stub] + ss
        if n in NEW and not (exists(folder, n) and "generated_by: \"add_usaid\"" not in open(os.path.join(VAULT, folder, n + ".md"), encoding="utf-8").read()):
            body, fm = entity_note(n, NEW[n], ss, srcs, hits)
            path = os.path.join(VAULT, folder, n + ".md")
            write(path, merge_new_note(path, fm, body))
            n_new += 1
        elif exists(folder, n):
            tie_existing(folder, n, ss)
            tied_existing += 1
        else:
            print("WARNING: no note for", folder, n)
    for n, d in NEW.items():
        if (d["folder"], n) not in tied:
            body, fm = entity_note(n, d, [hub_stub], srcs, hits)
            path = os.path.join(VAULT, d["folder"], n + ".md")
            write(path, merge_new_note(path, fm, body))
            n_new += 1
    write(os.path.join(VAULT, FOLDER, HUB + ".md"), hub_note(n_new, units))
    update_home_readme(n_new, tied_existing)
    update_css_graph()
    print(f"{len(SOURCES)} sources, {n_new} new entity notes, {tied_existing} existing notes tied; "
          + ", ".join(f"{n}: {len(h)}" for n, h in sorted(hits.items(), key=lambda x: -len(x[1]))[:12]))


if __name__ == "__main__":
    main()
