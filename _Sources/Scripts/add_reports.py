"""Add the PDFs in Reports/ to the vault.

Creates one 📑 note per report in Reports/, then ties each report to existing
vault notes (reports property, #reports/<slug> tag, "Reports" section), creates
university notes for universities only these reports mention, and updates the
two related map notes. Safe to re-run: earlier report additions are removed
first. Needs pdftotext (Poppler) on PATH.

Usage: python -I add_reports.py <vault folder>
"""
import json, os, re, subprocess, sys

VAULT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", ".."))
RDIR = os.path.join(VAULT, "Reports")
COMPILED = "2026-11-28"
EMOJI = {"People": "🔴", "Organizations": "🔵", "Countries": "🟢", "Topics": "🟣", "Universities": "🎓", "Maps": "⚪", "Reports": "📑"}


def pdftext(pdf, layout):
    args = ["pdftotext", "-enc", "UTF-8"] + (["-layout"] if layout else []) + [pdf, "-"]
    out = subprocess.run(args, capture_output=True).stdout.decode("utf-8", "replace")
    pages = out.split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    return pages


def link(name, folder, alias=None):
    return f"[[{name}|{EMOJI[folder]} {alias or name}]]"


def find_note(name):
    for folder in ["People", "Organizations", "Countries", "Topics", "Universities", "Maps"]:
        p = os.path.join(VAULT, folder, name + ".md")
        if os.path.exists(p):
            return folder, p
    raise SystemExit(f"No vault note named {name!r}")


def topic_alias(name):
    p = os.path.join(VAULT, "Topics", name + ".md")
    m = re.search(r"^# 🟣 (.+)$", open(p, encoding="utf-8").read(), re.M)
    return m.group(1) if m else name


# ---------------------------------------------------------------------------
# Email screenshot attached to reports 001-301220 and 291220 (page 3 of each).
# Windows OCR could not read it, so it was transcribed by hand.
EMAIL_2011 = """From: Devon Archer [redacted in original]
Subject: Re: China Entrepreneurs Club
Date: November 5, 2011 at 10:42 PM
To: Gary Fears [redacted in original], Bevan Cooney [redacted in original], Mohamed Khashoggi [redacted in original]

MK,
Please find the Private Placement Overview attached as well as the NI 43101 TSX sanctioned geological study on the PGR reserve in the Holbrook Basin. The overview outlines the business case and the terms of the current private placement. Takeaways are we found a gross resource of 718 tons and 82mm tons of finished potash. Finished potash trades at roughly $500 / ton today and is expected to average $1500 / ton by 2020. The reserve speaks for a 50 - 60 year mine life. Please let me know if you have any questions.
All the Best,
Devon

On 11/5/11 3:33 PM, "Gary Fears" <[redacted in original]> wrote:

Devon reach out to MK-- this is perfect for u to attend and get guys for the potash deal. Send him the recap. I also need to spk w u and Hunter Monday. Tks G
-----Original Message-----
From: Mohamed Khashoggi
To: Gary Fears
Subject: Fwd: China Entrepreneurs Club
Sent: Oct 19, 2011 2:08 PM

G,
This could be a good opportunity for Patty to have potentially outstanding new clients. I know it is political season and people are hesitant but a group like this does not come along everyday. A tour of the white house and a meeting with a member of the chief of staff's office and John Kerry would be great. I will let you think about it. If we can set up meetings even with Rominy or non elected officials might be easier. ( Not sure if one has to be registered to to this).
Their mandate is to let the U.S know that the Chinese "private sector" is ready and willing to invest in America. I think it is a soft diplomacy play that could be very effective. Please read everything carefully and let me know your thoughts.
I would be with them all the time and we would have good access to them for any deal in the future.
The China Entrepreneurs Club will be in New York on the week of the 7th of November for meetings with American Captains of industry which will culminate with a Summit on the 9th at the New York University Club at which the Chairman and CEO of The Coca Cola club will be the keynote speaker from the American side.
The following week they will be in D.C for meetings with political figures to state their mandate as an NGO

About China Entrepreneur Club

Established in 2006, China Entrepreneur Club (CEC) is a non-profit organization consisted of a group of the most influential business leaders in China.
CEC's current membership includes 50 pre-eminent figures such as: Liu Chuanzhi, Chairman of the CEC, Legend Holdings and Lenovo Group; Wu Jinglian, Zhang Weiying, and Zhou Qiren, China's esteemed economists; Wu Jianmin, respected diplomat; Long Yongtu, representative of China's globalization; Wang Shi (Vanke); Ma Weihua (China Merchants Bank); Jack Ma (Alibaba Group); Guo Guangchang (Fosun Group); Wang Jianlin, (Wanda Group); Niu Gensheng (LAONIU Foundation); Li Shufu (Geely); Li Dongsheng (TCL Corporation); Feng Lun (Vantone) and etc.
CEC members are outstanding and highly-regarded Chinese entrepreneurs who have enjoyed commercial success by abiding the laws of market economy. They are leaders of their respective fields who have set examples for green transformation and application of new business models, and they [screenshot cut off here]"""

EMAIL_SUMMARY = """The screenshot on page 3 is a 2011 email thread, read from the bottom up:

- **19 Oct 2011**: Mohamed Khashoggi forwards CEC details to Gary Fears. He suggests a White House tour, a meeting with "a member of the chief of staff's office and John Kerry", or meetings with "Rominy" or non-elected officials. He says the CEC will be in New York the week of 7 Nov 2011, with a summit on 9 Nov, and in Washington the following week. He lists CEC members.
- **5 Nov 2011, 3:33 PM**: Fears tells Devon Archer to "reach out to MK" about the potash deal and adds "I also need to spk w u and Hunter Monday."
- **5 Nov 2011, 10:42 PM**: Archer sends a private placement overview and a geological study of a potash reserve in the Holbrook Basin to Fears, Bevan Cooney and Khashoggi."""

R = {}  # key -> report dict


def report(key, **kw):
    kw["key"] = key
    R[key] = kw


