"""Media group: news and media organizations, journalists and media personalities.

Scans document text (summary + extracted text), mind map outlines and report
notes for a curated list of media entities (names, aliases and web domains),
then writes one 📰 note per entity in Media/, a `media` property and "Media"
section on each referencing document, map and report, and a "Media based here"
list on country notes. Existing organization and people notes for media
entities are moved into Media/ (links resolve by name, so they keep working).

Safe to re-run. Usage: python -I add_media.py <vault folder> [--dry]
"""
import json, os, re, shutil, sys

VAULT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(os.path.dirname(__file__), "..", ".."))
DRY = "--dry" in sys.argv
MDIR = os.path.join(VAULT, "Media")
COMPILED = "2026-11-28"
E = "📰"

# kind codes
OUT, BRD, MAG, AGY, STATE, FRINGE, FACT, JORG, COMP, JOUR, PERS = (
    "News outlet", "Broadcaster", "Magazine", "News agency", "State-affiliated media", "Partisan or fringe site",
    "Fact-checker", "Journalism organization", "Media company", "Journalist", "Commentator or media personality")
KIND_ORDER = [OUT, BRD, MAG, AGY, STATE, FRINGE, FACT, JORG, COMP, JOUR, PERS]

# name, kind, country, name regex (or None), domains, role (people only), moved-from folder
ENT = []


def m(name, kind, country="", pat=None, dom=(), role="", moved=None):
    ENT.append(dict(name=name, kind=kind, country=country, pat=pat, dom=list(dom), role=role, moved=moved))