report("indiana",
    pdf="001-010121 - T-REP - US GOV OF INDIANA - DONATIONS FROM CCP - CHINA TRIP.pdf",
    title="T-REP 001-010121 - Indiana Governor, CCP-Tied Donations and China Trip",
    slug="indiana-governor", date="2021-01-01", date_disp="1 Jan 2021",
    rtype="Threat report (T-REP)", issuer="[REDACTED] Intelligence Collection Management", number="001-010121", marking="FOUO//LIMDIS",
    summary="Threat report claiming that Indiana Governor Eric Holcomb (spelled 'Holcumb') received about US$5 million from a group with ties to the Chinese Communist Party, was rated 'friendly' to CCP goals by a Beijing think tank, and made a two-week trade trip to China in September 2019.",
    body="""## Key points
- Claims the Inter-Parliamentary Alliance on China (IPAC), which it calls "a political PAC with known ties to CHICOM", gave an estimated US$5 million to Holcomb's campaign "as early as 2 October 2020".
- Says a June 2019 report by D&C Think, a Beijing group it ties to the CCP's United Front Work Department, called Holcomb "friendly towards the (CCP) Party's goals". The think-tank report's title is given as "Panoramic View of US Attitude Towards China – Governors".
- Says Holcomb went to China on a two-week trade mission in September 2019 and visited the China operations of two Indiana companies, Eli Lilly and Company and Zimmer Biomet.
- Cites Secretary of State Mike Pompeo's 8 February 2020 speech to the National Governors Association Winter Meeting, which it quotes as saying China viewed 17 of 50 governors as friendly to the CCP.

## Named in the report
- **People:** Eric Holcomb (as "Holcumb"), Mike Pompeo
- **Organizations:** Inter-Parliamentary Alliance on China (IPAC), D&C Think, United Front Work Department, Eli Lilly and Company, Zimmer Biomet, National Governors Association

## Sources cited (Errata)
- Donations: medium.com/@hoosiernewsnetwork (Hoosier News Network post), FEC committee C00647149, Indiana campaign finance committee 6872
- Think-tank rating: libertytalk.fm
- China trip: tribstar.com (Tribune-Star)

## Notes on the claims
*Added when this note was compiled, from public records. Not part of the original report.*
- The governor's name is Eric Holcomb.
- IPAC is an international, cross-party alliance of legislators, formed in June 2020, that presses for a tougher line on the PRC government. It is not a US political action committee. The report links an FEC page and an Indiana campaign-finance page but does not quote a filing that shows a donation from IPAC.
- Pompeo's February 2020 speech to the National Governors Association did cite a Chinese think-tank report that graded US governors on their attitude to China.""",
    people=[], orgs=["State Department"], countries=["China", "United States"], topics=["Foreign Malign Influence"],
    maps=[], related=[], passing=[], layout=True)

report("powergrid",
    pdf="001-221220 - T-REP - CHICOM COMPANIES MONOPOLY OVER US POWER GRID EQUIPMENT.pdf",
    title="T-REP 001-221220 - Chinese Companies and US Power Grid Equipment",
    slug="power-grid", date="2020-12-22", date_disp="22 Dec 2020",
    rtype="Threat report (T-REP)", issuer="[REDACTED] Intelligence Collection Management", number="001-221220", marking="FOUO//LIMDIS",
    summary="One-page threat report asserting that China has at least 28 power transformer and grid-equipment manufacturers against 8 in the US, that the US firms depend on supply chains in China and Taiwan, and that China therefore has a 'virtual monopoly' over critical US grid components.",
    body="""## Key points
- Cites a "[REDACTED] Intelligence estimate" that China has "no less than twenty-eight" power transformer and equipment manufacturers, against eight US-based companies.
- Says all eight US companies rely on offshore manufacturing, mainly in China and Taiwan. Products are assembled in the US but "manufacturing capability is virtually nonexistent on US soil".
- Assesses this as "a critical vulnerability and threat to the national interests of the United States".

## Sources cited (Errata)
- Two listing pages from companiess.com, an online company directory: Chinese power transformer makers and US power transformer makers.

## Notes on the claims
*Added when this note was compiled. Not part of the original report.*
- The only sources cited are the two directory pages. The report gives no market-share, import or production figures for the "monopoly" claim.""",
    people=[], orgs=[], countries=["China", "United States"], topics=[],
    maps=[], related=[], passing=["Taiwan (no vault note)"], layout=True)

report("bidencec",
    pdf="001-301220 - T-REP - BIDEN FAMILY - CHINA ENTREPRENEUR CLUB TIES.pdf",
    title="T-REP 001-301220 - Biden Family and China Entrepreneur Club Ties",
    slug="biden-cec", date="2020-12-30", date_disp="30 Dec 2020",
    rtype="Threat report (T-REP)", issuer="[REDACTED] Intelligence Collection Management", number="001-301220", marking="FOUO//LIMDIS",
    summary="Threat report asserting that Hunter Biden, through Devon Archer, arranged White House access for up to 30 China Entrepreneur Club (CEC) members around 14 Nov 2011, and that the CEC's CCP ties make this a threat to national security. It attaches a 2011 email thread about the CEC's US visit.",
    body="""## Key points
- Says that on or about 14 November 2011, Hunter Biden, "through Devin Archer", arranged "direct physical access" for as many as 30 CEC members. It calls the CEC "a known CCP-affiliated Chinese group" and refers to report 001-291220 ([[Report 291220 - China Entrepreneur Club|📑 Report 291220]]).
- Says open sources call the CEC "a second foreign ministry" for the PRC/CCP.
- Names Jeffrey Li, chairman and CEO of GL Capital Group, as a CEC member and says his father is Li Ruihuan of the Politburo Standing Committee.
- Says CEC Secretary-General "Maggie Chen" wrote in a biography that she met Vice President Biden at the time.
- States there is "no reasonable doubt" that Hunter and Joe Biden knew of the CEC's CCP connections.
- Cites "the SILVER LAKE map" ([[SILVER LAKE Outline (Solar Winds Map Export)|📑 SILVER LAKE Outline]]) as showing CEC "infiltration" of US business and investment.
- Concludes that CEC access to a Biden administration "presents a clear and present danger to the national security of the USA".

## Attached email
""" + EMAIL_SUMMARY + """

The full transcription is under page 3 in the extracted text below.

## Named in the report
- **People:** Hunter Biden, Joe Biden, Devon Archer (as "Devin Archer"), Jeffrey Li, Li Ruihuan, Maggie Cheng (as "Maggie Chen"). In the attached email: Gary Fears, Bevan Cooney, Mohamed Khashoggi, John Kerry, "Rominy" (Mitt Romney), and the CEC members it lists.
- **Organizations:** China Entrepreneur Club (CEC), GL Capital Group, Politburo Standing Committee, Silver Lake

## Sources cited (Errata)
- thenewamerican.com: "Biden transition co-chair hosted Chinese reds in meeting arranged by Hunter Biden's pals"
- en-volve.com (17 Oct 2020): "New Biden emails reveal communist Chinese using Hunter Biden to access White House"
- CEC press release on PR Newswire: "An influential and successful trip by China Entrepreneur Club to US"

## Notes on the claims
*Added when this note was compiled. Not part of the original report.*
- "Devin Archer" is Devon Archer, the sender of the attached email. "Maggie Chen" is Maggie Cheng. Her biography in the [[China Entrepreneur Club Member Brochure|📑 CEC brochure]] (p. 53) does list a meeting with Vice President Joe Biden among those of the CEC's 2011 US mission.
- The attached email is about arranging meetings for the CEC and about a potash investment. It mentions "Hunter" once. It does not mention Joe Biden or say that Hunter Biden arranged a meeting.
- This report dates the meeting to about 14 Nov 2011. Report 291220 dates an introduction through Jeffrey Zients to 5 Nov 2011. The email puts the CEC in Washington the week after 7 Nov.
- Li Ruihuan sat on the Politburo Standing Committee from 1989 to 2002, so he was not a member in 2011 or 2020.""",
    people=["Joe Biden"], orgs=["White House"], countries=["China", "United States"], topics=["Foreign Malign Influence"],
    maps=["China Entrepreneur Club AKA China Inc", "Solar Winds"], related=["cec291220", "brochure", "silverlake"], passing=[],
    layout=True, image_pages={3: EMAIL_2011})