# --- US and international news outlets
m("The New York Times", OUT, "United States", r"New York Times|\bNY ?Times\b|\bNYT\b", ["nytimes.com"])
m("The Washington Post", OUT, "United States", r"Washington Post|WASHINGTON POST", ["washingtonpost.com"])
m("The Wall Street Journal", OUT, "United States", r"Wall Street Journal|\bWSJ\b", ["wsj.com"])
m("Bloomberg News", OUT, "United States", r"Bloomberg (?:News|Businessweek|Government|Law|Opinion|Television|TV)|\(Bloomberg\)", ["bloomberg.com", "bgov.com"])
m("USA Today", OUT, "United States", r"USA Today|USA TODAY", ["usatoday.com"])
m("U.S. News & World Report", OUT, "United States", r"U\.?S\.? News (?:&|and) World Report", ["usnews.com"])
m("Politico", OUT, "United States", r"\bPolitico\b|\bPOLITICO\b", ["politico.com", "politico.eu"])
m("Axios", OUT, "United States", r"\bAxios\b", ["axios.com"])
m("The Hill", OUT, "United States", r"\(The Hill\)|The Hill\.com", ["thehill.com"])
m("BuzzFeed News", OUT, "United States", r"Buzz[Ff]eed(?: News)?", ["buzzfeednews.com", "buzzfeed.com"])
m("HuffPost", OUT, "United States", r"HuffPost|Huffington Post", ["huffpost.com", "huffingtonpost.in", "huffingtonpost.com"])
m("Vox", OUT, "United States", None, ["vox.com"])
m("Vice News", OUT, "United States", r"Vice News|VICE News|\bVice Media\b", ["vice.com"])
m("Slate", OUT, "United States", r"\bSlate\b(?= magazine|\.com|,)", ["slate.com"])
m("Business Insider", OUT, "United States", r"Business Insider", ["businessinsider.com"])
m("MarketWatch", OUT, "United States", r"MarketWatch", ["marketwatch.com"])
m("Yahoo News", OUT, "United States", r"Yahoo News|Yahoo Finance|Yahoo! News", ["news.yahoo.com", "finance.yahoo.com"])
m("The Conversation", OUT, "", r"The Conversation\b(?= \(|,|\.)", ["theconversation.com"])
m("ProPublica", OUT, "United States", r"ProPublica", ["propublica.org"])
m("The Intercept", OUT, "United States", r"The Intercept\b", ["theintercept.com"])
m("Mother Jones", OUT, "United States", r"Mother Jones", ["motherjones.com"])
m("The Verge", OUT, "United States", r"The Verge\b", ["theverge.com"])
m("Engadget", OUT, "United States", r"Engadget", ["engadget.com"])
m("Ars Technica", OUT, "United States", r"Ars Technica", ["arstechnica.com"])
m("Protocol", OUT, "United States", r"Protocol \(reporter\)", ["protocol.com"])
m("SecurityWeek", OUT, "United States", r"SecurityWeek", ["securityweek.com"])
m("CSO Online", OUT, "United States", r"CSO Online", ["csoonline.com"])
m("GovTech", OUT, "United States", r"Government Technology magazine|GovTech\.com", ["govtech.com"])
m("AdExchanger", OUT, "United States", r"AdExchanger", ["adexchanger.com"])
m("Ad Age", OUT, "United States", r"\bAd ?Age\b|AdAge", ["adage.com"])
m("Deadline", OUT, "United States", r"Deadline Hollywood", ["deadline.com"])
m("Law.com", OUT, "United States", None, ["law.com"])
m("Nieman Lab", OUT, "United States", r"Nieman ?Lab", ["niemanlab.org"])
m("Columbia Journalism Review", OUT, "United States", r"Columbia Journalism Review|\bCJR\b", ["cjr.org"])
m("Spokesman-Review", OUT, "United States", r"Spokesman-Review", ["spokesman.com"])
m("Tribune-Star", OUT, "United States", r"Tribune-Star", ["tribstar.com"])
m("Pahrump Valley Times", OUT, "United States", r"Pahrump Valley Times", ["pvtimes.com"])
m("Urban Milwaukee", OUT, "United States", r"Urban Milwaukee", ["urbanmilwaukee.com"])
m("Chicago Sun-Times", OUT, "United States", r"Chicago Sun-Times", [])
m("Digital Information World", OUT, "", r"Digital Information World", ["digitalinformationworld.com"])
m("Security Newspaper", OUT, "", None, ["securitynewspaper.com"])
m("PublicTechnology", OUT, "United Kingdom", r"PublicTechnology", ["publictechnology.net"])
m("The Guardian", OUT, "United Kingdom", r"\bGuardian\b(?! Angels)", ["theguardian.com"])
m("Financial Times", OUT, "United Kingdom", r"Financial Times", ["ft.com"])
m("Financial News", OUT, "United Kingdom", r"Financial News London|\bfnlondon\b", ["fnlondon.com"])
m("Daily Mail", OUT, "United Kingdom", r"Daily Mail", ["dailymail.co.uk"])
m("The Times (London)", OUT, "United Kingdom", r"The Times\b(?! of India)(?=,| \(London\)| of London)", ["thetimes.co.uk"])
m("The Sydney Morning Herald", OUT, "", r"Sydney Morning Herald", ["smh.com.au"])
m("National Post", OUT, "", r"National Post", ["nationalpost.com"])
m("Toronto Star", OUT, "", r"Toronto Star", ["thestar.com"])
m("Die Zeit", OUT, "Germany", r"Die Zeit|ZEIT ONLINE", ["zeit.de"])
m("Bellingcat", OUT, "Netherlands", r"Bellingcat", ["bellingcat.com"])
m("Storyful", AGY, "", r"Storyful", ["storyful.com"])
m("South China Morning Post", OUT, "China", r"South China Morning Post|\bSCMP\b", ["scmp.com"])
m("Asia Times Financial", OUT, "", r"Asia Times", ["asiatimesfinancial.com", "asiatimes.com"])
m("Rest of World", OUT, "", r"Rest of World\b(?= \(|,|\.)", ["restofworld.org"])
# --- broadcasters
m("BBC", BRD, "United Kingdom", r"\bBBC\b(?! Media Action)", ["bbc.com", "bbc.co.uk"])
m("CNN", BRD, "United States", r"\bCNN\b(?! Philippines)", ["cnn.com", "edition.cnn.com"])
m("CNN Philippines", BRD, "Philippines", r"CNN Philippines", ["cnnphilippines.com"])
m("CBS News", BRD, "United States", r"\bCBS\b", ["cbsnews.com"])
m("NBC News", BRD, "United States", r"\bNBC\b", ["nbcnews.com"])
m("ABC News", BRD, "United States", r"ABC News", ["abcnews.go.com"])
m("Fox News", BRD, "United States", r"Fox News", ["foxnews.com"])
m("MSNBC", BRD, "United States", r"\bMSNBC\b", ["msnbc.com"])
m("CNBC", BRD, "United States", r"\bCNBC\b", ["cnbc.com"])
m("NPR", BRD, "United States", r"\bNPR\b|National Public Radio", ["npr.org"])
m("PBS", BRD, "United States", r"\bPBS\b", ["pbs.org"])
m("C-SPAN", BRD, "United States", r"C-SPAN", ["c-span.org"])
m("WNYC", BRD, "United States", r"\bWNYC\b|New York Public Radio|On the Media\b", ["wnycstudios.org", "wnyc.org"])
m("Utah Public Radio", BRD, "United States", r"Utah Public Radio", [])
m("HBO", BRD, "United States", r"\bHBO\b", ["hbo.com"])
m("CBC News", BRD, "", r"\bCBC News\b", ["cbc.ca"])
m("RTÉ", BRD, "", r"\bRTÉ\b", ["rte.ie"])
m("Deutsche Welle", BRD, "Germany", r"Deutsche Welle|\bDW\b(?![-\w])|DW Akademie", ["dw.com", "akademie.dw.de"])
m("Al Jazeera", BRD, "", r"Al Jazeera", ["aljazeera.com"])
m("ABS-CBN", BRD, "Philippines", r"ABS-CBN", ["news.abs-cbn.com", "abs-cbn.com"])
m("Hromadske", BRD, "Ukraine", r"Hromadske", ["hromadske.ua"])
m("Suspilne (UA-PBC)", BRD, "Ukraine", r"UA:PBC|Suspilne|National Public (?:Service )?Broadcaster|national public broadcaster", [])
m("Belsat", BRD, "Belarus", r"Belsat", ["belsat.eu"], moved="Organizations")
m("Euroradio", BRD, "Belarus", r"Euroradio", ["euroradio.fm"], moved="Organizations")
m("Radio Racyja", BRD, "Belarus", r"Radio Racyja|Racyja", [])
m("TV Rain", BRD, "Russia", r"TV Rain|Dozhd", ["tvrain.tv"], moved="Organizations")
m("Meydan TV", BRD, "", r"Meydan TV", ["meydan.tv"])
m("Radio Do FM", BRD, "", r"Radio Do FM", [])
m("Radio Banat FM", BRD, "", r"Radio Banat FM", [])
m("Maya Radio", BRD, "", r"Maya Radio", [])
m("Radio Free Europe-Radio Liberty", BRD, "United States", r"Radio Free Europe|RFE/RL|Radio Liberty|Radio Svoboda|Azattyk|Current Time\b", ["rferl.org"])
m("Voice of America", BRD, "United States", r"Voice of America|\bVOA\b", ["voanews.com"])
m("Radio Free Asia", BRD, "United States", r"Radio Free Asia", ["rfa.org"])
m("U.S. Agency for Global Media", BRD, "United States", r"U\.?S\.? Agency for Global Media|\bUSAGM\b", ["usagm.gov"])
# --- magazines
m("The Atlantic", MAG, "United States", r"The Atlantic\b(?! Council| Forum)", ["theatlantic.com"])
m("The New Yorker", MAG, "United States", r"The New Yorker", ["newyorker.com"])
m("The Economist", MAG, "United Kingdom", r"The Economist\b(?! Intelligence)", ["economist.com"])
m("Time", MAG, "United States", r"\bTIME magazine|\bTime magazine|\bTime Magazine|My Time Magazine", ["time.com"])
m("Forbes", MAG, "United States", r"\bForbes\b", ["forbes.com"])
m("Fortune", MAG, "United States", r"\bFortune(?: magazine| Magazine|/CNN| Global 500)", ["fortune.com"])
m("Wired", MAG, "United States", r"Wired Magazine|\bWIRED\b", ["wired.com", "wired.co.uk"])
m("MIT Technology Review", MAG, "United States", r"MIT Technology Review|Technology Review", ["technologyreview.com"])
m("Scientific American", MAG, "United States", r"Scientific American", ["scientificamerican.com"])
m("Foreign Policy", MAG, "United States", r"Foreign Policy magazine", ["foreignpolicy.com"])
m("Foreign Affairs", MAG, "United States", r"Foreign Affairs magazine", ["foreignaffairs.com"])
m("ChinaFile", MAG, "United States", r"ChinaFile", ["chinafile.com"])
m("China Dialogue", MAG, "", r"China Dialogue|chinadialogue", ["chinadialogue.net"])
m("China Entrepreneur Magazine", MAG, "China", r"China Entrepreneur Magazine", [])
m("Green Companies", MAG, "China", r"Green Companies magazine", [])
m("Green Herald Magazine", MAG, "", r"Green Herald Magazine", [])
m("The Asian Venture Capital Journal", MAG, "", r"Asian Venture Capital Journal", [])
# --- news agencies
m("Reuters", AGY, "United Kingdom", r"\bReuters\b(?! Institute)", ["reuters.com"])
m("Associated Press", AGY, "United States", r"Associated Press|AP News", ["apnews.com"])
m("Agence France-Presse", AGY, "", r"Agence France-Presse|\bAFP\b", ["afp.com", "factcheck.afp.com"])
m("Interfax-Ukraine", AGY, "Ukraine", r"Interfax", ["en.interfax.com.ua"])
# --- regional outlets
m("Rappler", OUT, "Philippines", r"Rappler", ["rappler.com"])
m("Philippine Daily Inquirer", OUT, "Philippines", r"Philippine Daily Inquirer|\bInquirer\b", ["inquirer.net", "newsinfo.inquirer.net"])
m("Malay Mail", OUT, "Malaysia", r"Malay Mail", ["malaymail.com"])
m("The Kathmandu Post", OUT, "Nepal", r"Kathmandu Post", ["kathmandupost.com"])
m("The Times of India", OUT, "India", r"Times of India", ["timesofindia.indiatimes.com"])
m("The Wire (India)", OUT, "India", r"(?<!Century )The Wire\b", ["thewire.in"])
m("The Express Tribune", OUT, "Pakistan", r"Express Tribune", ["tribune.com.pk"])
m("The Phnom Penh Post", OUT, "Cambodia", r"Phnom Penh Post", ["phnompenhpost.com"])
m("Frontier Myanmar", OUT, "Burma", r"Frontier Myanmar|Frontier Media", ["frontiermyanmar.net"])
m("Groundviews", OUT, "Sri Lanka", r"Groundviews", ["groundviews.org"])
m("Animal Político", OUT, "Mexico", r"Animal Pol[ií]tico", ["animalpolitico.com"])
m("Euromaidan Press", OUT, "Ukraine", r"Euro[Mm]aidan Press", ["euromaidanpress.com"])
m("UkraineWorld", OUT, "Ukraine", r"UkraineWorld|ukraine_world|Ukraine World", ["ukraineworld.org"])
m("Detector Media", OUT, "Ukraine", r"Detector Media|Detektor Media", ["detector.media"], moved="Organizations")
m("Texty.org", OUT, "Ukraine", r"Texty", ["texty.org.ua"], moved="Organizations")
m("JAMnews", OUT, "Georgia", r"JAM ?[Nn]ews", ["jam-news.net"])
m("Nasha Niva", OUT, "Belarus", r"Nasha Niva", ["nashaniva.com"], moved="Organizations")
m("Zerkalo", OUT, "Belarus", r"Zerkalo", ["zerkalo.io"], moved="Organizations")
m("CityDog.by", OUT, "Belarus", r"CityDog", ["citydog.by"])
m("Rehiyanalnaja Hazeta", OUT, "Belarus", r"Rehiyanalnaja Hazeta", [])
m("Meduza", OUT, "Russia", r"Meduza", ["meduza.io"], moved="Organizations")
m("Novaya Gazeta", OUT, "Russia", r"Novaya Gazeta", ["novayagazeta.ru"])
m("The Insider", OUT, "Russia", r"The Insider\b(?= \(|,|\.| \w+ investigat)", ["theins.ru"])
m("The Moscow Times", OUT, "Russia", r"Moscow Times", ["themoscowtimes.com"])
m("SINA", COMP, "China", r"\bSINA\b|\bSina\b", ["sina.com", "sina.com.cn"])
# --- state-affiliated media
m("RT", STATE, "Russia", r"\bRT\b(?!-| @)|Russia Today", ["rt.com"], moved="Organizations")
m("Sputnik", STATE, "Russia", r"\bSputnik\b", ["sputniknews.com"])
m("TASS", STATE, "Russia", r"\bTASS\b", ["tass.com"])
m("Channel One Russia", STATE, "Russia", r"Channel One", ["1tv.ru"])
m("Global Times", STATE, "China", r"Global Times", ["globaltimes.cn"])
m("China Daily", STATE, "China", r"China Daily", ["chinadaily.com.cn"])
m("People's Daily", STATE, "China", r"People[’']s Daily", ["people.com.cn"])
m("CGTN", STATE, "China", r"\bCGTN\b|China Global Television", ["news.cgtn.com", "cgtn.com"])
m("Xinhua", STATE, "China", r"Xinhua", ["xinhuanet.com"])
m("China.org.cn", STATE, "China", None, ["china.org.cn"])
m("Economic Daily", STATE, "China", r"Economic Daily", [])
m("Press TV", STATE, "Iran", r"Press TV", ["presstv.ir"])
m("Islamic Republic News Agency", STATE, "Iran", r"Islamic Republic News|\bIRNA\b", ["irna.ir"])
m("ABNA News", STATE, "Iran", r"ABNA", ["abna24.com"])
m("teleSUR", STATE, "Venezuela", r"tele[Ss]ur|TeleSUR", ["telesurtv.net", "telesurenglish.net"])
m("Daily Sabah", STATE, "Turkey", r"Daily Sabah", ["dailysabah.com"])
m("Afrique Média", STATE, "", r"Afrique M[ée]dia", [])
m("Middle East Monitor", OUT, "United Kingdom", r"Middle East Monitor", ["middleeastmonitor.com"])
m("Afghan Voice Agency", AGY, "Afghanistan", r"Afghan Voice", [])
m("Yemen Press", OUT, "", r"Yemen Press", [])
m("StarTimes", COMP, "China", r"StarTimes", [])
# --- partisan and fringe sites
m("The Gateway Pundit", FRINGE, "United States", r"Gateway Pundit", ["thegatewaypundit.com"])
m("National File", FRINGE, "United States", r"National File", ["nationalfile.com"])
m("The Federalist", FRINGE, "United States", r"The Federalist\b(?! Society| Papers)", ["thefederalist.com"])
m("The New American", FRINGE, "United States", r"The New American\b", ["thenewamerican.com"])
m("En-Volve", FRINGE, "United States", r"[Ee]n-[Vv]olve", ["en-volve.com"])
m("The Epoch Times", FRINGE, "United States", r"Epoch Times", ["theepochtimes.com"])
m("Vision Times", FRINGE, "United States", r"Vision Times", ["visiontimes.com"])
m("Infowars", FRINGE, "United States", r"Infowars|NewsWars", ["newswars.com", "infowars.com"])
m("Zero Hedge", FRINGE, "United States", r"Zero ?Hedge", ["zerohedge.com"])
m("American Thinker", FRINGE, "United States", r"American Thinker", ["americanthinker.com"])
m("The American Conservative", FRINGE, "United States", r"The American Conservative", ["theamericanconservative.com"])
m("The Unz Review", FRINGE, "United States", r"Unz Review", ["unz.com"])
m("The BRAD BLOG", FRINGE, "United States", r"Brad ?Blog|BRAD BLOG", ["bradblog.com"])
m("Just the News", FRINGE, "United States", r"Just the News", ["justthenews.com"])
m("1819 News", FRINGE, "United States", r"1819 News", ["1819news.com"])
m("Geller Report", FRINGE, "United States", r"Geller Report", ["gellerreport.com"])
m("Capstone Report", FRINGE, "United States", r"Capstone Report", ["capstonereport.com"])
m("Virginia Scope", FRINGE, "United States", r"Virginia Scope", ["virginiascope.com"])
m("The American Independent", FRINGE, "United States", r"American Independent", ["americanindependent.com"])
m("Political Moonshine", FRINGE, "United States", r"Political Moonshine", ["politicalmoonshine.com"])
m("Political Knocks", FRINGE, "United States", r"Political Knocks", ["politicalknocks.com"])
m("Principia Scientific International", FRINGE, "", r"Principia Scientific", ["principia-scientific.com"])
m("21st Century Wire", FRINGE, "", r"21st Century Wire", ["21stcenturywire.com"])
m("Hal Turner Radio Show", FRINGE, "United States", r"Hal Turner", ["halturnerradioshow.com"])
m("Liberty Talk FM", FRINGE, "United States", r"Liberty ?Talk", ["libertytalk.fm"])
m("Hoosier News Network", FRINGE, "United States", r"Hoosier News", ["medium.com/@hoosiernewsnetwork"])
m("John B. Wells", PERS, "United States", r"John B\.? Wells", ["johnbwellsnews.com"], role="Radio host; cited through his show's website.")
m("Paul Craig Roberts", PERS, "United States", r"Paul Craig Roberts", ["paulcraigroberts.org"], role="Columnist; cited through his website.")
m("Viva & Barnes", FRINGE, "United States", r"Viva ?& ?Barnes|vivabarneslaw", ["vivabarneslaw.locals.com"])
# --- fact-checkers
m("Africa Check", FACT, "", r"Africa Check", ["africacheck.org"])
m("Snopes", FACT, "United States", r"Snopes", ["snopes.com"])
m("FactCheck.ge", FACT, "Georgia", r"FactCheck\.ge|Factcheck Georgia", ["factcheck.ge"])
m("MAFINDO", FACT, "Indonesia", r"MAFINDO|Masyarakat Anti Fitnah", [])
m("Nepal Fact Check", FACT, "Nepal", r"Nepal Fact Check", [])
m("South Asia Fact Check", FACT, "", r"South Asia Fact Check", [])
m("Vera Files", FACT, "Philippines", r"VERA Files|Vera Files", ["verafiles.org"], moved="Organizations")
m("StopFake", FACT, "Ukraine", r"StopFake", ["stopfake.org"], moved="Organizations")
m("VoxCheck", FACT, "Ukraine", r"VoxCheck|Vox ?Ukraine", ["voxukraine.org"], moved="Organizations")
m("International Fact-Checking Network", FACT, "United States", r"International Fact-Checking Network|\bIFCN\b", [], moved="Organizations")
# --- journalism organizations
m("International Center for Journalists", JORG, "United States", r"International (?:Center|Centre|Committee) for Jou?r?nalists|\bICFJ\b", ["icfj.org"])
m("Committee to Protect Journalists", JORG, "United States", r"Committee to Protect Journalists|\bCPJ\b", ["cpj.org"])
m("Reporters Without Borders", JORG, "", r"Reporters [Ww]ithout Borders|Reporters sans frontières|\bRSF\b", ["rsf.org"])
m("International Press Institute", JORG, "", r"International Press Institute|\bIPI\b", ["ipi.media"])
m("Poynter Institute", JORG, "United States", r"Poynter", ["poynter.org"])
m("First Draft", JORG, "", r"First ?Draft(?: News)?", ["firstdraftnews.org", "firstdraftnews.com"])
m("OCCRP", JORG, "", r"\bOCCRP\b|Organized Crime and Corruption Reporting Project|Regional Investigative Journalism Network", ["occrp.org", "cdn.occrp.org"], moved="Organizations")
m("Journalism Development Network", JORG, "", r"Journalism Development Network", [])
m("European Journalism Centre", JORG, "Netherlands", r"European Journalism Cent(?:re|er)", ["ejc.net"], moved="Organizations")
m("Free Press Unlimited", JORG, "Netherlands", r"Free Press Unlimited", ["freepressunlimited.org"])
m("International Media Support", JORG, "", r"International Media Support", ["mediasupport.org"])
m("Global Forum for Media Development", JORG, "", r"Global Forum for Media Development|\bGFMD\b", ["gfmd.info"])
m("WAN-IFRA", JORG, "", r"WAN-IFRA|World Association of News Publishers", ["wan-ifra.org", "blog.wan-ifra.org"])
m("Digital Content Next", JORG, "United States", r"Digital Content Next", ["digitalcontentnext.org"])
m("Media Matters for America", JORG, "United States", r"Media Matters", ["mediamatters.org"])
m("Pop-Up Newsroom", JORG, "", r"Pop-Up Newsroom", [])
m("Press Club Belarus", JORG, "Belarus", r"Press Club (?:Belarus|BY)", ["press-club.pro"], moved="Organizations")
m("Institute of Mass Information", JORG, "Ukraine", r"Institute of Mass Information|\bIMI\b", ["imi.org.ua"], moved="Organizations")
m("Media Institute of the Caribbean", JORG, "", r"Media Institute of the Caribbean|Caribbean Investigative Journalism|\bMIC\b(?= )", [], moved="Organizations")
m("Media Institute of Southern Africa", JORG, "Zambia", r"MISA[- ]Zambia|Media Institute of Southern Africa", [])
m("Bloggers of Zambia", JORG, "Zambia", r"Bloggers ?of Zambia", [])
m("Federation of Nepali Journalists", JORG, "Nepal", r"Federation of Nepali Journalists", [])
m("Press Council of Nepal", JORG, "Nepal", r"Press Council of Nepal", [])
m("Center for the Development of Modern Journalism", JORG, "", r"Center for the Development of Modern Journalism", [])
m("Media Development Centre Skopje", JORG, "North Macedonia", r"Media Development Cent(?:re|er) Skopje", [])
# --- media companies
m("News Corporation", COMP, "United States", r"News Corp(?:oration)?\b", [])
m("WarnerMedia", COMP, "United States", r"Warner ?Media", [])
m("Fairfax Media", COMP, "", r"Fairfax Media", [])
m("Huayi Brothers Media", COMP, "China", r"Huayi Brothers", [])
# --- journalists
m("Alan Rusbridger", JOUR, "United Kingdom", r"Rusbridger", [], role="Former editor of the Guardian and chair of the Reuters Institute for the Study of Journalism.")
m("Emily Bell", JOUR, "United States", r"Emily Bell", [], role="Director of the Tow Center for Digital Journalism at Columbia University and a Guardian columnist.")
m("Rana Ayyub", JOUR, "India", r"Rana Ayyub|\bAyyub\b", [], role="Indian journalist targeted with fake images and tweets (cited in the Disinformation Primer).")
m("Dmitry Muratov", JOUR, "Russia", r"Muratov", [], role="Nobel Peace Prize-winning Russian journalist (editor of Novaya Gazeta).")
m("Nima Elbagir", JOUR, "United States", r"Nima Elbagir", [], role="CNN journalist.")
m("Hermela Aregawi", JOUR, "", r"Hermela", [], role="Former Al Jazeera and CBS journalist; led the #NoMore campaign.")
m("Kanak Mani Dixit", JOUR, "Nepal", r"Kanak Mani Dixit", [], role="Nepali journalist.")
m("Rudra Pangeni", JOUR, "Nepal", r"Rudra Pangeni", [], role="Nepali journalist.")
m("Roman Tsymbalyuk", JOUR, "Ukraine", r"Tsymbalyuk", [], role="Ukrainian journalist, the last accredited in Russia; ran an OTI-supported series.")
m("Issie Lapowsky", JOUR, "United States", r"Issie L[au]powsky", [], role="Reporter at Protocol.")
m("Eliot Higgins", JOUR, "United Kingdom", r"Eliot Higgins", [], role="Founder of Bellingcat.")
m("Christiane Amanpour", JOUR, "", r"Amanpour", [], role="Journalist; gave the TED talk 'How to Seek Truth in the Era of Fake News'.")
m("Anne Applebaum", JOUR, "United States", r"Applebaum", [], role="Journalist and author; writes for The Atlantic.")
m("Volodymyr Yermolenko", JOUR, "Ukraine", r"Yermolenko", [], role="Ukrainian philosopher, analyst and journalist; chief editor at UkraineWorld.", moved="People")
m("Kiran Maharaj", JOUR, "Trinidad and Tobago", r"Kiran Maharaj|Kiran Maharqj", [], role="President and co-founder of the Media Institute of the Caribbean.", moved="People")
m("Jahor Martynovich", JOUR, "Belarus", r"Martynovich", [], role="Former chief editor of Nasha Niva; imprisoned in Belarus and released in August 2023.")
m("Nastassia Rouda", JOUR, "Belarus", r"Nastassia Rouda|\bRouda\b", [], role="Director of Nasha Niva; formerly its reporter, editor and deputy chief editor.")
m("Aliaksandra Pushkina", JOUR, "Belarus", r"Pushkina", [], role="Director of Zerkalo.")
m("Natalia Belikova", JOUR, "Belarus", r"Belikova", [], role="Head of International Cooperation, Press Club Belarus.")
m("Yasia Karalevich-Kartel", JOUR, "Belarus", r"Karalevich", [], role="Journalist, editor and media manager; former co-editor-in-chief of CityDog.by; Internews media adviser.")
m("Maggie Cheng", JOUR, "China", r"Maggie Cheng|Maggie Chen\b", [], role="Former journalist, editor and producer; Secretary-General of the China Entrepreneur Club and executive publisher of Green Companies magazine.")
m("Liu Donghua", JOUR, "China", r"Liu Donghua", [], role="Former president of China Entrepreneur Magazine and the Economic Daily Press; founder of the China Entrepreneur Club.")
m("Ai Feng", JOUR, "China", r"\bAi Feng\b", [], role="Described as a 'senior journalist' and 'academic journalist'; vice chairman of the China Top Brand Strategy Promotion Committee.")
# --- commentators and media personalities
m("Glenn Beck", PERS, "United States", r"Glenn Beck", [], role="Radio and TV host; his program is the source of report 002-181220.")
m("Jack Posobiec", PERS, "United States", r"Posobiec", [], role="Conservative commentator.")
m("Anatoly Shariy", PERS, "Ukraine", r"Shariy", [], role="Pro-Kremlin blogger in Ukraine with about 1 million views per YouTube video.")
m("Jonathan Pie", PERS, "United Kingdom", r"Jonathan Pie", [], role="Satirical fictional news reporter (played by comedian Tom Walker).")

NOTES_DIRS = ["People", "Organizations", "Countries", "Topics", "Universities", "Maps", "Reports", "Media"]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def compile_ent(e):
    parts = []
    if e["pat"]:
        parts.append(f"(?:{e['pat']})")
    for d in e["dom"]:
        parts.append(r"(?<![@\w.-])(?:https?://)?(?:[\w-]+\.)*" + re.escape(d) + r"(?![\w-])")
    e["rx"] = re.compile("|".join(parts))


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
    return f"*…{s}…*"


def fm_get(t, key):
    mm = re.search(rf"^{key}: (.*)$", t, re.M)
    return json.loads(mm.group(1)) if mm else None


def doc_date(t):
    d = fm_get(t, "date") or ""
    return d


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


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    for e in ENT:
        assert not re.search(r'[\\/:*?"<>|]', e["name"]), f"not a valid file name: {e['name']}"
        compile_ent(e)
    sources = []
    for kind, folder in (("Documents", "Documents"), ("Maps", "Maps"), ("Reports", "Reports")):
        for f in sorted(os.listdir(os.path.join(VAULT, folder))):
            if f.endswith(".md"):
                p = os.path.join(VAULT, folder, f)
                t = open(p, encoding="utf-8").read()
                sources.append(dict(kind=kind, name=f[:-3], path=p, text=scan_region(p, kind), date=doc_date(t),
                                    dtype=fm_get(t, "doc_type") or fm_get(t, "report_type") or ("Mind map" if kind == "Maps" else "")))
    hits = {e["name"]: [] for e in ENT}
    for s in sources:
        for e in ENT:
            ms = list(e["rx"].finditer(s["text"]))
            if ms:
                hits[e["name"]].append((s, len(ms), snippet(s["text"], ms[0])))
    if DRY:
        for e in ENT:
            h = hits[e["name"]]
            print(f"{len(h):3d} files  {e['name']}  [{e['kind']}]")
            for s, n, sn in h[:2]:
                print(f"        {s['kind'][:3]} {s['name'][:50]} ({n}) {sn[:230]}")
        print("zero-hit:", [e["name"] for e in ENT if not hits[e["name"]]])
        return
    write_all(sources, hits)