report("sda",
    pdf="002-181220 - T-REP - ASSESSMENT - ORGANIZATION SECULAR DEMOCRATS USE CHICOM LANGUAGE.pdf",
    title="T-REP 002-181220 - Secular Democrats of America and CHICOM Language",
    slug="secular-democrats", date="2020-12-18", date_disp="18 Dec 2020",
    rtype="Threat report (T-REP), assessment", issuer="[REDACTED] Collection Management", number="002-181220", marking="FOUO//LIMDIS",
    summary="Assessment arguing that a Secular Democrats of America policy document, 'Restoring Constitutional Secularism and Patriotic Pluralism in the White House', uses wording that resembles Chinese Communist propaganda and may reflect 'unlawful FIS [foreign intelligence service] influence'.",
    body="""## Key points
- Builds on two earlier reports (003-031220 and 02-091220, not in this folder). These claimed that antifa ("Resist Fascism") and Black Lives Matter, which it groups as the "North American Insurgency Syndicate" (NAIS), had shifted to language matching "standard CHICOM propaganda/agitprop".
- Says it learned of the Secular Democrats of America (SDA) document from the Glenn Beck program on 18 Dec 2020. It says the document was presented by Representatives Jamie Raskin and Jared Huffman and endorsed by Representative Jerry McNerney.
- Describes the document as demanding the removal of Christianity, and of legal protections for Christian groups, from government. It also says the document calls for no public funding for institutions with strongly held Christian beliefs.
- Argues the document's language "is not colloquial American English", citing heavy use of adjectives and adverbs and quoting several phrases.
- Mentions Rep. Swalwell ("Swallwell") and governors' "questionable ties to CHICOM entities" as context.
- Concludes the SDA and its document "may constitute a grave security threat … in the form of unlawful FIS influence".

## Named in the report
- **People:** Glenn Beck, Jamie Raskin, Jared Huffman, Jerry McNerney, Eric Swalwell (as "Swallwell"); the "Biden/Harris administration"
- **Organizations:** Secular Democrats of America, antifa, Black Lives Matter, US Congress

## Sources cited (Errata)
- [REDACTED] report 03-031220: "Notable shift in NAIS propaganda language"
- [REDACTED] report 02-091220: "NAIS propaganda exhibiting CHICOM influence"
- The SDA document and seculardems.org

## Notes on the claims
*Added when this note was compiled. Not part of the original report.*
- The case for Chinese influence rests on the document's wording and positions. The report cites no contact, funding or other link between the SDA and any Chinese entity.""",
    people=[], orgs=["US Congress"], countries=["United States"], topics=["Foreign Malign Influence"],
    maps=[], related=[], passing=["Joe Biden (as the 'Biden/Harris administration')", "White House (in the SDA document's title)"], layout=True)

report("intentions",
    pdf="211220 - REDACTED - ANALYSIS OF POSSIBLE CHICOM INTENTIONS IN USA.pdf",
    title="Report 211220 - Possible CHICOM Intentions in the USA",
    slug="chicom-intentions", date="2020-12-21", date_disp="21 Dec 2020",
    rtype="Threat report (analysis)", issuer="[REDACTED]", number="[REDACTED]-211220", marking="FOUO//LIMDIS",
    summary="Report arguing that a 2005 speech attributed to Chinese General Chi Haotian, Chinese purchases of US farmland and food companies, a 2015 anti-hunger ad campaign and the 2020 COVID-19 lockdowns are 'related, deliberate' parts of a Chinese plan to subjugate the United States.",
    body="""## Key points
- Quotes a December 2005 speech attributed to General Chi Haotian, then Vice Chairman of China's Central Military Commission. In it, China's long-term goal is "solving the issue of America" with "non-destructive weapons" that can "kill many people".
- Says that in 2015 a 501(c)(3) "sponsored at least in part by the Clinton Foundation" commissioned ads through Ad Age in German, Slovak and Chinese. The ads showed the US as unable to feed 20% of its population.
- Claims that as much as 30 million acres of US farmland may be owned by the CCP through proxies and shell companies. It lists GrowMark, Cargill, Tyson Foods, Smithfield, Tyson Fresh Foods and JBS as "owned or controlled by Chinese companies".
- Says China cultivates US state and federal lawmakers so that laws change in favour of Chinese ownership, and used the same approach in Australia, the UK and Europe.
- Describes the 2020 COVID-19 lockdowns as having no medical basis and as part of the same plan.
- Predicts China may offer "aid and comfort" through the United Nations as a way to gain access to US cities, ports and infrastructure. Concludes this is "a CLEAR AND PRESENT DANGER".

## Named in the report
- **People:** Chi Haotian
- **Organizations:** Clinton Foundation, Share Our Strength ("Great Nations Eat" campaign), Ad Age, COFCO, GROWMARK, Cargill, Tyson Foods, Smithfield Foods, JBS, United Nations

## Sources cited (Errata)
- judicialwatch.org post on a US container port, and a Parler video of a Chinese professor on espionage
- halturnerradioshow.com: the 2005 Chi Haotian speech
- adage.com: "China/America" ad
- clintonfoundation.org: Clinton Global Initiative commitment for Share Our Strength's "Great Nations Eat" campaign

## Notes on the claims
*Added when this note was compiled, from public records. Not part of the original report.*
- The Chi Haotian speech has circulated online since 2005 without a verifiable original. Its authenticity has not been established.
- Of the companies listed, only Smithfield Foods is Chinese-owned: Shuanghui (now WH Group) bought it in 2013. Tyson Foods is a US public company, Cargill is a privately held US company, GROWMARK is a farmer-owned US and Canadian cooperative, and JBS is Brazilian.
- US Department of Agriculture foreign-ownership (AFIDA) data put US agricultural land held by Chinese investors at roughly 350,000 acres at the end of 2020, not 30 million.""",
    people=[], orgs=[], countries=["China", "United States"], topics=["Foreign Malign Influence"],
    maps=[], related=[], passing=["United Kingdom", "Australia (no vault note)", "COVID-19 Information (claims about 2020 lockdowns, not information programs)"], layout=True)