def remove_media_additions(t):
    t = re.sub(r"(?m)^media: .*\n", "", t)
    t = re.sub(r"\n## (?:Media|Media based here)\n.*?(?=\n## |\Z)", "", t, flags=re.S)
    return t.rstrip() + "\n"


def write_all(sources, hits):
    os.makedirs(MDIR, exist_ok=True)
    # entities that now live in Social Media/ (moved there by add_social.py) are left alone
    active = [e for e in ENT if hits[e["name"]] and not os.path.exists(os.path.join(VAULT, "Social Media", e["name"] + ".md"))]
    names = {e["name"] for e in active}
    # move existing notes (one time) and retarget their link aliases across the vault
    for e in active:
        if e["moved"] and os.path.exists(os.path.join(VAULT, e["moved"], e["name"] + ".md")):
            shutil.move(os.path.join(VAULT, e["moved"], e["name"] + ".md"), os.path.join(MDIR, e["name"] + ".md"))
            old = "🔵" if e["moved"] == "Organizations" else "🔴"
            for root, _, files in os.walk(VAULT):
                if ".obsidian" in root or "_Sources" in root:
                    continue
                for f in files:
                    if f.endswith(".md"):
                        p = os.path.join(root, f)
                        t = open(p, encoding="utf-8").read()
                        t2 = t.replace(f"|{old} {e['name']}]]", f"|{E} {e['name']}]]")
                        if t2 != t:
                            open(p, "w", encoding="utf-8", newline="\n").write(t2)
    # stale generated media notes
    for f in os.listdir(MDIR):
        n = f[:-3]
        t = open(os.path.join(MDIR, f), encoding="utf-8").read()
        if n not in names and "generated_by: \"add_media\"" in t:
            os.remove(os.path.join(MDIR, f))
    # entity notes
    for e in active:
        write_entity(e, hits[e["name"]])
    # documents, maps, reports
    by_src = {}
    for e in active:
        for s, n, sn in hits[e["name"]]:
            by_src.setdefault(s["path"], []).append(e)
    for s in sources:
        t = remove_media_additions(open(s["path"], encoding="utf-8").read())
        ents = sorted(by_src.get(s["path"], []), key=lambda e: e["name"].lower())
        if ents:
            fm_end = t.index("\n---\n", 4)
            line = "media: " + json.dumps([f"[[{e['name']}]]" for e in ents], ensure_ascii=False)
            t = t[:fm_end] + "\n" + line + t[fm_end:]
            links = ", ".join(f"[[{e['name']}|{E} {e['name']}]]" for e in ents)
            anchors = ["\n## Original document", "\n## Map outline", "\n## Extracted text", "\n## Spreadsheet contents", "\n## Video"]
            pos = min([t.find(a) for a in anchors if t.find(a) >= 0] or [len(t)])
            t = t[:pos].rstrip("\n") + "\n\n## Media\n" + links + "\n\n" + t[pos:].lstrip("\n")
        open(s["path"], "w", encoding="utf-8", newline="\n").write(t)
    # countries
    by_country = {}
    for e in active:
        if e["country"]:
            by_country.setdefault(e["country"], []).append(e["name"])
    for f in os.listdir(os.path.join(VAULT, "Countries")):
        p = os.path.join(VAULT, "Countries", f)
        t = remove_media_additions(open(p, encoding="utf-8").read())
        ns = sorted(by_country.get(f[:-3], []), key=str.lower)
        if ns:
            t = t.rstrip() + "\n\n## Media based here\n" + ", ".join(f"[[{n}|{E} {n}]]" for n in ns) + "\n"
        open(p, "w", encoding="utf-8", newline="\n").write(t)
    summary = {k: sorted(e["name"] for e in active if e["kind"] == k) for k in KIND_ORDER}
    counts = {e["name"]: sum(1 for s, _, _ in hits[e["name"]] if s["kind"] == "Documents") for e in active}
    print(json.dumps({"total": len(active), "by_kind": {k: len(v) for k, v in summary.items()},
                      "doc_counts": counts, "summary": summary}, ensure_ascii=False))