report("cec291220",
    pdf="291220 - REDACTED - CHINA ENTREPRENEUR CLUB.pdf",
    title="Report 291220 - China Entrepreneur Club",
    slug="cec-report", date="2020-12-29", date_disp="29 Dec 2020",
    rtype="Threat report", issuer="[REDACTED]", number="[REDACTED]-291220", marking="FOUO//LIMDIS",
    summary="Report describing the China Entrepreneur Club (CEC) as an elite CCP organization tied through Silver Lake's investments to SolarWinds and the December 2020 SolarWinds Orion hack. It warns that Jeffrey Zients would give the CEC access to a Biden White House, and attaches the same 2011 email thread as report 001-301220.",
    body="""## Key points
- Calls the CEC "an elite organization within CCP itself" whose members, all Chinese nationals, own key companies that own other companies, investments and holdings. It cites the "SOLARWINDS" map ([[SILVER LAKE Outline (Solar Winds Map Export)|📑 SILVER LAKE Outline]] and the [[Solar Winds|⚪ Solar Winds]] map).
- Traces SolarWinds Orion, "at the core of the cyber-attack on or around 7 December 2020", to the CEC through the investment firm Silver Lake. It says Silver Lake has three members on the SolarWinds board: Kenneth Hao, Mike Widmann and Mike Bingle.
- Says Silver Lake invested in companies owned or controlled by three CEC members, Jack Ma, Liu Chuanzhi and Wang Jianlin. It links the CEC to Alibaba, AMC, SolarWinds and SunGard.
- Says CEC members were introduced to the Obama administration through Jeffrey Zients on 5 November 2011. Because Zients was serving on Joe Biden's transition team in December 2020, it says the "Second Foreign Ministry" (the CEC) would have "direct access to POTUS through Jeffrey Zientz".
- Calls the CEC "the entity behind the infiltration of American companies and organizations, on behalf of CCP" and "a credible threat".

## Attached email
""" + EMAIL_SUMMARY + """

The full transcription is under page 3 in the extracted text below. The same screenshot is attached to [[T-REP 001-301220 - Biden Family and China Entrepreneur Club Ties|📑 T-REP 001-301220]].

## Named in the report
- **People:** Jeffrey Zients, Joe Biden, Kenneth Hao, Mike Widmann, Mike Bingle, Jack Ma, Liu Chuanzhi, Wang Jianlin. In the attached email: Devon Archer, Gary Fears, Bevan Cooney, Mohamed Khashoggi, John Kerry.
- **Organizations:** China Entrepreneur Club (CEC), Silver Lake, SolarWinds, Alibaba, AMC, SunGard, Obama administration

## Sources cited (Errata)
- thenewamerican.com: "Biden transition co-chair hosted Chinese reds in meeting arranged by Hunter Biden's pals" (listed twice)
- en-volve.com (17 Oct 2020): "New Biden emails reveal communist Chinese using Hunter Biden to access White House"

## Notes on the claims
*Added when this note was compiled, from public records. Not part of the original report.*
- The US government attributed the SolarWinds Orion compromise to Russia. A joint FBI, CISA, ODNI and NSA statement on 5 Jan 2021 called it "likely Russian in origin", and on 15 Apr 2021 the US formally named Russia's Foreign Intelligence Service (SVR). The report's link to China rests on ownership and investment ties, not on technical evidence about the intrusion.
- 7 Dec 2020 is the date of Silver Lake's and Thoma Bravo's large SolarWinds share sales and of CEO Kevin Thompson's resignation, according to the [[SILVER LAKE Outline (Solar Winds Map Export)|📑 SILVER LAKE Outline]]. The hack was first reported publicly on 13 Dec 2020.
- Silver Lake and Thoma Bravo took SolarWinds private in 2016 and stayed its largest shareholders after its 2018 return to the stock market.""",
    people=["Joe Biden"], orgs=["White House"], countries=["China", "United States"], topics=["Foreign Malign Influence", "Cybersecurity"],
    maps=["China Entrepreneur Club AKA China Inc", "Solar Winds"], related=["bidencec", "brochure", "silverlake"], passing=[],
    layout=True, image_pages={3: EMAIL_2011})

report("brochure",
    pdf="China Entrepreneur Club Brochure.pdf",
    title="China Entrepreneur Club Member Brochure",
    slug="cec-brochure", date="2015-03", date_disp="Mar 2015",
    rtype="Organization brochure", issuer="China Entrepreneur Club (not stated in the file)", number="", marking="",
    summary="53-page English-language brochure of one-page biographies of China Entrepreneur Club (CEC) leaders, members and associated economists and former officials, with each person's name in Chinese. The last page, on Secretary-General Maggie Cheng, lists the CEC's 2011 US mission and its meeting with Vice President Joe Biden.",
    body="""## About the file
- Undated. The PDF was created in Word 2007 on 10 Mar 2015 (file metadata), and the latest event in the text is from 2014 (ENN Group's partnership with Schneider Electric).
- One person per page. Each page gives the English and Chinese name, current titles, and a short biography and company profile.

## Contents
- **Pages 1–7, CEC leadership:** Liu Chuanzhi (Chairman; Legend Holdings/Lenovo), Zhu Xinli (Executive Chairman), Liu Donghua (founder; he set up the CEC in 2006 with 31 business leaders, economists and diplomats), and executive board members Ma Weihua, Niu Gensheng, Wang Jianlin and Michael Yu.
- **Pages 8–14, economists and former officials:** Wu Jinglian (Development Research Center of the State Council), Long Yongtu (former vice minister and WTO negotiator), Ai Feng, Wu Jianmin (former ambassador to France), Zhang Weiying, Zhou Qiren and Xu Xiaonian.
- **Pages 15–52, business members:** founders and chairs of companies in technology (Alibaba, Yonyou, Neusoft, TCL, SINA, HTC, aigo), finance and private equity (CITIC Capital, CITIC PE, ChinaEquity, Northern Light VC, Blue Ridge China, DTC), real estate (Vanke, Vantone, Longfor, Oceanwide), manufacturing, retail and fashion.
- **Page 53, Maggie Cheng (Secretary-General):** says she started the CEC's annual International Visits, to the United States (2011), the UK (2012) and France and Belgium (2013). Their meetings included US Vice President Joe Biden, Under Secretary Robert Hormats, Madeleine Albright, Colin Powell, David Cameron, François Hollande, Ban Ki-moon and José Manuel Barroso.

## State and Party roles stated in the biographies
- Wang Jianlin served 17 years in the People's Liberation Army (p. 6).
- Lu Zhiqiang is a member of the CPPCC Standing Committee (p. 29); Frank Wu was a member of the 11th CPPCC Standing Committee (p. 44); Li Shufu (p. 34) and Zhang Yichen (p. 50) are CPPCC members.
- Wu Jinglian is a researcher at the State Council's Development Research Center (p. 8). Wu Jianmin is a Special Researcher of the State Council Counselors' Office and sits on the Foreign Ministry's Foreign Policy Advisory Committee (p. 11).
- Edward Tian's China Broadband Capital had CNC Group, "a Chinese government affiliate", as an anchor investor (p. 30).

## Members
""",
    people=["Joe Biden"], orgs=[], countries=["China"], topics=[],
    maps=["China Entrepreneur Club AKA China Inc", "Solar Winds"], related=["bidencec", "cec291220", "silverlake"],
    passing=["United States, United Kingdom, Netherlands, Switzerland, Germany (biographies and the 2011–13 missions)", "World Bank, Oracle, IBM, Amazon, European Commission (biographies)"],
    layout=True, scan_universities=True, members=True)

report("botnets",
    pdf="Cyber Espionage Through Botnets.pdf",
    title="Cyber Espionage Through Botnets (Security Journal)",
    slug="botnets", date="2019-09-24", date_disp="24 Sep 2019",
    rtype="Academic article (peer-reviewed, open access)", issuer="Zsolt Bederna and Tamas Szadeczky, Security Journal 33 (2020): 43–62", number="doi:10.1057/s41284-019-00194-6", marking="",
    summary="Peer-reviewed article by Zsolt Bederna and Tamas Szadeczky on how botnets evolved from nuisance and DDoS tools into instruments of cyber espionage. It includes case studies of the Russia-linked APT28 group (Fancy Bear) and its VPNFilter botnet.",
    body="""## About the article
- *Security Journal* 33 (2020): 43–62, published online 24 Sep 2019. Open access under a Creative Commons Attribution 4.0 licence.
- Authors: Zsolt Bederna (Doctoral School for Safety and Security Sciences, Obuda University, Budapest) and Tamas Szadeczky (Cybersecurity Research Institute, National University of Public Service, Budapest; Institute of Law and Technology, Masaryk University, Brno).
- Supported by the ERDF "CyberSecurity, CyberCrime and Critical Information Infrastructures Center of Excellence".
- It does not mention China, SolarWinds or the China Entrepreneur Club.

## Key points
- **Botnet basics:** a botmaster, one or more command-and-control (C&C) servers and many infected nodes. Architectures are centralized, decentralized (peer-to-peer) or hybrid, and some botnets have a scale-free network structure, which makes them vulnerable to targeted takedowns. The article also covers capabilities, groupings and lifecycle.
- **Evolution:** from the 1988 Morris worm (written by a Cornell graduate student) through Sub7 and Pretty Park (1999), SDBot, Agobot, Spybot, Rbot, Polybot, Zeus (2006), Cutwail and Conficker (domain generation) and smartphone botnets, to IoT "thingbots" such as Mirai (2016) and VPNFilter (2018). Over time the purpose shifted from destruction toward financial gain and espionage.
- **APT28** (Fancy Bear, Sofacy, Sednit, Strontium, Pawn Storm), active since at least 2007 and probably sponsored by the Russian government. Operations covered:
    - Pawn Storm, against NATO, the US Senate, the Democratic National Committee, Ukrainian targets and Russian dissidents
    - Operation RussianDoll (2015), which used Adobe Flash and Windows zero-days
    - the X-Agent Android app spread on Ukrainian artillery forums (2014–16)
    - the 2016 DNC breach, alongside APT29, with documents later published by WikiLeaks
    - breaches at the OSCE, Germany's CDU and WADA (2016)
    - attacks on winter-sports federations and hotels, using EternalBlue (2017)
    - the German government's IVBB network, foreign ministries, Zebrocy, and the LoJax UEFI rootkit (2018)
    - phishing domains spoofing the International Republican Institute, the Hudson Institute and the US Senate, which Microsoft found (2018)
    - APT28's interest in Georgia and the Caucasus
- **VPNFilter:** a modular, three-stage botnet of about 500,000 network devices in 54 countries that first targeted Ukraine. Its C&C was found through Photobucket images or the ToKnowAll domain. Modules included traffic inspection (htpx), SSH (ndbr), network mapping (nm), blocking (netfilter), port forwarding, SOCKS5 proxy and tcpvpn. The FBI seized one of its C&C servers. Cisco Talos linked it to BlackEnergy, used against the Ukrainian power grid in 2015–16.
- **Conclusion:** state actors use botnets for espionage with political, military and economic results. Tracing them back to their operators is close to impossible, so closer international and public–private cooperation is needed.""",
    people=[], orgs=["Microsoft", "NATO"], countries=["Russia", "Ukraine", "Georgia", "Germany", "United States"], topics=["Cybersecurity"],
    maps=[], related=[], passing=["Hungary, Czech Republic (author affiliations)", "Netherlands, Poland", "IBM (cited reports), European Union (ENISA)", "Artificial Intelligence (as a future threat agent)"],
    layout=False, scan_universities=True)

report("silverlake",
    pdf="SILVER LAKE outline.pdf",
    title="SILVER LAKE Outline (Solar Winds Map Export)",
    slug="silver-lake", date="2020-12", date_disp="Dec 2020",
    rtype="Mind map outline (PDF export)", issuer="Not stated", number="", marking="",
    summary="34-page PDF outline of the SolarWinds and Silver Lake mind map. It covers SolarWinds' board, its owners Silver Lake and Thoma Bravo and their partners, and a China Entrepreneur Club branch with Hunter Biden. Its branches match the Solar Winds map, and it is the 'SILVER LAKE map' that report 001-301220 cites.",
    body="""## About the file
- A PDF outline export (made with the cairo graphics library, as mind-map apps use) of the same map as [[Solar Winds|⚪ Solar Winds]]. The file is dated 30 Dec 2020.
- It has the same four top-level branches and the same node notes as the map. A few node notes are shorter than in the current map (Glenn Hutchins is named 3 times here and 6 times in the map), so this is probably an earlier version.
- Reports [[T-REP 001-301220 - Biden Family and China Entrepreneur Club Ties|📑 001-301220]] and [[Report 291220 - China Entrepreneur Club|📑 291220]] cite it as the "SILVER LAKE map" and the "SOLARWINDS map".
- Phone numbers in the extracted text below are redacted, as on the map notes. They remain in the original PDF.

## Branches
- **SOLARWINDS:** a National File quote on Dominion Voting Systems and SolarWinds, and the CISA emergency directive. Board of directors: Sudhakar Ramakrishna, Kevin Thompson (stepped down 7 Dec 2020, the day Silver Lake sold shares), William Bock, Mike Bingle, Seth Boro, Kenneth Y. Hao, Michael Hoffmann, Dennis Howard, Catherine Kinney, James Lines, Easwaran Sundaram, Michael Widmann.
- **SILVER LAKE:** managing partners (Egon Durban, Kenneth Hao, Greg Mondre, Joe Osnoss, Mike Widmann), staff (Jason White), current and prior investments (including Twitter and SunGard, with a National File item on the 2020 Nashville bombing near a SunGard data center), and co-founders.
- **CHINA ENTREPRENEUR CLUB:** members including Jiang Xipei, Ma Weihua, Liu Chuanzhi, Zhang Weiying, Zhou Qiren, Wu Jianmin, Long Yongtu, Wang Shi, Guo Guangchang, Niu Gensheng, Li Dongsheng, Feng Lun, Liu Donghua, Charles Chao (with SINA's New Wave buyout), Huang Nubo, Deng Feng, Wang Chaoyong, Jack Ma, Wang Yusuo, Liu Yonghao and Xu Jinghong. Also a Hunter Biden → Obama Administration → Jeffrey Zients sub-branch and Bohai Harvest RST (BHR).
- **THOMA BRAVO:** partners and principals Orlando Bravo, Seth Boro, Scott Crabill, Lee M. Mitchell, A.J. Rohde, Robert (Tre) Sayle, Hudson Smith, Holden Spaht, Carl D. Thoma, Oliver Thym, Chip Virnig and Michael Hoffman.""",
    people=["Joe Biden"], orgs=["White House", "CISA", "Twitter", "Oracle", "Facebook", "Carnegie Endowment for International Peace"],
    countries=["China", "Netherlands", "Ecuador"], topics=["Cybersecurity"],
    maps=["Solar Winds", "China Entrepreneur Club AKA China Inc"], related=["bidencec", "cec291220", "brochure"],
    passing=["United States, United Kingdom, India, Switzerland, Malaysia, South Korea, Brazil, Panama", "Russia (in a Washington Post URL)", "Apple, Google, Instagram, WhatsApp, YouTube (listed as Sequoia Capital investments)"],
    layout=False, scan_universities=True, redact=True)