def write_entity(e, h):
    path = os.path.join(MDIR, e["name"] + ".md")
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
    lead = f"{e['kind']}" + (f", {c}" if c else "") + f". Referenced in {refs}."
    if e["role"]:
        lead += f" {e['role']}"
    fm = {"cssclasses": ["type-media"], "type": "media", "media_kind": e["kind"], "country": c,
          "document_count": len(docs), "map_count": len(maps), "report_count": len(reps),
          "documents": [f"[[{x[0]['name']}]]" for x in docs], "mind_maps": [f"[[{x[0]['name']}]]" for x in maps],
          "reports": [f"[[{x[0]['name']}]]" for x in reps], "domains": e["dom"],
          "tags": ["media", "media/" + slug(e["kind"])], "generated_by": "add_media", "compiled": COMPILED}
    gen = [f"| Field | Value |", "|---|---|", f"| Kind | {e['kind']} |", f"| Country | {clink} |"]
    if e["role"]:
        gen.append(f"| Role (from the collection) | {e['role'].replace('|', '/')} |")
    if e["dom"]:
        gen.append(f"| Web domains matched | {', '.join('`' + d + '`' for d in e['dom'])} |")
    gen += [f"| Documents | {len(docs)} |", f"| Mind maps | {len(maps)} |", f"| Reports | {len(reps)} |"]
    sec = ["", "## References in the collection", "Each entry shows the number of matches and the first matching passage. Matches include web links to the outlet's site.", ""]
    for label, group, emo in (("Documents", docs, "🟠"), ("Mind maps", maps, "⚪"), ("Reports", reps, "📑")):
        if not group:
            continue
        sec += [f"### {label}", ""]
        for s, n, sn in group:
            d = disp_date(s["date"]) + " · " if label != "Mind maps" else ""
            sec.append(f"- {d}[[{s['name']}|{emo} {s['name']}]] — {n} match{'es' if n > 1 else ''}")
            sec.append(f"    - {sn}")
        sec.append("")
    fm_lines = [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fm.items()]
    if e["moved"] and os.path.exists(path) and "generated_by" not in open(path, encoding="utf-8").read().split("\n---", 1)[0]:
        # moved note: keep its original content, restyle it, add the references section
        t = open(path, encoding="utf-8").read()
        mm = re.match(r"---\n(.*?)\n---\n", t, re.S)
        body = t[mm.end():]
        old = dict(l.split(": ", 1) for l in mm.group(1).split("\n") if ": " in l)
        fm["moved_from"] = e["moved"]
        keep = {k: v for k, v in old.items() if k not in fm and k not in ("cssclasses", "type", "category", "tags") and v != '""'}
        tags = [x for x in json.loads(old.get("tags", "[]")) if x not in ("organization", "person", "other")]
        fm["tags"] = fm["tags"] + [x for x in tags if not x.startswith("media")]
        fm_lines = [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fm.items()] + [f"{k}: {v}" for k, v in keep.items()]
        body = re.sub(r"^# [🔵🔴] ", f"# {E} ", body, count=1, flags=re.M)
        body = re.sub(r"(?m)^> .*$", lambda x: "> " + lead, body, count=1)
        body = re.sub(r"\n## References in the collection\n.*?(?=\n## |\Z)", "", body, flags=re.S).rstrip() + "\n"
        body = re.sub(r"\n\| Field \| Value \|\n\|---\|---\|\n(?:\|.*\|\n)*", "\n", body, count=1)
        body = re.sub(r"(^# .*\n\n> .*\n)", lambda x: x.group(1) + "\n" + "\n".join(gen) + "\n", body, count=1, flags=re.M)
        body = re.sub(r"\n{3,}", "\n\n", body)
        out = "---\n" + "\n".join(fm_lines) + "\n---\n" + body.rstrip() + "\n" + "\n".join(sec)
        out = out.replace("generated_by: \"add_media\"\n", "")
    else:
        out = "---\n" + "\n".join(fm_lines) + "\n---\n\n" + f"# {E} {e['name']}\n\n> {lead}\n\n" + "\n".join(gen) + "\n" + "\n".join(sec)
    open(path, "w", encoding="utf-8", newline="\n").write(out.rstrip() + "\n")


if __name__ == "__main__":
    main()