ORDER = sorted(R, key=lambda k: R[k]["date"])

# ---------------------------------------------------------------------------
# Universities. Existing notes are matched by name or alias; NEW ones are created.
UNI_ALIASES = {
    "Southwestern University of Finance and Economics": r"Southwest(?:ern)? University of Finance",
    "Northwest University (Xi'an)": r"\bNorthwest University\b",
    "University of Oxford": r"Oxford University|University of Oxford",
    "University of California (other campuses)": r"University of California, (?:Davis|Irvine|Los Angeles|San Diego|Santa Barbara|Santa Cruz|Riverside|Merced|San Francisco)|\bUCSF\b|\bUCLA\b",
    "University of California, Berkeley": r"University of California, Berkeley|UC Berkeley",
    "China Europe International Business School (CEIBS)": r"China Europe(?:an)? International Business School|\bCEIBS\b",
    "Hebei University of Technology": r"Hebei (?:Institute|University) of Technology",
    "Cheung Kong Graduate School of Business": r"Cheung Kong Graduate School|\bCKGSB\b",
    "University of Pennsylvania": r"University of Pennsylvania|Wharton",
    "Northwestern University": r"Northwestern University|Kellogg",
    "Massachusetts Institute of Technology": r"Massachusetts Institute of Technology|\bMIT\b",
    "Stanford University": r"Stanford",
    "Harvard University": r"Harvard",
    "Columbia University": r"Columbia (?:University|Business School)",
    "Duke University": r"Duke University",
    "Dartmouth College": r"Dartmouth",
    "University of Chicago": r"University of Chicago",
    "New York University": r"New York University(?! Club)|\bNYU\b",
    "SUNY Maritime College": r"SUNY Maritime|Maritime College",
}
NEW_UNIS = {  # name: (country, pattern)
    "Nankai University": ("China", r"Nankai University"),
    "China Agricultural University": ("China", r"China Agricultural University"),
    "Hong Kong Baptist University": ("China", r"Hong Kong Baptist University"),
    "University of Hong Kong": ("China", r"University of Hong Kong"),
    "Northeastern University (Shenyang)": ("China", r"Northeastern University of China"),
    "Dalian Neusoft University of Information": ("China", r"Dalian Neusoft University"),
    "Yanshan University": ("China", r"Yan ?[Ss]han University"),
    "Beijing Geely University": ("China", r"Beijing Geely University"),
    "South China University of Technology": ("China", r"South China University of Technology"),
    "Zhongnan University of Economics and Law": ("China", r"Zhongnan University of Economics"),
    "Nanjing University": ("China", r"Nanjing University"),
    "Asia International Open University (Macau)": ("China", r"Asia International Open University"),
    "Norwegian Business School (BI)": ("Norway", r"Norwegian Business School"),
    "Concordia College": ("United States", r"Concordia College"),
    "Obuda University": ("Hungary", r"Obuda University"),
    "National University of Public Service": ("Hungary", r"National University of Public Service"),
    "Masaryk University": ("Czech Republic", r"Masaryk University"),
}


def uni_patterns():
    pats = {}
    for f in os.listdir(os.path.join(VAULT, "Universities")):
        n = f[:-3]
        if n in NEW_UNIS:
            continue
        pats[n] = UNI_ALIASES.get(n, re.escape(n))
    for n, (_, p) in NEW_UNIS.items():
        pats[n] = p
    return pats


def snippet(text, m, width=110):
    a, b = max(0, m.start() - width), min(len(text), m.end() + width)
    s = re.sub(r"\s+", " ", text[a:b]).strip().replace("|", "/").replace("*", "").replace("_", "")
    s = re.sub(r"\S+@\S+\.[a-z]{2,};?", "", s).replace("  ", " ")
    return f"*…{s}…*"


# ---------------------------------------------------------------------------
def build():
    pats = uni_patterns()
    unis = {}  # uni -> list of (report key, context)
    for k in ORDER:
        r = R[k]
        pdf = os.path.join(RDIR, r["pdf"])
        r["pages_text"] = pdftext(pdf, r["layout"])
        r["universities"] = []
        if r.get("scan_universities"):
            # collapse line wraps and curly apostrophes so names split across lines still match
            full_pages = [re.sub(r"\s+", " ", pg).replace("’", "'") for pg in r["pages_text"]]
            for u, p in sorted(pats.items()):
                hits = [(i + 1, m) for i, pg in enumerate(full_pages) for m in re.finditer(p, pg)]
                if not hits:
                    continue
                if k == "brochure":
                    who = []
                    for pn, _ in hits:
                        nm = brochure_name(r["pages_text"][pn - 1])
                        if nm and f"{nm} (p. {pn})" not in who:
                            who.append(f"{nm} (p. {pn})")
                    ctx = "biography of " + ", ".join(who)
                else:
                    pn, m = hits[0]
                    ctx = f"{len(hits)} mention{'s' if len(hits) > 1 else ''}; p. {pn}: " + snippet(full_pages[pn - 1], m)
                r["universities"].append(u)
                unis.setdefault(u, []).append((k, ctx))
    return unis


def brochure_name(page):
    for line in page.splitlines():
        if "|" in line:
            return line.split("|")[0].strip()
    return None


def brochure_members(r):
    cec_map = open(os.path.join(VAULT, "Maps", "China Entrepreneur Club AKA China Inc.md"), encoding="utf-8").read()
    alias = {"Jack Ma": "Jack Ma", "Thomson Li": "Li Dongsheng", "Charles Chao": "Charles Chao|Cao Guowei", "Michael Yu": "Yu Minhong|Michael Yu",
             "Dennis Wang": "Wang Zhongjun|Dennis Wang", "Jeffery Li": "Jeff(?:e?r|re)y Li", "Edward Tian": "Tian Suning|Edward Tian",
             "Cher Wang": "Cher Wang|Wang Xuehong", "Frank Wu": "Frank Wu|Hu Baosen", "Jim Zhang": "Jim Zhang|Zhang Xingsheng",
             "Justin Tang": "Justin Tang|Tang Yue", "Wang Yusuo": "Wang Yusuo", "Zhou Qiren": "Zhou Qi?e?ren"}
    # titles on these pages are set wider than the indentation rule below expects
    title_fix = {
        "Long Yongtu": "Member of the Council of Advisors, Boao Forum for Asia; Former Vice Minister and Chief Representative for Trade Negotiations, Ministry of Foreign Trade and Economic Cooperation",
        "Wu Jianmin": "Executive Vice Chairman, China Institute for Innovation and Development Strategy",
        "Xu Xiaonian": "Professor of Economics and Finance, China Europe International Business School (CEIBS)",
        "Jim Zhang": "Director of Northeast Asia and Greater China, The Nature Conservancy (TNC)",
    }
    rows = ["| Page | Name | Chinese | Title | In CEC map |", "|---|---|---|---|---|"]
    for i, pg in enumerate(r["pages_text"], 1):
        lines = pg.splitlines()
        head = next((j for j, l in enumerate(lines) if "|" in l), None)
        if head is None:
            continue
        en, zh = [s.strip() for s in lines[head].split("|", 1)]
        titles = []
        for l in lines[head + 1:]:
            if not l.strip():
                continue
            if len(l) - len(l.lstrip()) < 5 or re.match(r"\s*\d+ / \d+", l):
                break
            titles.append(l.strip())
        title = title_fix.get(en) or "; ".join(titles)
        pat = alias.get(en, re.escape(en))
        in_map = "yes" if re.search(pat, cec_map) else ""
        rows.append(f"| {i} | {en} | {zh} | {title.replace('|', '/')} | {in_map} |")
    return "\n".join(rows)


def esc_table(s):
    return s.replace("|", "\\|")


def write_report_notes():
    for k in ORDER:
        r = R[k]
        fm = {
            "cssclasses": ["type-report"], "type": "report", "title": r["title"], "date": r["date"], "report_type": r["rtype"],
            "issued_by": r["issuer"], "report_number": r["number"], "marking": r["marking"],
            "people": [f"[[{x}]]" for x in r["people"]], "organizations": [f"[[{x}]]" for x in r["orgs"]],
            "countries": [f"[[{x}]]" for x in r["countries"]], "topics": [f"[[{x}]]" for x in r["topics"]],
            "mind_maps": [f"[[{x}]]" for x in r["maps"]], "universities": [f"[[{x}]]" for x in r["universities"]],
            "related_reports": [f"[[{R[x]['title']}]]" for x in r["related"]],
            "source_file": "Reports/" + r["pdf"], "pages": len(r["pages_text"]),
            "text_extraction": "PDF text layer" + ("; page 3 (email screenshot) transcribed by hand" if r.get("image_pages") else ""),
            "tags": ["reports", f"reports/{r['slug']}"], "compiled": COMPILED,
        }
        out = ["---"] + [f"{a}: {json.dumps(b, ensure_ascii=False)}" for a, b in fm.items() if b != "" or a in ("date",)] + ["---", ""]
        out += [f"# 📑 {r['title']}", "", f"> {r['summary']}", "", "| Field | Value |", "|---|---|"]
        out.append(f"| Date | {r['date_disp']} |")
        out.append(f"| Report type | {esc_table(r['rtype'])} |")
        out.append(f"| Issued by | {esc_table(r['issuer'])} |")
        if r["number"]:
            out.append(f"| Report number | {esc_table(r['number'])} |")
        if r["marking"]:
            out.append(f"| Marking | {r['marking']} |")
        out.append(f"| Original file | [[Reports/{r['pdf']}\\|{r['pdf']}]] |")
        out.append(f"| Pages | {len(r['pages_text'])} |")
        out.append(f"| Tag | `#reports/{r['slug']}` |")
        out += ["", r["body"].rstrip()]
        if r.get("members"):
            out += [brochure_members(r), "", "*In CEC map* means the name (or the person's other name, such as Li Dongsheng for Thomson Li) appears somewhere in the [[China Entrepreneur Club AKA China Inc|⚪ China Entrepreneur Club AKA China Inc]] map, as a node or in a node note."]
        out += ["", "## Ties to vault notes", f"Each linked note is tagged `#reports/{r['slug']}` and lists this report in its Reports section.", ""]
        if r["people"]:
            out.append("**People:** " + ", ".join(link(x, "People") for x in r["people"]))
        if r["orgs"]:
            out.append("**Organizations:** " + ", ".join(link(x, "Organizations") for x in r["orgs"]))
        if r["countries"]:
            out.append("**Countries:** " + ", ".join(link(x, "Countries") for x in r["countries"]))
        if r["topics"]:
            out.append("**Topics:** " + ", ".join(link(x, "Topics", topic_alias(x)) for x in r["topics"]))
        if r["maps"]:
            out.append("**Mind maps:** " + ", ".join(link(x, "Maps") for x in r["maps"]))
        if r["related"]:
            out.append("**Related reports:** " + ", ".join(link(R[x]["title"], "Reports") for x in r["related"]))
        out = [l if not l.startswith("**") else l + "  " for l in out]
        if r["universities"]:
            out += ["", "## Universities", ", ".join(link(x, "Universities") for x in r["universities"])]
        if r["passing"]:
            out += ["", "## Passing mentions (not tagged)"] + [f"- {p}" for p in r["passing"]]
        out += ["", "## Original document", f"![[Reports/{r['pdf']}#height=700]]", "", "## Extracted text", ""]
        for i, pg in enumerate(r["pages_text"], 1):
            if r.get("image_pages", {}).get(i):
                out += [f"**— Page {i} · transcribed from image —**", "", r["image_pages"][i], ""]
                continue
            out += [f"**— Page {i} —**", "", clean_text(pg, r), ""]
        path = os.path.join(RDIR, r["title"] + ".md")
        open(path, "w", encoding="utf-8", newline="\n").write("\n".join(out).rstrip() + "\n")


def clean_text(pg, r):
    lines = [l.strip() for l in pg.splitlines()]
    txt = "\n".join(lines)
    txt = re.sub(r"\n{3,}", "\n\n", txt).strip()
    if r.get("redact"):
        txt = re.sub(r"\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b", "[redacted]", txt)
        txt = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}", "[redacted]", txt)
    # keep stray markdown from turning into headings or quotes
    txt = re.sub(r"(?m)^([#>])", r"\\\1", txt)
    return txt


# ---------------------------------------------------------------------------
def split_note(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1).split("\n"), text[m.end():]


def strip_reports(fm, body):
    fm = [l for l in fm if not l.startswith("reports:") and not l.startswith("report_count:")]
    for i, l in enumerate(fm):
        if l.startswith("tags:"):
            tags = [t for t in json.loads(l[5:].strip()) if not t.startswith("reports/")]
            fm[i] = "tags: " + json.dumps(tags, ensure_ascii=False)
    body = re.sub(r"\n## (Reports|Related reports)\n.*?(?=\n## |\Z)", "", body, flags=re.S)
    body = re.sub(r"\n\| Reports \| \d+ \|", "", body)
    body = re.sub(r" Also referenced in \d+ reports?\.", "", body)
    return fm, body.rstrip() + "\n"


def set_fm(fm, key, value, after=None):
    line = f"{key}: {json.dumps(value, ensure_ascii=False)}"
    idx = next((i for i, l in enumerate(fm) if l.startswith("compiled:")), len(fm))
    if after:
        idx = next((i + 1 for i, l in enumerate(fm) if l.startswith(after + ":")), idx)
    fm.insert(idx, line)


def update_entity(path, folder, entries, ctx_map=None, tag=True):
    text = open(path, encoding="utf-8").read()
    fm, body = split_note(text)
    fm, body = strip_reports(fm, body)
    if entries:
        keys = sorted(entries, key=lambda k: R[k]["date"])
        set_fm(fm, "reports", [f"[[{R[k]['title']}]]" for k in keys])
        if tag:
            for i, l in enumerate(fm):
                if l.startswith("tags:"):
                    tags = json.loads(l[5:].strip()) + [f"reports/{R[k]['slug']}" for k in keys]
                    fm[i] = "tags: " + json.dumps(tags, ensure_ascii=False)
        if folder == "Universities":
            set_fm(fm, "report_count", len(keys), after="map_count")
            body = re.sub(r"(\| Mind maps \| \d+ \|)", rf"\1\n| Reports | {len(keys)} |", body, count=1)
            n = len(keys)
            body = re.sub(r"(?m)^(> .*?\.)$", rf"\1 Also referenced in {n} report{'s' if n > 1 else ''}.", body, count=1)
        heading = "## Related reports" if folder == "Maps" else "## Reports"
        sec = ["", heading, ""]
        for k in keys:
            ctx = (ctx_map or {}).get(k) or R[k]["rtype"]
            sec.append(f"- {R[k]['date_disp']} · {link(R[k]['title'], 'Reports')} — {ctx}")
        if folder == "Maps":
            body = re.sub(r"(\n## Related maps\n.*?)(?=\n## )", lambda m: m.group(1) + "\n".join(sec) + "\n", body, count=1, flags=re.S)
        else:
            body = body.rstrip() + "\n" + "\n".join(sec) + "\n"
    open(path, "w", encoding="utf-8", newline="\n").write("---\n" + "\n".join(fm) + "\n---\n" + body)


def write_new_university(name, country, refs):
    c_link = f"[[{country}|🟢 {country}]]" if os.path.exists(os.path.join(VAULT, "Countries", country + ".md")) else country
    keys = [k for k, _ in refs]
    fm = ["cssclasses: [\"type-university\"]", "type: \"university\"", f"country: {json.dumps(country)}", "document_count: 0", "map_count: 0",
          f"report_count: {len(keys)}", "documents: []", "mind_maps: []",
          "reports: " + json.dumps([f"[[{R[k]['title']}]]" for k in keys], ensure_ascii=False), "tags: [\"university\"]", f"compiled: \"{COMPILED}\""]
    n = len(keys)
    body = [f"# 🎓 {name}", "", f"> {country}. Referenced in {n} report{'s' if n > 1 else ''}.", "", "| Field | Value |", "|---|---|",
            f"| Country | {c_link} |", "| Documents | 0 |", "| Mind maps | 0 |", f"| Reports | {n} |", "", "## Reports", ""]
    for k, ctx in refs:
        body.append(f"- {R[k]['date_disp']} · {link(R[k]['title'], 'Reports')} — {ctx}")
    open(os.path.join(VAULT, "Universities", name + ".md"), "w", encoding="utf-8", newline="\n").write("---\n" + "\n".join(fm) + "\n---\n\n" + "\n".join(body) + "\n")


def update_country_universities(country, new_names):
    path = os.path.join(VAULT, "Countries", country + ".md")
    if not os.path.exists(path):
        return
    text = open(path, encoding="utf-8").read()
    m = re.search(r"\n## Universities located here\n(.*?)(?=\n## |\Z)", text, re.S)
    existing = re.findall(r"\[\[([^|\]]+)\|", m.group(1)) if m else []
    names = sorted(set(existing) | set(new_names), key=str.lower)
    sec = "\n## Universities located here\n" + ", ".join(link(x, "Universities") for x in names) + "\n"
    text = text[:m.start()] + sec + text[m.end():] if m else text.rstrip() + "\n" + sec
    open(path, "w", encoding="utf-8", newline="\n").write(text)


def main():
    unis = build()
    write_report_notes()
    # ties to people, organizations, countries, topics, maps
    ties = {}
    for k in ORDER:
        r = R[k]
        for name in r["people"] + r["orgs"] + r["countries"] + r["topics"] + r["maps"]:
            ties.setdefault(name, set()).add(k)
    seen = set()
    # Media and Social Media hold notes that add_media.py / add_social.py moved out of People and Organizations
    for folder in ["People", "Organizations", "Countries", "Topics", "Maps", "Media", "Social Media"]:
        for f in os.listdir(os.path.join(VAULT, folder)):
            name = f[:-3]
            p = os.path.join(VAULT, folder, f)
            if name in ties or "reports:" in open(p, encoding="utf-8").read().split("\n---", 1)[0]:
                update_entity(p, folder, ties.get(name, set()), tag=(folder != "Maps"))
                seen.add(name)
    missing = set(ties) - seen
    if missing:
        raise SystemExit(f"Missing notes: {missing}")
    # universities
    for f in os.listdir(os.path.join(VAULT, "Universities")):
        name = f[:-3]
        if name in NEW_UNIS:
            continue
        p = os.path.join(VAULT, "Universities", f)
        if name in unis or "reports:" in open(p, encoding="utf-8").read():
            update_entity(p, "Universities", [k for k, _ in unis.get(name, [])], ctx_map=dict(unis.get(name, [])), tag=False)
    by_country = {}
    for name, (country, _) in NEW_UNIS.items():
        if name in unis:
            write_new_university(name, country, unis[name])
            by_country.setdefault(country, []).append(name)
        elif os.path.exists(os.path.join(VAULT, "Universities", name + ".md")):
            os.remove(os.path.join(VAULT, "Universities", name + ".md"))
    for country, names in by_country.items():
        update_country_universities(country, names)
    # summary for Home/README
    summary = {k: {"title": R[k]["title"], "date": R[k]["date_disp"], "rtype": R[k]["rtype"], "summary": R[k]["summary"]} for k in ORDER}
    print(json.dumps({"reports": summary, "new_universities": sorted(n for n in NEW_UNIS if n in unis),
                      "universities_per_report": {k: R[k]["universities"] for k in ORDER}, "ties": {n: sorted(v) for n, v in ties.items()}},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
