"""Add the USAID OIG reports in _Sources/OIG Reports/ to the vault.

Creates one 🔍 note in OIG Reports/ per PDF or saved web page (.mhtml), then
ties each report to existing vault notes (oig_reports property, #oig/<slug>
tag, "OIG reports" section).
Also updates Home, README, the type-colors CSS snippet and the graph color
groups. Safe to re-run: earlier OIG additions are removed first. Needs
pdftotext (Poppler) on PATH.

Run it after the other add_*.py scripts, because some of them rewrite the
notes this script adds sections to.

Usage: python -I add_oig.py <vault folder>
"""
import json, os, re, subprocess, sys

VAULT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", ".."))
ODIR = os.path.join(VAULT, "OIG Reports")              # notes
SDIR = os.path.join(VAULT, "_Sources", "OIG Reports")  # PDFs and saved web pages
SREL = "_Sources/OIG Reports/"
COMPILED = "2026-11-29"
HARVEST_COMPILED = "2026-12-06"  # the FY2020-2024 reports harvested from oig.usaid.gov
COLOR = "#84cc16"
EMOJI = {"People": "🔴", "Organizations": "🔵", "Countries": "🟢", "Topics": "🟣", "Media": "📰", "OIG Reports": "🔍",
         "States": "🗽", "Social Media": "📱", "Financial Institutions": "🏦"}
FOLDERS = ["People", "Organizations", "Countries", "Topics", "Media", "States", "Social Media", "Financial Institutions"]
# (label, report key, frontmatter property)
TIE_KEYS = [("People", "people", "people"), ("Organizations", "orgs", "organizations"), ("Countries", "countries", "countries"), ("U.S. states", "states", "us_states"),
            ("Topics", "topics", "topics"), ("Media", "media", "media"), ("Social media", "social", "social_media"),
            ("Financial institutions", "fin", "financial_institutions")]
STATE_PAT = r"Department of State|State Department|\(State\)"

R = {}


def report(key, **kw):
    kw["key"] = key
    for k in ["people", "orgs", "countries", "topics", "media", "states", "social", "fin", "extra", "people_named", "related", "passing", "versions"]:
        kw.setdefault(k, [])
    R[key] = kw


# ---------------------------------------------------------------------------
# Audits, evaluations, advisories and briefs
report("fs26",
    pdf="0-000-27-001-C.pdf", number="0-000-27-001-C",
    title="0-000-27-001-C - Audit of USAID's FY 2026 Financial Statements",
    slug="fs-2026", date="2026-11-16", date_disp="16 Nov 2026", rtype="Audit (financial statements)",
    to="Bill Woolf, Performing the Duties of Administrator",
    frm="Khadija Walker, Deputy Assistant Inspector General for Audits, Inspections, and Evaluations",
    summary="Williams, Adley & Company-DC LLP, under contract to OIG, issued a disclaimer of opinion on USAID's FY 2026 financial statements: USAID could not support the amounts in them. The auditors found three material weaknesses, two significant deficiencies and two instances of noncompliance. OIG made no recommendations because of USAID's wind-down.",
    body="""## Findings
- **Disclaimer of opinion.** USAID "could not provide sufficient appropriate evidential matter in a timely manner to support the amounts in the consolidated financial statements". Its Office of General Counsel also did not answer the auditors' request for a legal letter on litigation and claims.
- **Material weaknesses (3):** no effective entity-level controls; written policies that no longer match the organization, workflows or control responsibilities; and no supporting documentation for significant account balances.
- **Significant deficiencies (2):** inconsistent information-technology general controls; improper recording of refunds of advances and prepayments.
- **Noncompliance (2):** no FMFIA / OMB Circular A-123 internal-control assessment and assurance statement, and no Annual Financial Report, as the Government Management Reform Act requires.
- **Emphasis of matter:** USAID used a single-year presentation under an OMB exception, and the statements assume the agency keeps operating only as long as the wind-down requires.

## Outcome
- OIG made no recommendations. It cites USAID's operating status and management's response that "formulating individual corrective action plans for each finding is neither feasible nor a responsible allocation of taxpayers funds".
- The report includes USAID's FY 2026 financial statements and notes (pp. 28–76).""",
    people_named=["Bill Woolf", "Khadija Walker"],
    orgs=["USAID Office of the General Counsel"], countries=[], topics=[], media=[],
    related=["piia25"], passing=["Williams, Adley & Company-DC LLP (audit firm; no vault note)"])

report("severance",
    pdf="1-000-26-004-A.pdf", number="1-000-26-004-A",
    title="1-000-26-004-A - Severance Payments to Terminated Locally Employed Staff",
    slug="severance", date="2026-09-22", date_disp="22 Sep 2026", rtype="Management advisory",
    to="Eric Ueland, Performing the Duties of Administrator and Chief Operating Officer",
    frm="Gabriele Tonsil, Acting Assistant Inspector General for Audits, Inspections, and Evaluations",
    summary="Advisory warning that USAID's records of about $10 million in severance paid directly to terminated local staff in Mozambique and the Philippines are incomplete, and that it never gave the State Department supporting documents for 179 of the 249 staff. Without them, the government cannot verify the payments or defend against employment claims.",
    body="""## Background
- USAID said on 9 Apr 2025 that all locally employed staff would be separated by 15 Aug 2025. Most U.S. staff were terminated by 2 Sep 2025.
- State's Bureau of the Comptroller and Global Financial Services ran most local-staff payroll. In Mozambique and the Philippines, USAID paid final amounts itself, out of local currency trust funds.

## Findings
- **Mozambique:** estimated separation payments of $17.8 million to 148 staff. Records given to OIG and State cover only $7.4 million (64 staff), a gap of **$10.4 million (84 staff)**. None of the 148 payments has supporting documentation on file with State.
- **Philippines:** 31 of 101 staff (31 percent) have no supporting documentation of final payment with State.
- USAID referred OIG to State for the records. State says USAID never sent them. USAID's point of contact said in June 2026 that they had limited access to the records.

## Recommendation (open, unresolved)
1. Find and preserve financial records and supporting documentation for all payments to terminated local staff from local trust funds, and share them with State's Bureau of the Comptroller and Global Financial Services.

USAID did not comment on the draft.""",
    people_named=["Eric Ueland", "Gabriele Tonsil"],
    orgs=["USAID Philippines"], countries=["Philippines"], topics=[], media=[],
    related=["sudan", "keylessons"], passing=["Mozambique (no vault note)"])

report("nfa",
    pdf="8-000-26-002-A.pdf", number="8-000-26-002-A",
    title="8-000-26-002-A - Non-Federal Audits Identified Millions in Questioned Costs",
    slug="nfa-questioned-costs", date="2026-08-24", date_disp="24 Aug 2026", rtype="Information brief",
    to="", frm="USAID OIG",
    summary="Information brief on USAID's non-Federal audit (NFA) program from October 2023 to March 2026: 605 audits of $2.92 billion in expenditures found $50.6 million in questioned costs. USAID had recovered only $2.7 million. Pakistan, Egypt and Afghanistan account for most of the questioned costs, and OIG suggests State adopt the program with fixes.",
    body="""## Key figures (Oct 2023 – Mar 2026)
| Measure | Value |
|---|---|
| NFAs completed | 605 |
| Expenditures audited | $2,921,366,511 |
| Questioned costs | $50,627,731 |
| Internal-control weaknesses | 135 |
| Compliance issues | 353 |
| OIG recommendations | 278 (187 addressed) |
| Questioned costs recovered | about $2.7 million (5%) |

- Over 70 percent of the audits covered Sub-Saharan Africa. South and Central Asia had the most questioned costs: $26.1 million, 52 percent of the total.
- **Countries with the most questioned costs:** Pakistan ($14.8 million, 43% of audited funds), Egypt ($13.2 million), Afghanistan ($11.2 million), Kenya ($3.9 million), West Bank and Gaza ($1.7 million), Haiti ($0.9 million).
- Thirteen audits each found $500,000 or more, in countries including Georgia, Haiti, West Bank and Gaza, and Zambia.
- **Spotlight, Kenya:** a $549 million, five-year medical supply-chain program (2021). An FY 2024 audit questioned $167,000, mostly VAT charged or not refunded. USAID recovered about $83,000.

## Weaknesses in the program
- Citing its September 2025 audit, OIG says missions had no clear policy, guidance or training for reviewing NFA reports. Mission officials allowed more than 98 percent of questioned costs.

## Considerations for the State Department
- Address outstanding questioned costs and recover funds; write a policy, guidance and training for staff who review NFA reports; set procedures for resolving questioned costs.""",
    people_named=[],
    orgs=[], countries=["Pakistan", "Afghanistan", "Kenya", "Haiti", "Georgia", "Zambia", "Ukraine"], topics=[], media=[],
    related=["g2g"], passing=["Egypt, West Bank and Gaza, South Sudan (no vault notes)"])

report("g2g",
    pdf="8-000-26-003-A.pdf", number="8-000-26-003-A",
    title="8-000-26-003-A - Non-Federal Audits of Government-to-Government Awards",
    slug="nfa-g2g", date="2026-09-17", date_disp="17 Sep 2026", rtype="Information brief",
    to="", frm="USAID OIG",
    summary="Information brief showing that audits of USAID's government-to-government (G2G) awards were 6 percent of all non-Federal audits but found 57 percent of the questioned costs ($29.1 million). Pakistan had repeat findings in both fiscal years. OIG suggests State keep strengthening the foreign supreme audit institutions that do these audits.",
    body="""## Key figures (Oct 2023 – Mar 2026)
- 39 audits of G2G awards covered $182.7 million in expenses: 6 percent of all NFAs and of total expenses audited.
- They found $29.1 million in questioned costs (57 percent of all NFA questioned costs), 45 internal-control weaknesses (33 percent) and 88 compliance issues (25 percent).
- Questioned costs appeared in 8 of the 14 countries with G2G awards. Honduras, Pakistan, Peru and Uganda had them in consecutive years. Pakistan had 7 audits with questioned costs in FY 2024 and 8 in FY 2025.
- OIG made 44 recommendations. USAID addressed 24, including allowing almost $21 million of the $29 million. Twenty remain open, covering $8 million.

## Spotlight, Zambia
- BDO (Lusaka) audited over $4 million in four USAID/Zambia awards and questioned almost $700,000. For the Ministry of Health Northern Provincial Health Office alone, it questioned $541,887 and found 8 material weaknesses and 10 instances of material noncompliance. USAID never answered OIG's three December 2024 recommendations.

## Supreme audit institutions
- Pakistan's supreme audit institution put material findings in internal management letters instead of its audit reports.
- USAID gave technical assistance to nine audit institutions through GAO's Center for Audit Excellence. It ended the awards for Armenia, the Dominican Republic, El Salvador, Georgia, Nepal, the Philippines and Zimbabwe after the January 2025 foreign-assistance pause.

## Considerations for the State Department
- Address open G2G recommendations and recover funds; continue building the capacity of supreme audit institutions. The brief notes that State is using G2G funding for its America First Global Health Strategy.""",
    people_named=[],
    orgs=[], countries=["Pakistan", "Zambia", "Honduras", "Uganda", "Kenya"], topics=[], media=[],
    related=["nfa"], passing=["Peru, Armenia, Zimbabwe (no vault notes)", "Dominican Republic, El Salvador, Georgia, Nepal, Philippines (audit-institution assistance that was terminated)", "Kenya (OIG situation alert on a G2G award, 28 Apr 2026)"])

report("keylessons",
    pdf="9-000-27-001-M_0.pdf", number="9-000-27-001-M",
    title="9-000-27-001-M - Foreign Assistance - Key Lessons for Managing Awards",
    slug="key-lessons", date="2026-11-03", date_disp="3 Nov 2026", rtype="Evaluation",
    to="Bill Woolf, Performing the Duties of Administrator",
    frm="Gabriele Tonsil, Acting Assistant Inspector General for Audits, Inspections, and Evaluations",
    summary="Evaluation finding that about $40.7 billion in awards USAID used to manage are still active, almost all now run by the State Department, and 89 percent of it is for health, disaster and humanitarian programs. It distills 13 lessons for managing foreign aid from 29 past OIG reports.",
    body="""## Status of former USAID awards (as of 15 May 2026)
- USAID previously managed 7,003 foreign-assistance awards worth about $116.1 billion. 5,467 (78 percent, $73.3 billion) were terminated, 177 expired, and 1,359 ($40.7 billion) remain active.
- Of the active awards, 1,327 (98 percent) moved to State. USAID still manages 32, worth about $39.5 million, mostly for its own closeout: accounting services, software licences and similar support.
- Country programs total $22.5 billion. The five largest recipients are Ukraine, Ethiopia, West Bank and Gaza, Sudan and the Democratic Republic of the Congo. Worldwide programs total $17.1 billion.
- Health totals $23.5 billion, $18.4 billion of it for HIV/AIDS. Disaster and humanitarian assistance totals $12.6 billion.
- About 81 percent of the active awards end by 2027, and 24 run until 2036.
- USAID did not respond to OIG's requests to discuss the data.

## The 13 lessons
**Planning:** (1) build in strategic planning, design and technical expertise; (2) define transition points from emergency to longer-term aid; (3) set enforceable policies to protect beneficiaries from sexual exploitation and abuse; (4) plan for staffing and knowledge transfer.
**Implementing:** (5) use systematic, updated risk management; (6) define roles when several offices or agencies are involved; (7) assess and reassess host governments' capacity.
**Monitoring:** (8) use fraud risk management proactively, including against food diversion; (9) use third-party monitors promptly and follow up on their reports; (10) keep an effective suspension and debarment system; (11) collect accurate program data; (12) apply lessons learned and run end-of-activity evaluations.
**Closing:** (13) set effective closeout procedures and decide promptly.

Examples are drawn from the Sahel (RISE), the Venezuela regional response, the global health supply-chain contract, USAID/Colombia, Pakistan, Egypt and others. Appendix B lists the 66 related OIG products.

USAID did not comment on the draft.""",
    people_named=["Bill Woolf", "Gabriele Tonsil"],
    orgs=["USAID Colombia", "National Security Council"], countries=["Ukraine", "Ethiopia", "Sudan", "Venezuela", "Colombia", "Pakistan"], topics=[], media=[],
    related=["tpm", "severance"], passing=["West Bank and Gaza, Democratic Republic of the Congo, Egypt (no vault notes)", "Independent Media (only as a program-area line in Appendix A)"])

report("fisma",
    pdf="A-000-27-001-M.pdf", number="A-000-27-001-M",
    title="A-000-27-001-M - FISMA Evaluation of USAID Information Security, FY 2026",
    slug="fisma-2026", date="2026-11-23", date_disp="23 Nov 2026", rtype="Evaluation (FISMA)",
    to="Bill Woolf, Performing the Duties of Administrator",
    frm="Gabriele Tonsil, Acting Assistant Inspector General for Audits, Inspections, and Evaluations",
    summary="OIG could not determine whether USAID's information security program was effective in FY 2026. USAID took more than two months to start providing documents, some of them outdated, and officials questioned OIG's authority to do the evaluation. Eleven recommendations, two new and nine from earlier years, remain open.",
    body="""## Findings
- USAID generally had the policies and procedures that OMB and CIGIE require. OIG reviewed supply chain, configuration management, identity and access control, security awareness training, and continuous monitoring.
- OIG could not test whether key controls were in place, because USAID did not give it sufficient evidence in time for OMB's 31 Jul 2026 deadline. Officials said they were focused on the transition to State.
- State provides limited IT services during the transition. USAID remains responsible for certain IT functions and its security program until the wind-down is complete.
- **Prior recommendations not addressed (9):** five from the FY 2025 evaluation, on risk and security-control assessments, cybersecurity duties in position descriptions and performance plans, and handling of noncompliant devices on the network; and four from the FY 2020 and FY 2024 FISMA audits, on disabling network accounts and keeping certain staff records.

## Recommendations
- Two new recommendations: provide information on the security program, and address identified weaknesses. All 11 are open and unresolved. USAID gave only technical comments.""",
    people_named=["Bill Woolf", "Gabriele Tonsil"],
    orgs=["USAID Office of the Chief Information Officer"], countries=[], topics=["Cybersecurity"], media=[],
    related=["fisma25", "fs26"], passing=[])

report("wbgcash",
    pdf="Audit of USAID Cash Assistance to West Bank Gaza  (9-000-26-002-P).pdf", number="9-000-26-002-P",
    title="9-000-26-002-P - West Bank and Gaza Cash Assistance and Fraud Risk",
    slug="wbg-cash", date="2026-05-21", date_disp="21 May 2026", rtype="Audit (performance)",
    to="Eric Ueland, Performing the Duties of Administrator and Chief Operating Officer",
    frm="Gabriele Tonsil, Acting Assistant Inspector General for Audits, Inspections, and Evaluations",
    summary="Audit finding that USAID's Bureau for Humanitarian Assistance (BHA) never assessed the key fraud risks of about $36 million in FY 2024 multipurpose cash assistance in West Bank and Gaza, including diversion to terrorist groups. With direct site visits impossible, BHA relied on the NGOs' own risk plans and on remote and third-party monitoring.",
    body="""## Background
- After Hamas's 7 Oct 2023 attack on Israel, BHA funded food, healthcare and multipurpose cash assistance (MPCA). In FY 2024 USAID awarded about $36 million for MPCA to four NGOs. The audit covers Oct 2023 to Sep 2024. USAID terminated the activities in February and March 2025.

## Findings
- **No fraud risk assessment.** BHA did not produce a fraud risk assessment and profile, or a response risk profile, for the emergency. Risks left unidentified included cash liquidity, vendor fees, price gouging, and diversion to unauthorized recipients and terrorist groups.
- BHA staff said life-saving aid took priority, no policy required these assessments, and the bureau had no permanent risk management advisor. OIG says this runs against GAO's fraud-risk framework and BHA's own Management Council on Risk and Internal Controls.
- **Monitoring.** BHA reviewed the NGOs' risk assessments and management plans before making the awards. It then relied on a third-party monitor, biweekly and monthly NGO reports, and post-distribution monitoring.

## Consideration for future assistance
- Adopt a fraud risk management policy for humanitarian responses in nonpermissive environments, with a fraud risk assessment and profile and a response risk profile done before or soon after a response begins.

USAID did not comment on the draft.""",
    people_named=["Eric Ueland", "Gabriele Tonsil"],
    orgs=[], countries=[], topics=[], media=[],
    related=["wbgvetting"], passing=["Israel, West Bank and Gaza (no vault notes)", "PayPal (named only as an example of a payment method)"])

report("tpm",
    pdf="E-000-27-001-M.pdf", number="E-000-27-001-M",
    title="E-000-27-001-M - Third-Party Monitoring - Lessons for the Future",
    slug="third-party-monitoring", date="2026-10-29", date_disp="29 Oct 2026", rtype="Information brief (lessons learned)",
    to="", frm="USAID OIG",
    summary="Four-page brief drawing six lessons on third-party monitoring from 38 OIG reports (2015–2026), for the State Department as it oversees $9.4 billion in global health and $5.4 billion in humanitarian aid in FY 2026. Its spotlight is Ukraine, where monitors checked $695 million in energy equipment mostly around Kyiv.",
    body="""## Spotlight, Ukraine
- Monitors verified delivery of nearly two-thirds of the $695 million in energy equipment USAID provided. Most checks were in the Kyiv region and covered a narrow range of equipment, leaving gaps elsewhere.
- After USAID consolidated its monitoring awards, a subsidiary of the company running the energy programs was designated to monitor those same programs (2025).

## The six lessons
1. Third-party monitors can help thwart fraud in unstable areas. After an OIG investigation, the Justice Department in 2024 charged a Syrian national with diverting over $9 million in aid to an al-Qaeda affiliate.
2. A formal planning process with criteria prevents delays. USAID delayed monitoring in the Lake Chad region for four years.
3. Monitors need training and guidance on fraud and sexual exploitation and abuse. The guidance for monitors in Ukraine was weaker than staff guidance, and Syria required fraud awareness training.
4. Site-visit requirements improve data. In Pakistan, $11.4 million in equipment sat unused because staff could not operate it.
5. A central tracking system makes sure issues are followed up. There was none in Somalia (2025), and tracking was inconsistent in Bangladesh, Nepal, Pakistan and Iraq.
6. Monitors need oversight themselves. In Libya a monitor falsified data and embezzled salaries (2018). In Iraq a monitor bought from an Iranian supplier in breach of sanctions (2019).

Related products include audits of Somalia, Ukraine energy procurement, Ukraine protection from sexual exploitation and abuse, and Bangladesh, Nepal and Pakistan monitoring, plus OIG's Top Management Challenges reports.""",
    people_named=[],
    orgs=["USAID Ukraine"], countries=["Ukraine", "Pakistan", "Iraq", "Libya", "Bangladesh", "Nepal", "Haiti", "Afghanistan"], topics=[], media=[],
    related=["keylessons", "sudan"], passing=["Syria, Somalia (no vault notes)", "Chad (as the Lake Chad region)", "Iran (the supplier in the Iraq sanctions case)"])

report("wbgvetting",
    pdf="Final Audit Report - West Bank and Gaza Partner Vetting Audit (8-294-26-003-P)_0.pdf", number="8-294-26-003-P",
    title="8-294-26-003-P - West Bank and Gaza Partner Vetting",
    slug="wbg-vetting", date="2026-05-14", date_disp="14 May 2026", rtype="Audit (performance)",
    to="Eric Ueland, Performing the Duties of Administrator and Chief Operating Officer",
    frm="Gabriele Tonsil, Acting Assistant Inspector General for Audits, Inspections, and Evaluations",
    summary="Audit of partner vetting for four of USAID's 18 humanitarian awards ($650 million) in West Bank and Gaza, 2023–24. USAID cleared 622 of 627 entities but didn't record why five failed, and it never checked implementers' self-reported information. Its exemptions, last updated in 2007, excused UN staff and many small recipients.",
    body="""## How vetting worked
- Implementers submitted names through the Partner Vetting System to BHA's Vetting Support Unit. USAID's Office of Security analysts at the FBI's Terrorist Screening Center then checked them against public and nonpublic databases.

## Findings
- **Selective vetting.** From January 2023 to October 2024, USAID found 622 of 627 entities eligible. Five were ineligible, and USAID did not disclose why.
- **Exemptions.** Mission Order 21 exempted UN staff, beneficiaries receiving under $1,000 in aid, and non-U.S. contractors or subcontractors receiving under $25,000 in 12 months. The exemptions were last updated in 2007.
- **Self-reporting and data quality.** USAID did not independently verify implementers' vetting information. Its records held duplicate entries and several spellings of the same name.
- OIG had already warned in a July 2024 advisory about USAID's ability to stop diversion to Hamas and other designated terrorist groups.

## Considerations for future assistance
- Review the vetting exemptions; strengthen procedures and internal controls; address the information shortfalls.

USAID did not comment on the draft.""",
    people_named=["Eric Ueland", "Gabriele Tonsil"],
    orgs=["USAID Office of Security"], countries=[], topics=[], media=[],
    related=["wbgcash"], passing=["Israel, West Bank and Gaza (no vault notes)", "UNRWA, World Food Programme, FBI Terrorist Screening Center (no vault notes)", "Jordan, Virginia (incidental)"])

report("sudan",
    pdf="Final Evaluation Report - Sudan USAID Did Not Continuously Monitor Humanitarian Assistance or Share Unresolved Fraud and Other Allegations and Key Documents with the Department of State -.pdf", number="E-650-26-001-M",
    title="E-650-26-001-M - Sudan Humanitarian Assistance Monitoring and Handover to State",
    slug="sudan", date="2026-06-01", date_disp="1 Jun 2026", rtype="Evaluation",
    to="Eric Ueland, Performing the Duties of Administrator and Chief Operating Officer",
    frm="Gabriele Tonsil, Acting Assistant Inspector General for Audits, Inspections, and Evaluations",
    summary="Evaluation finding that USAID finished only 11 of 21 planned site visits for $1.04 billion in Sudan humanitarian awards in early 2025. When it handed the 31 active awards to the State Department, it didn't pass on its tracker of 45+ unresolved fraud and other irregularities, a country monitoring plan or key files.",
    body="""## Background
- Sudan has the world's largest displacement and hunger crisis, with more than 25 million people acutely food insecure. In 2024 the U.S. was its largest donor, giving $880.3 million.
- As of June 2025, USAID ran 31 active humanitarian awards in Sudan. It moved all of them to State by the end of June 2025.
- Because it could not go to the field, USAID relied on remote and third-party monitoring. OIG received complaints of theft and diversion by both UN agencies and NGOs.

## Findings
- **Monitoring gaps.** The third-party monitor did 11 of 21 planned site visits (January, May and June 2025). Four were cancelled and six were still pending. USAID did not follow its own procedures for reviewing the completed reports.
- **Irregularities not passed on.** USAID kept an Excel tracker with more than 45 open irregularities as of June 2025 but did not give it to State.
- **No country monitoring plan.** Individual documents existed, such as a field monitoring protocol, but no comprehensive plan, and none was shared with State.
- **Records.** USAID did not preserve the monitoring documents needed for the handover, so State lacks the information to monitor the awards fully.

## Recommendations (open, unresolved)
1. Give cognizant State officials the irregularities tracker.
2. Give them the country monitoring plan.
3. Make sure transferred award files are complete and include key monitoring information.

Considerations for State: adopt processes to monitor humanitarian responses and preserve their records. USAID did not comment on the draft.""",
    people_named=["Eric Ueland", "Gabriele Tonsil"],
    orgs=[], countries=["Sudan"], topics=[], media=[],
    related=["severance", "tpm"], passing=["Microsoft (Excel, the format of the tracker)", "World Food Programme, UN agencies (no vault notes)"])

# ---------------------------------------------------------------------------
# Lead IG and Special IG quarterly reports to Congress
LEAD_FROM = "Lead IG agencies: DoW OIG (Platte B. Moring III), State OIG (Arne B. Baker) and USAID OIG (Van Nguyen, Acting Deputy Inspector General Performing the Duties of the Inspector General)"
QNOTE = "The file does not state a release date. The `date` property is the last day of the reporting period."

report("oesq2",
    home='no U.S. humanitarian aid since January 2025; ISIS-K, AQIS and the TTP still operating; more than 1,100 Afghans waiting at Camp as-Sayliyah in Qatar.',
    pdf="Lead_IG_OES_Q2_Final_Report.pdf", number="Lead IG quarterly report (OES), Jan–Mar 2026",
    title="Lead IG Report - Operation Enduring Sentinel (Afghanistan), Jan-Mar 2026",
    slug="oes-q2-2026", date="2026-03-31", date_disp="Jan–Mar 2026", rtype="Lead Inspector General quarterly report to Congress",
    to="U.S. Congress", frm=LEAD_FROM,
    summary="Quarterly report to Congress on counterterrorism against threats from Afghanistan. Afghanistan stayed a permissive environment for ISIS-K, AQIS and the TTP, and the U.S. has given no humanitarian aid there since January 2025. More than 1,100 Afghans were still waiting at Camp as-Sayliyah in Qatar, which Iranian missile debris hit.",
    body="""## Key points
- **Terrorism:** ISIS-K kept recruiting and attacking in Afghanistan and Pakistan. The Taliban let AQIS and the Tehrik-e Taliban Pakistan operate. The U.S. ambassador to the UN said the Taliban showed "bad faith" on its Doha Agreement commitments.
- **Security:** the U.S. kept its over-the-horizon strike capability. State kept funding border-security and nonproliferation programs in Central Asia.
- **Diplomacy:** the Taliban released U.S. citizen Dennis Coyle, missing since January 2025. Some U.S. Embassy Qatar staff who handle the Taliban and Afghan relocation left during Operation Epic Fury, the U.S. campaign against Iran.
- **Assistance:** no U.S. humanitarian aid to Afghanistan since January 2025, though two education programs for Afghans continued. The UN says nearly half the population needs aid, made worse by Epic Fury, Pakistani military operations, and expulsions of Afghans from Iran and Pakistan.
- **Enduring Welcome:** more than 1,100 Afghans remained at Camp as-Sayliyah awaiting resettlement in third countries. State issued no Special Immigrant Visas during the quarter.
- **U.S. Agency for Global Media:** its Afghan service kept broadcasting in Dari and Pashto. The report also notes concern that terrorist groups in Afghanistan use AI, mainly for propaganda to radicalize and recruit.

## About the report
- """ + QNOTE,
    people_named=["Platte B. Moring III", "Arne B. Baker", "Van Nguyen", "Dennis Coyle"],
    orgs=["Department of Homeland Security", "UNICEF"], countries=["Afghanistan", "Pakistan", "Iran"], topics=[], media=["U.S. Agency for Global Media"],
    related=["oesq3"], passing=["Qatar (no vault note)", "India (AQIS recruitment)", "Artificial Intelligence (terrorist groups' use of AI for propaganda)"])

report("oesq3",
    home='no development or humanitarian aid during the quarter; ISIS-K camps in Pakistan; Camp as-Sayliyah unlikely to close by September 2026.',
    pdf="Lead_IG_OES_Q3_Final_Report_0.pdf", number="Lead IG quarterly report (OES), Apr–Jun 2026",
    title="Lead IG Report - Operation Enduring Sentinel (Afghanistan), Apr-Jun 2026",
    slug="oes-q3-2026", date="2026-06-30", date_disp="Apr–Jun 2026", rtype="Lead Inspector General quarterly report to Congress",
    to="U.S. Congress", frm=LEAD_FROM,
    summary="Quarterly report to Congress on Afghanistan for April–June 2026. The U.S. gave no development or humanitarian aid during the quarter, and State said it probably won't close Camp as-Sayliyah by September 2026. ISIS-K ran training camps in Pakistan, and the Taliban almost certainly still sheltered al-Qaeda members.",
    body="""## Key points
- **Terrorism:** the DoW could still conduct over-the-horizon operations. ISIS-K claimed small-arms attacks in Afghanistan and Pakistan and ran training camps in Pakistan. The DIA said the Taliban "almost certainly" continued to shelter some legacy al-Qaeda members and AQIS militants.
- **Diplomacy:** the Afghanistan Affairs Unit at U.S. Embassy Doha kept working although most staff were on ordered departure because of Operation Epic Fury. The U.S. raised its reward for information on Paul Overby, an American writer missing in Khost province since 2014.
- **Assistance:** none during the quarter. A White House directive told agencies to suspend any aid that might reach the Taliban; none has been given since 4 Apr 2025. Two education programs for Afghans inside and outside Afghanistan continued.
- **Enduring Welcome:** State kept winding down Afghan relocation and said it likely will not close Camp as-Sayliyah by the end of September 2026.
- **U.S. Agency for Global Media:** its Afghan service produced Dari and Pashto radio, TV and digital journalism "to hold the Taliban accountable and counter disinformation". Reliable audience research was impossible because the Taliban raided research providers.

## About the report
- """ + QNOTE,
    people_named=["Platte B. Moring III", "Arne B. Baker", "Van Nguyen", "Paul Overby"],
    orgs=["White House", "UNICEF"], countries=["Afghanistan", "Pakistan", "Iran"], topics=[], media=["U.S. Agency for Global Media"],
    related=["oesq2"], passing=["Qatar (no vault note)", "Mis/Dis/Malinformation (USAGM's Afghan service countering disinformation)"])

report("oirq2",
    home='the last Syria base closed and 5,704 ISIS detainees moved to Iraq; Iran-aligned militias attacked U.S. sites during Operation Epic Fury.',
    pdf="Lead_IG_OIR_Q2_Final_Report_Revised 5.28_0.pdf", number="Lead IG quarterly report (OIR), Jan–Mar 2026",
    title="Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Jan-Mar 2026",
    slug="oir-q2-2026", date="2026-03-31", date_disp="Jan–Mar 2026", rtype="Lead Inspector General quarterly report to Congress",
    to="U.S. Congress", frm=LEAD_FROM,
    summary="Quarterly report to Congress on the anti-ISIS mission. The Syrian government's capture of northeastern Syria and Operation Epic Fury against Iran sped up the U.S. withdrawal: the last Syria base closed in April and 5,704 ISIS detainees moved to Iraq. Iran-aligned militias attacked U.S. sites, and the U.S. still had 23 humanitarian and 4 stabilization programs in Syria and 19 programs in Iraq.",
    body="""## Key points
- **Force posture:** U.S. forces closed their remaining Syria bases; the last one closed in mid-April, ending 10 years of CJTF-OIR presence. In Iraq they left the Baghdad Diplomatic Support Center but stayed in the Kurdistan Region and at the Embassy compound.
- **Detainees:** as the Syrian Democratic Forces (SDF) collapsed, at least 150 ISIS fighters escaped. USCENTCOM moved 5,704 remaining ISIS detainees to Iraq. Up to 20,000 people left al-Hol camp unmonitored before the Syrian government closed it on 22 Feb.
- **Syria:** on 29 Jan the SDF agreed to integrate into the Syrian government, and in February Syria attended a Global Coalition to Defeat ISIS meeting for the first time.
- **Iran:** after Operation Epic Fury began in February, Iran and its proxies struck U.S. and Coalition sites. U.S. Mission Iraq ordered non-essential staff out and helped 2,820 people leave.
- **Assistance:** 23 humanitarian and 4 stabilization programs in Syria and 19 programs in Iraq, including some that moved from USAID to State on 1 Jul 2025. Several due to end in 2025 were extended into 2026.

## About the report
- The file name says it was revised on 28 May. """ + QNOTE,
    people_named=["Platte B. Moring III", "Arne B. Baker", "Van Nguyen"],
    orgs=["UNICEF", "NATO"], countries=["Iraq", "Iran", "Jordan"], topics=[], media=[],
    related=["oirq3"], passing=["Syria (no vault note)", "Office of the Director of National Intelligence, National Security Council (Iraq's), Turkey (incidental)", "Artificial Intelligence (a DoW OIG evaluation of USCENTCOM's AI integration)"])

report("oirq3",
    home='CJTF-OIR moved to Jordan and OIR will end by 30 Sep 2026; State ran $163 million in Iraq awards and $468 million in Syria.',
    pdf="Lead_IG_OIR_Q3_Final_Report_0.pdf", number="Lead IG quarterly report (OIR), Apr–Jun 2026",
    title="Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Apr-Jun 2026",
    slug="oir-q3-2026", date="2026-06-30", date_disp="Apr–Jun 2026", rtype="Lead Inspector General quarterly report to Congress",
    to="U.S. Congress", frm=LEAD_FROM,
    summary="Quarterly report to Congress on the anti-ISIS mission for April–June 2026. CJTF-OIR moved its headquarters to Jordan and gave its last Syria base to the Syrian government, and Secretary of War Hegseth confirmed OIR will end by 30 Sep 2026. State ran 34 aid awards in Iraq ($163 million) and 28 in Syria ($468 million).",
    body="""## Key points
- **Posture:** CJTF-OIR moved its headquarters to Jordan, handed its last open Syria base to the Syrian government in April, and kept a limited presence in Iraq. On 14 Jul, Secretary of War Pete Hegseth confirmed the OIR mission will end by 30 Sep 2026.
- **Constraints:** with no permanent U.S. presence in Damascus, CJTF-OIR worked with the Syrian government from Jordan. State weighed options for a future presence, including reopening the U.S. Embassy in Damascus.
- **Iraq and Iran-aligned militias:** attacks fell after the 7 Apr ceasefire with Iran. In April the U.S. paused training for the Iraqi Security Forces and shipments of U.S. dollars to Iraq. Dollar shipments had resumed by 30 Jun, but the training pause remained.
- **Assistance:** State managed 34 awards in Iraq ($163.06 million) and 28 in Syria ($468.22 million).
- **Oversight:** ongoing USAID OIG work listed here includes the audit of Chemonics' termination settlement proposals and an audit of USAID's staffing and controls for award terminations.

## About the report
- """ + QNOTE,
    people_named=["Platte B. Moring III", "Arne B. Baker", "Van Nguyen", "Pete Hegseth"],
    orgs=["UNICEF", "Chemonics"], countries=["Iraq", "Iran", "Jordan"], topics=[], media=[],
    related=["oirq2", "interest"], passing=["Syria (no vault note)"])

report("oarq3",
    home='peace talks suspended during the Iran war, $196.43 billion made available since 2022, and 8 misconduct allegations to USAID OIG.',
    pdf="OAR_Q3_Jun2026_Final_508.pdf", number="Special IG quarterly report (OAR), Apr–Jun 2026",
    title="Special IG Report - Operation Atlantic Resolve (Ukraine), Apr-Jun 2026",
    slug="oar-q3-2026", date="2026-06-30", date_disp="Apr–Jun 2026", rtype="Special Inspector General quarterly report to Congress",
    to="U.S. Congress", frm=LEAD_FROM.replace("Lead IG agencies", "Special IG for OAR and partner OIGs"),
    summary="Quarterly report to Congress on U.S. support to Ukraine and NATO for April–June 2026. Peace talks stayed suspended during the U.S. war with Iran. Congress has made $196.43 billion available since February 2022, and more than 65 percent of State's $3.5 billion in non-military programs went to humanitarian and energy aid. USAID OIG received 8 allegations of misconduct.",
    body="""## Key points
- **Diplomacy:** U.S.-facilitated Russia–Ukraine talks stayed suspended after U.S. combat operations against Iran began. Temporary U.S. waivers on Russian oil sanctions did not ease wider pressure on Russia's shadow fleet.
- **Battlefield:** Ukrainian strikes caused fuel shortages in Crimea and Russia. Ukraine still lacked interceptors for ballistic missiles.
- **Allies:** NATO core defense spending rose more than 19 percent in 2025. The EU approved a €90 billion ($105 billion) loan. Allies announced $6.3 billion for PURL and $2.8 billion for JUMPSTART to buy U.S. defense articles for Ukraine.
- **Funding:** $196.43 billion made available since February 2022; $180.91 billion obligated and $121.16 billion disbursed through 30 Jun 2026.
- **NATO:** Secretary of War Hegseth called for a "NATO 3.0" and warned that U.S. contributions might fall. The DoW began a six-month review of USEUCOM's force posture.
- **Non-military aid:** more than 115 active programs. One $7 million State education program aims to strengthen Ukrainian educators' "resilience to adversarial, anti-American and anti-Ukrainian propaganda" and enrolled more than 2,000 teachers in a new cohort.
- **Oversight:** USAID OIG received 8 allegations of potential misconduct. Ongoing projects include the audit of Chemonics' termination settlement proposals and an audit of USAID-funded physical assets in Ukraine.

## About the report
- """ + QNOTE,
    people_named=["Platte B. Moring III", "Arne B. Baker", "Van Nguyen", "Pete Hegseth"],
    orgs=["NATO", "European Union", "Chemonics", "UNICEF"], countries=["Ukraine", "Russia", "Poland", "Germany", "Lithuania"], topics=["Media & Digital Literacy"], media=[],
    fin=["World Bank"],
    related=["oarq2", "dbs", "tpm"], passing=["Netherlands, Slovakia, Hungary, Bulgaria, Moldova, Belarus and others (exercises, aid flows)", "U.S. International Development Finance Corporation (funding tables)"])

report("oarq2",
    home='stalled peace talks, Russian sabotage and cyber attacks in Europe, $195 billion appropriated since 2022, and a USAID OIG audit of Internews Ukraine.',
    pdf="Special_IG_OAR_Q2_Final_Report.pdf", number="Special IG quarterly report (OAR), Jan–Mar 2026",
    title="Special IG Report - Operation Atlantic Resolve (Ukraine), Jan-Mar 2026",
    slug="oar-q2-2026", date="2026-03-31", date_disp="Jan–Mar 2026", rtype="Special Inspector General quarterly report to Congress",
    to="U.S. Congress", frm=LEAD_FROM.replace("Lead IG agencies", "Special IG for OAR and partner OIGs"),
    summary="Quarterly report to Congress on U.S. support to Ukraine for January–March 2026. Peace talks in Abu Dhabi and Geneva stalled, Ukraine made its first net territorial gains since 2023, and Russia fired about 19,000 drones and missiles. It also covers Russian sabotage and cyber attacks in Europe and lists a USAID OIG audit of Internews Ukraine.",
    body="""## Key points
- **Diplomacy:** U.S.-facilitated talks in Abu Dhabi and Geneva did not resolve territorial disputes. The U.S.–Israel operations in Iran postponed talks set for 11 Mar in Istanbul. The UK, France and others committed to a future multinational force for Ukraine.
- **Battlefield:** Western intelligence gave Ukraine a tactical edge, but Russia kept its strategic advantage. Ukraine retook 400 km² after Russian-used Starlink terminals were deactivated: its first net gains since 2023.
- **Air war:** Russia launched about 19,044 drones and missiles and used its Oreshnik missile for the second time, against energy infrastructure in Lviv.
- **Russian hybrid activity in Europe:** Russia kept attempting arson and sabotage to weaken NATO cohesion. Russian cyber actors phished Dutch military officials and journalists through messaging-app accounts, and pro-Russian groups ran denial-of-service campaigns.
- **Funding:** Congress has appropriated $195.03 billion since February 2022 and nothing new since April 2024. $177.76 billion obligated and $116.02 billion disbursed. The U.S. has committed $67.8 billion in defense articles; NATO members gave $4.15 billion through PURL.
- **Non-military aid:** State had more than 180 active programs worth about $4 billion.
- **Oversight:** USAID OIG received 6 allegations of potential misconduct. Its completed work includes *Audit of Internews Ukraine Under Multiple Awards, January 1 to December 31, 2024* (8-121-26-012-R, 4 Mar 2026).

## About the report
- """ + QNOTE,
    people_named=["Platte B. Moring III", "Arne B. Baker", "Van Nguyen", "Volodymyr Zelenskyy"],
    orgs=["NATO", "European Union", "Internews", "UNICEF"], countries=["Ukraine", "Russia", "Poland", "Germany"], topics=["Foreign Malign Influence", "Cybersecurity"], media=[],
    fin=["World Bank"],
    related=["oarq3", "dbs", "tpm"], passing=["Netherlands, Slovakia, Hungary, Lithuania, United Kingdom and others", "Media outlets cited in endnotes (Reuters, Associated Press, Politico and others)"])

# ---------------------------------------------------------------------------
report("travel",
    pdf="USAID FY24 Travel Card Audit Report.pdf", number="0-000-26-001-P",
    title="0-000-26-001-P - Travel Card Program, FY 2024",
    slug="travel-card", date="2026-06-30", date_disp="30 Jun 2026", rtype="Audit (Charge Card Act)",
    to="Eric Ueland, Performing the Duties of Administrator and Chief Operating Officer",
    frm="Gabriele Tonsil, Acting Assistant Inspector General for Audits, Inspections, and Evaluations",
    summary="Audit finding that USAID's $83.2 million FY 2024 travel card program was low risk and complied with the Charge Card Act, except that USAID never prepared the risk profile OMB Circular A-123 requires. One recommendation is open.",
    body="""## Findings
- Travel card spending was 0.18 percent of USAID's budget, a risk below 1 percent. Five of six program areas fully met the low-risk criteria.
- A random sample of 45 of 251,179 transactions found no problems. There were no outstanding recommendations and no substantiated allegations of misuse.
- **Exception:** no risk profile for FY 2024, because USAID did not enforce its own policy requiring one (OMB Circular A-123, Appendix B).

## Recommendation (open, unresolved)
1. Develop a travel card risk profile, coordinated with the annual strategic review.""",
    people_named=["Eric Ueland", "Gabriele Tonsil"],
    orgs=[], countries=[], topics=[], media=[],
    related=["interest"], passing=[])

report("piia25",
    pdf="USAID FY25 PIIA Memo - 7-29-2026_0.pdf", number="0-000-26-009-C",
    title="0-000-26-009-C - Payment Integrity Review, FY 2025",
    slug="piia-2025", date="2026-07-29", date_disp="29 Jul 2026", rtype="Memorandum (Payment Integrity Information Act review)",
    to="Eric Ueland, Performing the Duties of Administrator and Chief Operating Officer",
    frm="Gabriele Tonsil, Acting Assistant Inspector General for Audits, Inspections, and Evaluations",
    summary="One-page memo stating that USAID did not comply with the Payment Integrity Information Act for FY 2025 because it issued no Annual Financial Report. OIG therefore couldn't do the review the law requires, and made no recommendations given USAID's operating status.",
    body="""## Content
- The Payment Integrity Information Act of 2019 (31 U.S.C. § 3353) requires OIG to report on USAID's compliance using the Annual Financial Report.
- USAID issued no Annual Financial Report for FY 2025, so it was not in compliance, and OIG could not do the review. The memo cites OIG's FY 2025 financial statement audit (0-000-26-004-C, 16 Jan 2026).""",
    people_named=["Eric Ueland", "Gabriele Tonsil"],
    orgs=[], countries=[], topics=[], media=[],
    related=["fs26"], passing=[])

report("interest",
    pdf="USAID OIG Management Advisory - USAID's Interest Payments to Vendors in Calendar Year 2025 (1U100226)_0.pdf", number="1-000-26-002-A",
    title="1-000-26-002-A - Interest Payments to Vendors in 2025",
    slug="interest-payments", date="2026-05-05", date_disp="5 May 2026", rtype="Management advisory",
    to="Eric Ueland, Performing the Duties of Administrator and Chief Operating Officer",
    frm="Gabriele Tonsil, Acting Assistant Inspector General for Audits, Inspections, and Evaluations",
    summary="Advisory warning that USAID paid more than $8.9 million in late-payment interest to vendors in 2025, over six times its total for the previous 10 years. Finance officials blamed staff cuts, approvals limited to a few senior officials, and putting the 5,000+ award terminations ahead of paying vendors.",
    body="""## Findings
- From 2015 to 2024 USAID's interest payments to vendors averaged $130,000 a year: low $15,000 (2018), high $465,000 (2023), about $1.3 million in total. In 2025 they exceeded **$8.9 million**.
- Prompt Payment Act interest compounds every 30 days for up to a year. After that, vendors can claim under the Contract Disputes Act, where interest has no cap. The rate was 4.125 percent.
- **Causes, per USAID finance officials:** staff shortages; payment approval limited to a few senior officials; fewer payment processors; termination of over 5,000 awards in March 2025, which took priority over vendor payments; and payments suspended during termination-settlement negotiations.
- OIG opened an audit of Chemonics' termination settlement proposals in January 2026.

## Outcome
- No recommendations, but OIG urges USAID to minimize Prompt Payment Act violations while it closes out awards. USAID did not comment on the draft.""",
    people_named=["Eric Ueland", "Gabriele Tonsil"],
    orgs=["Chemonics"], countries=[], topics=[], media=[],
    related=["travel", "assets"], passing=[])

report("assets",
    pdf="USAID Southern Africa Asset Disposition Audit Final Report No. 4-674-26-001-P.pdf", number="4-674-26-001-P",
    title="4-674-26-001-P - Southern Africa Asset Disposition for Terminated Awards",
    slug="southern-africa-assets", date="2026-04-22", date_disp="22 Apr 2026", rtype="Audit (performance)",
    to="Eric Ueland, Performing the Duties of Administrator and Chief Operating Officer",
    frm="Gabriele Tonsil, Acting Assistant Inspector General for Audits, Inspections, and Evaluations",
    summary="Audit finding that USAID Southern Africa hadn't approved disposition plans for 30 of 51 terminated awards holding $28.7 million in assets, as of 1 May 2025. It relied on implementers' own inventories with little checking, leaving high-value assets such as vehicles at risk of loss or fraud. It is one of eight OIG audits of asset disposition at USAID missions.",
    body="""## Background
- Executive Order 14169 (20 Jan 2025) paused all foreign assistance. By March 2025 USAID had terminated $76.5 billion of $159 billion in awards. Executive Order 14204 separately suspended all aid to South Africa.
- OIG reviewed all 51 USAID Southern Africa awards with high-value assets that were terminated between 20 Jan and 9 Apr 2025. It sampled 16 and visited seven sites in April 2025.

## Findings
- **Unapproved plans.** As of 1 May 2025, 30 of 51 awards had no approved disposition plan, leaving assets idle.
- **Sample of 16 awards:** implementers reported $15.1 million in assets, including 614 high-value items. Most were proposed to be kept, donated or sold, but the mission had approved disposition of only 94.
- **Weak controls.** The mission relied on implementer records and staff knowledge and did little to verify inventories. OIG found discrepancies, including assets missing from inventory lists.

## Recommendations (open, unresolved)
1. Approve the remaining disposition plans for USAID Southern Africa awards.
2. Put in controls to verify high-value assets bought by implementers.

USAID did not comment on the draft.""",
    people_named=["Eric Ueland", "Gabriele Tonsil"],
    orgs=["White House"], countries=[], topics=[], media=[],
    related=["phassets", "thassets", "keylessons", "interest"], passing=["South Africa and the other Southern Africa countries (no vault notes)"])

# ---------------------------------------------------------------------------
# Second batch (added 30 Nov 2026): more 2026 audits, plus earlier OIG
# investigations, fraud alerts, DOJ press releases and Iraq-Syria dashboards
TONSIL = "Gabriele Tonsil, Acting Assistant Inspector General for Audits, Inspections, and Evaluations"
UELAND = "Eric Ueland, Performing the Duties of Administrator and Chief Operating Officer"
OI = "USAID OIG Office of Investigations"
DOJ = "U.S. Department of Justice (U.S. Attorney's Office, {})"
PRESUMED = "Charges are allegations; the defendants are presumed innocent unless proven guilty."

report("phassets",
    pdf="5-000-26-001-P_0.pdf", number="5-000-26-001-P",
    title="5-000-26-001-P - Philippines Asset Disposition for Terminated Awards",
    slug="philippines-assets", date="2026-03-09", date_disp="9 Mar 2026", rtype="Audit (performance)",
    to=UELAND, frm=TONSIL,
    summary="Audit finding that USAID Philippines approved disposition plans for eight sampled terminated awards and that implementers were disposing of the assets, mostly by donating them. Of 297 assets worth about $1.3 million, 253 (85 percent) were approved for donation. It is one of eight OIG audits of asset disposition at USAID missions.",
    body="""## Background
- USAID Philippines managed 33 programmatic awards worth about $600 million in January 2025. On State's instruction, it terminated 30 of them ($518 million) between 20 Jan and 25 Mar 2025.
- OIG sampled 8 of the 30 awards and 297 assets, and visited seven implementer offices in Metro Manila in April and May 2025. It reviewed disposition activity through 31 Aug 2025.

## Findings
- The mission approved disposition plans for all eight sampled awards, covering about $1.5 million in assets (IT equipment, vehicles, laboratory equipment).
- Approved methods for the 297 assets: **253 donated** (85%), 39 sold, 2 transferred to other USAID programs, 2 to be destroyed and 1 reported stolen. Because USAID was closing and U.S. aid was shrinking, keeping assets within USAID or moving them to another agency was not feasible.
- Three implementers said the mission's guidance on 32 high-value or security-sensitive assets was too vague: two vehicles and 30 pieces of IT and communications equipment worth $626,444. After OIG raised it, the mission moved the vehicles to another USAID program and approved donating the IT equipment to a local university.

## Outcome
- No recommendations. USAID did not comment on the draft.""",
    people_named=["Eric Ueland", "Gabriele Tonsil"],
    orgs=["USAID Philippines"], countries=["Philippines"],
    related=["thassets", "assets"], passing=["Egypt, El Salvador, Haiti, Pakistan, Ukraine (missions covered by the other audits in the series)"])

report("thassets",
    pdf="5-000-26-002-P_1.pdf", number="5-000-26-002-P",
    title="5-000-26-002-P - Thailand Asset Disposition for Terminated Awards",
    slug="thailand-assets", date="2026-03-11", date_disp="11 Mar 2026", rtype="Audit (performance)",
    to=UELAND, frm=TONSIL,
    summary="Audit finding that the USAID Regional Development Mission for Asia approved disposition plans for 7 of 10 sampled terminated awards in Thailand, and that implementers finished disposing of the assets by September 2025. They donated 310 of 388 assets ($196,542 of IT equipment) to local universities and NGOs and sold the other 78 ($18,517).",
    body="""## Background
- USAID/RDMA managed 136 awards worth about $666 million across Asia in January 2025. OIG looked only at Thailand: 17 programmatic awards ($214 million) terminated between 20 Jan and 26 Feb 2025, of which it reviewed 10.
- OIG inspected assets worth over $1,000 and visited two implementer sites in Bangkok. It reviewed activity through 14 Nov 2025.

## Findings
- **Plans:** the mission approved plans for 7 of the 10 awards. The other three, run by public international organizations, were reactivated by State in August 2025, so no plans were needed.
- **Inventory gaps:** three inventory lists understated assets by $5,204 in total ($3,905, $1,037 and $260). The implementers explained the differences after the mission asked.
- **Disposition:** 310 assets (80%) donated and 78 (20%) sold. The assets OIG inspected were working. Two laptops could not be checked because staff were using them remotely.

## Outcome
- No recommendations. USAID did not comment.

## About the report
- The "Report in Brief" page still shows the draft placeholder number 5-000-26-00X-P and date "Month XX, 2026".""",
    people_named=["Eric Ueland", "Gabriele Tonsil"],
    orgs=["USAID RDMA"], countries=["Thailand"],
    related=["phassets", "assets"], passing=["Egypt, El Salvador, Haiti, Pakistan, Southern Africa, Ukraine, Philippines (missions covered by the other audits in the series)"])

report("fisma25",
    pdf="A-000-26-004-M_0.pdf", number="A-000-26-004-M",
    title="A-000-26-004-M - FISMA Evaluation of USAID Information Security, FY 2025",
    slug="fisma-2025", date="2026-03-04", date_disp="4 Mar 2026", rtype="Evaluation (FISMA)",
    to=UELAND, frm=TONSIL,
    summary="OIG found that USAID ran an effective information security program in FY 2025 up to 14 Apr 2025, the last day its staff gave OIG information before functions moved to State. It still found gaps: missing risk and security-control assessments for two of six sampled systems, and no evidence of formal cybersecurity duties, data-inventory policies or network monitoring. OIG made five new recommendations.",
    body="""## Findings
- **Effective through 14 Apr 2025:** secure system configurations, compliant administrative accounts, working incident-response and contingency processes, and effective patching of software vulnerabilities.
- OIG could not assess the full fiscal year, and could not learn why some required actions were missed, because the responsible staff were no longer available.
- **Gaps:** no risk assessments and no security-control assessments for two of the six systems sampled (from 56 in USAID's inventory); no evidence that cybersecurity duties were in position descriptions and performance plans, that data and metadata inventory policies existed, or that the network detected and isolated noncompliant devices.
- **Prior recommendations:** four of eight earlier FISMA recommendations, on disabling network accounts and keeping records for departed staff, were still open.

## Recommendations (to the Office of the Chief Information Officer; all open, unresolved)
1. Update risk assessments for the two systems.
2. Perform security-control assessments for them.
3. Put cybersecurity duties in position descriptions and performance plans.
4. Adopt policies for data and metadata inventories, including third-party data.
5. Implement network monitoring and enforcement for noncompliant devices.

USAID did not comment on the draft.""",
    people_named=["Eric Ueland", "Gabriele Tonsil"],
    orgs=["USAID Office of the Chief Information Officer"], topics=["Cybersecurity"],
    related=["fisma"], passing=[])

report("dbs",
    pdf="Audit of Direct Budget Support to Ukraine (9-121-26-001-P)_0.pdf", number="9-121-26-001-P",
    title="9-121-26-001-P - Direct Budget Support to Ukraine Through the PEACE Fund",
    slug="ukraine-budget-support", date="2026-03-03", date_disp="3 Mar 2026", rtype="Audit (performance)",
    to=UELAND, frm=TONSIL,
    summary="Audit finding that oversight of USAID's $25.9 billion in contributions to the World Bank's PEACE fund for Ukraine gave only limited assurance. The contractors hired to check the Government of Ukraine, Deloitte and KPMG, delivered late or not at all. The money also reimbursed some duplicate payments to displaced people and payments to people who had moved abroad.",
    body="""## Background
- Congress appropriated and USAID obligated about $30.7 billion in direct budget support for Ukraine in FY 2022–2024. $25.9 billion (84%) went to the World Bank's multidonor Public Expenditures for Administrative Capacity Endurance (PEACE) fund, part of which paid living allowances to internally displaced persons (IDPs). About 3.8 million Ukrainians had been displaced as of April 2025.
- USAID/Ukraine hired Deloitte (spot checks, gap analyses, funding flowcharts) and KPMG (audits) for extra oversight on top of the World Bank's.

## Findings
- **Late deliverables:** Deloitte delivered nearly a third of its products late. Its July 2023 interim gap analysis, which flagged weak IDP eligibility checks, arrived four months late, after USAID had released another $2.5 billion, including about $500 million for IDP payments.
- **No audits:** KPMG submitted none of its six required audit reports on time or at all. It cited difficulty getting accurate, timely information from the Government of Ukraine, and missed the extended deadlines too. When State took over on 1 Jul 2025, it was unclear when KPMG would deliver.
- **Eligible recipients:** a sample of 26 of 207,508 IDPs were eligible when they applied.
- **Duplicate payments:** Ukraine confirmed USAID-funded duplicate payments to four IDPs ($164 each, $656 in all) but had not measured the problem across the whole population.
- **IDPs abroad:** a July 2023 inspection found 109,008 IDPs receiving payments who had been abroad for more than 30 days. Revoking their status saved about $6 million a month. Payments to IDPs living permanently abroad were never fully verified.

## Recommendations (to USAID or other responsible U.S. officials; open, unresolved)
1. Get KPMG to a plan for submitting the required oversight deliverables.
2. Include the IDP expenditure category (June 2022–December 2023) in future audits to confirm controls against duplicate payments.
3. Work with Ukraine to find payments to IDPs living permanently abroad (June 2022–July 2023) and recover ineligible amounts through the World Bank's reconciliation process.""",
    people_named=["Eric Ueland", "Gabriele Tonsil"],
    orgs=["USAID Ukraine"], countries=["Ukraine", "Russia"], fin=["World Bank"],
    related=["oarq2", "oarq3"], passing=["Deloitte, KPMG (oversight contractors; no vault notes)", "Ukraine's Ministry of Finance and Ministry of Social Policy (no vault notes)"])

# --- DOJ press releases on USAID OIG cases --------------------------------
report("vent",
    pdf="Department of Justice USAO-SDFL Press Release.pdf", number="USAO-SDFL press release, 4 Feb 2022",
    title="DOJ Press Release - Miami Men Sentenced for Stealing USAID Ventilators Bound for El Salvador, Feb 2022",
    slug="doj-ventilator-theft", date="2022-02-04", date_disp="4 Feb 2022", rtype="DOJ press release (sentencing)",
    issuer=DOJ.format("Southern District of Florida"), to="",
    frm="Juan Antonio Gonzalez, U.S. Attorney, Southern District of Florida",
    summary="Two Miami men were each sentenced to 41 months in prison for stealing a tractor-trailer carrying 192 USAID-owned medical ventilators, worth about $3 million, that were bound for a COVID-19 intensive-care facility in El Salvador. Most of the ventilators were recovered. FBI Miami and USAID OIG investigated.",
    body="""## Case
- On 9 Aug 2020 the two men stole the trailer from a lot where the driver had left it overnight, on its way to Miami International Airport. USAID had bought the ventilators for the Government of El Salvador's COVID-19 response.
- Both pleaded guilty to theft of government property. One was sentenced in December 2021 and the other in the week of this release. Case 20-cr-20252 (S.D. Fla.).
- Announced with FBI Miami and Thomas J. Ullom, Acting Inspector General of USAID OIG.""",
    people_named=["Yoelvis Denis Hernandez", "Luis Urra Montero", "Juan Antonio Gonzalez", "George L. Piro", "Thomas J. Ullom", "Marcia G. Cooke"],
    countries=["El Salvador"], states=["Florida"],
    related=[], passing=["FBI and local Florida police departments (no vault notes)"])

report("pci",
    pdf="DOJ Press Release Project Concern International_0.pdf", number="USAO-DC press release 22-61",
    title="DOJ Press Release - Project Concern International Settles False Claims Act Case, Mar 2022",
    slug="doj-pci-settlement", date="2022-03-10", date_disp="10 Mar 2022", rtype="DOJ press release (civil settlement)",
    issuer=DOJ.format("District of Columbia"), to="",
    frm="Matthew M. Graves, U.S. Attorney for the District of Columbia",
    summary="Project Concern International, a San Diego global-health nonprofit, agreed to pay $537,500 to settle allegations that it knowingly submitted false claims to USAID. A whistleblower reported that in 2014–2016 PCI shifted costs between grants, billing staff time to unrelated USAID projects that still had money and sometimes using grant funds to cover privately funded work.",
    body="""## Case
- Once one project's funding ran out, PCI supervisors told employees to charge time and costs to other USAID grants they did not work on, and PCI certified the charges as allowable.
- The settlement covers $215,000 in mis-charged costs plus a $322,500 False Claims Act penalty, and PCI paid the whistleblower's attorney's fees. PCI cooperated and settled without any finding of liability.
- *United States ex rel. Seims v. Project Concern International, Inc.*, No. 1:20-cv-0389 (D.D.C.). USAID OIG (Special Agent in Charge Mark Day) and the U.S. Attorney's Office investigated.""",
    people_named=["Matthew M. Graves", "Mark Day", "Darrell Valdez"],
    states=["California", "Washington, D.C."],
    related=["souktel"], passing=["Project Concern International (no vault note)"])

report("souktel",
    pdf="DOJ Press Release Souktel False Claims Act 9-1-22_0.pdf", number="USAO-DC press release 22-271",
    title="DOJ Press Release - Former Souktel CEO Settles False Claims Act Case, Sep 2022",
    slug="doj-souktel-settlement", date="2022-09-01", date_disp="1 Sep 2022", rtype="DOJ press release (civil settlement)",
    issuer=DOJ.format("District of Columbia"), to="",
    frm="Matthew M. Graves, U.S. Attorney for the District of Columbia",
    summary="Jacob Korenblum, former CEO of the digital consulting firm Souktel, agreed to pay $100,000 to settle allegations that he caused staff to submit false claims to USAID. From February 2014 to January 2017 Souktel sent at least 55 invoices with false or speculative labor hours, backed by fabricated timesheets, to five prime awardees.",
    body="""## Case
- Souktel, based in Delaware with offices in Washington, Toronto and Ramallah, built mobile-phone software for USAID-funded projects under subgrants and subcontracts from 2013. It self-disclosed the overbilling to USAID OIG in 2019, repaid slightly more than $90,000 and dissolved in 2021.
- Korenblum cooperated and settled before any finding of liability. USAID OIG (Special Agent in Charge Vanessa Freeman) and the U.S. Attorney's Office investigated.""",
    people_named=["Jacob Korenblum", "Matthew M. Graves", "Vanessa Freeman", "John C. Truong"],
    states=["Delaware", "Washington, D.C."],
    related=["pci"], passing=["Souktel (no vault note)", "Canada, West Bank (Souktel offices; no vault notes)"])

report("grahamplea",
    pdf="District of Vermont _ Carleena Graham Pleads Guilty to Defrauding Federal Program Funding Recipient _ United States Department of Justice.mhtml",
    number="USAO-VT press release, 23 Jun 2023",
    url="https://www.justice.gov/usao-vt/pr/carleena-graham-pleads-guilty-defrauding-federal-program-funding-recipient",
    title="DOJ Press Release - Carleena Graham Pleads Guilty to Defrauding World Learning, Jun 2023",
    slug="doj-graham-plea", date="2023-06-23", date_disp="23 Jun 2023", rtype="DOJ press release (guilty plea)",
    issuer=DOJ.format("District of Vermont"), to="", frm="U.S. Attorney's Office, District of Vermont",
    summary="Carleena Graham, a former vice president of human resources at World Learning, pleaded guilty to wire fraud. From about 2016 to mid-2022 she had the nonprofit, which received millions from State and USAID, pay about $425,000 for goods and services delivered to other organizations she was involved with, using falsified invoices and the company credit card.",
    body="""## Case
- World Learning, headquartered in Brattleboro, Vermont and Washington, D.C., runs exchange and training programs funded by State and USAID. Graham joined in 2014 as Director of Human Resources.
- She agreed to a $425,000 forfeiture money judgment. The parties estimated a guideline range of 27–33 months; the maximum was 20 years. Sentencing was set for 15 Dec 2023.
- Investigated by the State and USAID OIGs (USAID OIG Acting Special Agent in Charge Eric del Valle; State OIG Special Agent in Charge Chris Hileman).""",
    people_named=["Carleena Graham", "Geoffrey W. Crawford", "Eric del Valle", "Chris Hileman", "Gregory Waples"],
    states=["Vermont", "Maryland", "Washington, D.C."],
    related=["grahamsent"], passing=["World Learning (no vault note)"])

report("grahamsent",
    pdf="District of Vermont _ Carleena Graham Sentenced For Defrauding Federal Program Funding Recipient _ United States Department of Justice.mhtml",
    number="USAO-VT press release, 8 Mar 2024",
    url="https://www.justice.gov/usao-vt/pr/carleena-graham-sentenced-defrauding-federal-program-funding-recipient",
    title="DOJ Press Release - Carleena Graham Sentenced for Defrauding World Learning, Mar 2024",
    slug="doj-graham-sentence", date="2024-03-08", date_disp="8 Mar 2024", rtype="DOJ press release (sentencing)",
    issuer=DOJ.format("District of Vermont"), to="", frm="Nikolas P. Kerest, U.S. Attorney, District of Vermont",
    summary="Carleena Graham was sentenced to four years of probation for defrauding World Learning of $419,000, and ordered to pay the final $209,000 of restitution within 60 days, on top of $210,000 already paid.",
    body="""## Case
- Same scheme as in the June 2023 plea: from about 2016 to mid-2022 Graham had World Learning pay for goods and services delivered to third-party organizations, falsifying vendor invoices and misusing the company credit card.
- USAID OIG Special Agent in Charge Jason Donnelly and State OIG's Chris Hileman: the result "demonstrates the significant consequences for individuals who defraud organizations responsible for implementing critical U.S. foreign assistance programs".""",
    people_named=["Carleena Graham", "Geoffrey W. Crawford", "Nikolas P. Kerest", "Jason Donnelly", "Chris Hileman", "Gregory Waples"],
    states=["Vermont", "Maryland", "Washington, D.C."],
    related=["grahamplea"], passing=["World Learning (no vault note)"])

report("okppp",
    pdf="Western District of Oklahoma _ Six Oklahomans Charged with Cares Act Fraud _ United States Department of Justice.mhtml",
    number="USAO-WDOK press release, 1 Sep 2023",
    url="https://www.justice.gov/usao-wdok/pr/six-oklahomans-charged-cares-act-fraud",
    title="DOJ Press Release - Six Oklahomans Charged With COVID-19 Loan Fraud, Sep 2023",
    slug="doj-oklahoma-ppp", date="2023-09-01", date_disp="1 Sep 2023", rtype="DOJ press release (indictment)",
    issuer=DOJ.format("Western District of Oklahoma"), to="", frm="Robert J. Troester, U.S. Attorney, Western District of Oklahoma",
    summary="A 28-count indictment charged six Oklahoma residents with obtaining nearly $1 million in Paycheck Protection Program loans through fictitious businesses and fake bank, identity and tax records. USAID OIG took part through the Pandemic Response Accountability Committee (PRAC) Fraud Task Force. " + PRESUMED,
    body="""## Case
- Returned sealed on 16 Aug 2023 and unsealed on 29 Aug 2023. Charges include conspiracy to commit wire fraud, wire fraud, money laundering and false statements. One defendant was also charged over false statements for HUD housing benefits; another was a fugitive.
- PRAC data analytics flagged the cluster. Investigating agencies included the PRAC, SSA OIG, SBA OIG, USAID OIG, HUD OIG, IRS-CI, the Postal Inspection Service and Oklahoma police.
- """ + PRESUMED,
    people_named=["Marquita Deshawn Shaw", "Amie Street", "Corey Donta Shaw", "Eric Dewayne Shaw", "Marqus Dejuan Shaw", "Shatara Marie Brevelle", "Robert J. Troester", "Steve Hanson"],
    states=["Oklahoma"],
    related=["mdppp"], passing=["Pandemic Response Accountability Committee, SBA, HUD (no vault notes)", "Missouri (Mid-States Organized Crime Information Center)"])

report("mdppp",
    pdf="District of Maryland _ Sisters Facing Federal Charges For Fraudulently Obtaining Covid-19 Cares Act.mhtml",
    number="USAO-MD press release, 22 Sep 2023",
    url="https://www.justice.gov/usao-md/pr/sisters-facing-federal-charges-fraudulently-obtaining-covid-19-cares-act-paycheck",
    title="DOJ Press Release - Maryland Sisters Charged With COVID-19 Loan Fraud, Sep 2023",
    slug="doj-maryland-ppp", date="2023-09-22", date_disp="22 Sep 2023", rtype="DOJ press release (indictment)",
    issuer=DOJ.format("District of Maryland"), to="", frm="Erek L. Barron, U.S. Attorney, District of Maryland",
    summary="Two sisters from Maryland and Pennsylvania were indicted for wire fraud over more than 25 Paycheck Protection Program and 15 Economic Injury Disaster Loan applications with false payroll, employee and IRS information. USAID OIG investigated with TIGTA and IRS-CI as part of the PRAC Fraud Task Force. " + PRESUMED,
    body="""## Case
- Indictment returned 8 Aug 2023 and unsealed on the defendants' arrest. Each count carries up to 30 years.
- The District of Maryland Strike Force is one of five DOJ COVID-19 fraud strike forces. The PRAC's Pandemic Analytics Center of Excellence supported the case.
- USAID OIG Special Agent in Charge Joe Aiosa joined the announcement.
- """ + PRESUMED,
    people_named=["Dinara Sosa", "Elza Lipartiya", "Erek L. Barron", "Joe Aiosa", "Andrew McKay", "Kareem A. Carter"],
    states=["Maryland", "Pennsylvania"],
    related=["okppp"], passing=["Pandemic Response Accountability Committee, SBA, TIGTA, IRS-CI (no vault notes)"])

report("ms13",
    pdf="Canales-Rivera MS-13 Arrest Press Release.pdf", number="USAO-EDNY press release, 15 Nov 2023",
    title="DOJ Press Release - MS-13 Leader Elmer Canales-Rivera Arrested on Terrorism Charges, Nov 2023",
    slug="doj-ms13-arrest", date="2023-11-15", date_disp="15 Nov 2023", rtype="DOJ press release (arrest)",
    issuer=DOJ.format("Eastern District of New York"), to="", frm="Breon Peace, U.S. Attorney, Eastern District of New York",
    summary="Elmer Canales-Rivera, a senior leader of MS-13's Ranfla Nacional, was arrested in Houston after Mexican authorities caught him, and ordered moved to New York on terrorism and narco-terrorism charges from a December 2020 indictment. USAID OIG is listed as a partner in Joint Task Force Vulcan, which brought the case. " + PRESUMED,
    body="""## Case
- Charged with conspiracy to provide material support to terrorists, acts of terrorism transcending national boundaries, terrorism financing and narco-terrorism. 27 MS-13 leaders have been charged in this and a related indictment.
- The indictment alleges the Ranfla Nacional directed violence in El Salvador and the United States, ran military-style training camps, and from about 2012 negotiated benefits from the Government of El Salvador while using violence and manipulating elections there.
- El Salvador released Canales-Rivera in November 2021 despite a U.S. extradition request; he entered Guatemala unlawfully and was caught in Mexico on 7 Nov 2023. El Salvador has not extradited 11 co-defendants.
- Announced by Attorney General Merrick B. Garland, FBI Director Christopher A. Wray and Homeland Security Secretary Alejandro N. Mayorkas. State's Bureau of International Narcotics and Law Enforcement Affairs and Treasury's OFAC also helped.
- """ + PRESUMED,
    people_named=["Elmer Canales-Rivera", "Merrick B. Garland", "Breon Peace", "Christopher A. Wray", "Alejandro N. Mayorkas", "John J. Durham", "Borromeo Enrique Henriquez"],
    orgs=["Department of Homeland Security"], countries=["El Salvador", "Mexico", "Guatemala"], states=["New York", "Texas"],
    related=[], passing=["FBI, Treasury OFAC, DEA, ATF, U.S. Marshals (no vault notes)", "U.S. Attorney's Offices in other states (members of Joint Task Force Vulcan)", "Migration & Human Smuggling (MS-13's alleged human smuggling; not tied)"])

# --- OIG investigative summaries ------------------------------------------
report("inv170186",
    pdf="Investigative Summary 17-0186_0.pdf", number="Investigative summary 17-0186",
    title="Investigative Summary 17-0186 - Falsified Records and Conflicts of Interest at a USAID Implementer in Africa",
    slug="inv-17-0186", date="2023-07-18", date_disp="Jul 2023, file date", rtype="Investigative summary",
    date_note="The document is undated. The `date` property is the PDF's creation date.",
    to="", frm=OI,
    summary="OIG investigated a tip of bribery, conflicts of interest and procurement fraud under a $4.7 million USAID project in Africa, and that the NGO's leaders hid the allegations and narrowed their internal investigation. OIG found conflicts of interest between the chief of party and consultants, weak segregation of duties, ignored procurement policy, and falsified records used to justify payments.",
    body="""## Outcome
- Criminal prosecution was declined. OIG sent an interim report to the responsible USAID mission in Africa.
- OIG's misconduct findings use the preponderance-of-the-evidence standard.""",
    people_named=[], related=["inv220646"], passing=[])

report("inv220646",
    pdf="Investigative Summary 22-0646_0.pdf", number="Investigative summary 22-0646",
    title="Investigative Summary 22-0646 - MCC Senior Executive Failed to Report Robbery and Extortion",
    slug="inv-22-0646", date="2023-07-18", date_disp="Jul 2023, file date", rtype="Investigative summary",
    date_note="The document is undated. The `date` property is the PDF's creation date.",
    to="", frm=OI,
    summary="A Millennium Challenge Corporation senior executive was robbed of a wallet and personal phone during temporary duty in Kenya. The robbers used compromising photos on the phone to try to extort the executive, who reported none of it to the embassy security officer, MCC, USAID OIG or local police, as Kenya Chief of Mission policy requires.",
    body="""## Outcome
- Criminal prosecution was declined. OIG sent its report to MCC for action. (USAID OIG also oversees MCC.)""",
    people_named=[], countries=["Kenya"],
    related=["inv170186"], passing=["Millennium Challenge Corporation (no vault note)"])

report("liberia",
    pdf="Findings of Improper Use of Nonofficial Electronic Messaging by the USAID Mission to Liberia _ Office of Inspector General.mhtml",
    number="Investigative summary (oig.usaid.gov/node/6509)", url="https://oig.usaid.gov/node/6509",
    title="Investigative Summary - Improper Use of Nonofficial Email by USAID Liberia, Jan 2024",
    slug="inv-liberia-email", date="2024-01-03", date_disp="3 Jan 2024", rtype="Investigative summary",
    to="", frm=OI,
    summary="OIG traced a Yahoo email address on the USAID Liberia Facebook page to the mission itself, which had probably created it to set up the page. USAID policy (ADS 545.3.21.1(c)) bars personal or commercial accounts such as Gmail and Yahoo for official information, so OIG referred possible security and records violations to USAID's Chief Information Security Officer.",
    body="", people_named=[], topics=["Cybersecurity"], social=["Facebook"],
    related=["fisma25"], passing=["Liberia (no vault note)", "Yahoo, Gmail (examples of nonofficial accounts)", "USAID Chief Information Security Officer (not tied)"])

report("psc",
    pdf="INVESTIGATIVE SUMMARY_ Findings of Sexual Misconduct by a USAID Personal Services Contractor _ Office of Inspector General.mhtml",
    number="Investigative summary (oig.usaid.gov/node/8028)", url="https://oig.usaid.gov/node/8028",
    title="Investigative Summary - Sexual Misconduct by a USAID Personal Services Contractor",
    slug="inv-psc-misconduct", date="", date_disp="Undated", rtype="Investigative summary",
    date_note="The page gives no date.",
    to="", frm=OI,
    summary="Acting on a referral from State's Diplomatic Security Service, OIG found that a USAID personal services contractor on temporary duty in Budapest had unwanted sexual contact with a colleague in December 2017, and identified a second victim from 2015. OIG also found a history of possible USAID complacency in handling sexual misconduct allegations.",
    body="""## Outcome
- Criminal prosecution was declined.
- The contractor agreed to resign instead of being terminated and not to reapply to USAID for 10 years.
- USAID said it was adding language to personal services contracts making sexual misconduct grounds for termination for cause.""",
    people_named=[], countries=["Hungary"],
    related=["sea"], passing=[])

report("sea",
    pdf="INVESTIGATIVE SUMMARY_ Findings of sexual exploitation and abuse by a USAID grantee employee in Southern Africa _ Office of Inspector General.mhtml",
    number="Investigative summary (oig.usaid.gov/node/6627)", url="https://oig.usaid.gov/node/6627",
    title="Investigative Summary - Sexual Exploitation and Abuse by a USAID Grantee Employee in Southern Africa, Feb 2024",
    slug="inv-sea-southern-africa", date="2024-02-23", date_disp="23 Feb 2024", rtype="Investigative summary",
    to="", frm=OI,
    summary="OIG corroborated that a community school program facilitator, employed by a grantee on a USAID and PEPFAR program to reduce HIV risk for adolescent girls and young women, impregnated his 13-year-old niece, a program beneficiary. USAID debarred him from federal awards for seven years.",
    body="", people_named=[],
    related=["psc"], passing=["PEPFAR (no vault note)", "Southern Africa (country not named)"])

# --- Fraud alerts and referrals --------------------------------------------
report("bec",
    pdf="Fraud Alert - Business Email Compromise Scheme.pdf", number="Fraud alert, Sep 2023",
    title="Fraud Alert - Business Email Compromise Schemes, Sep 2023",
    slug="alert-bec", date="2023-09-01", date_disp="Sep 2023", rtype="Fraud alert",
    date_note="The alert is dated 'Sept 2023' without a day; the PDF file itself was created on 27 Feb 2023.",
    to="USAID offices, awardees and beneficiaries", frm=OI,
    summary="OIG alert on business email compromise: scammers use hacked or spoofed email to trick USAID awardees and staff into wiring money to new bank accounts. Examples include a fake host-government request under a government-to-government award, spoofed subgrantee emails, and a hacked executive account used to change an awardee's SAM.gov banking details.",
    body="""## Cases OIG cites
- Under a government-to-government award, USAID got an email supposedly from a host-government agency asking it to send project funds to a new account in a third country.
- Beneficiaries got emails from a Gmail account impersonating USAID staff, promising hundreds of thousands of dollars in COVID-19 relief, and text and WhatsApp messages from people posing as U.S. officials seeking personal information.
- A U.S. awardee paid a scammer posing as its overseas subgrantee.
- After malware compromised an awardee executive's email, fraudsters had the finance team change its SAM.gov details, and USAID paid the scammer.

## Red flags and mitigation
- Red flags: emailed requests to change bank details, pressure to act fast, look-alike addresses, odd wording, requests for cryptocurrency or gift cards.
- Mitigation: confirm changes by phone using known numbers, don't click links in unsolicited messages, tighten payment procedures, keep IT security and staff training current.""",
    people_named=[], topics=["Cybersecurity"], social=["WhatsApp"],
    related=[], passing=["Gmail, SAM.gov (named in the examples)"])

report("fx",
    pdf="Situation Alert - Currency Exchange Transactions.pdf", number="Referral memorandum, 27 Sep 2023",
    title="Referral Memo - Currency Exchange Arbitrage in Complex Emergencies, Sep 2023",
    slug="alert-currency-arbitrage", date="2023-09-27", date_disp="27 Sep 2023", rtype="Referral memorandum (situation alert)",
    to="Sarah Charles, Assistant to the Administrator, USAID Bureau for Humanitarian Assistance", frm="USAID OIG (sender's name redacted)",
    summary="OIG update to USAID's humanitarian bureau on currency arbitrage: implementers in complex emergencies such as Syria, Yemen and Libya convert dollars at black-market rates up to 2–10 times the official rate and keep the gains undisclosed. One Yemen implementer kept $461,340 this way, and in another case the gains allegedly went to Ansar Allah (the Houthis).",
    body="""## Cases cited
1. A Yemen implementer paid social-security contributions at the official rate (about 250 rials per dollar) but converted USAID dollars at about 580, keeping $461,340 in undeclared gains.
2. A preliminary inquiry into another Yemen implementer whose arbitrage gains allegedly went to Ansar Allah, a former U.S.-designated terrorist organization.
3. A Lebanon subawardee employee who restated invoices at the official rate of 1,500 pounds per dollar, then exchanged at about 12,500 and kept more than $33,000.
4. A similar complaint in Lebanon.

## Policy gaps
- ADS 303 (Mandatory Reference M15) puts the burden on the implementer's chief of party to ask the Mission Director for exchange procedures. Some Middle East missions had never been asked, did not ban black-market rates, or relied on guidance more than 35 years old.
- Syria, Yemen and Libya have no formally designated Mission Directors, so the rule may never apply there.
- The provision covers only U.S. NGOs and only the first conversion, has no enforcement, and does not require implementers to disclose the rate used on invoices.
- OIG first warned about this in a fraud alert of 7 Apr 2021 and asked BHA to report its actions within 30 days.

## About the document
- It is marked "For Official Use Only" and sensitive law-enforcement material; public release was "to be determined".""",
    people_named=["Sarah Charles"], countries=["Libya"],
    related=["gaza"], passing=["Syria, Yemen, Lebanon (no vault notes)", "Afghanistan, Ethiopia, Iraq, Pakistan, Philippines, Sudan, Ukraine and others (only in USAID's list of designated complex emergencies)", "Foundation for Defense of Democracies (cited research; no vault note)"])

report("gaza",
    pdf="Situational Alert - Diversion and Material Support_0.pdf", number="Fraud awareness alert, Nov 2023",
    title="Fraud Awareness - Diversion of Gaza Aid to Hamas and Other Terrorist Groups, Nov 2023",
    slug="alert-gaza-diversion", date="2023-11-01", date_disp="Nov 2023", rtype="Fraud awareness alert",
    date_note="The alert is dated 'November 2023' without a day.",
    to="UN agencies, NGOs and contractors working in Gaza and the West Bank", frm=OI,
    summary="After the U.S. announced $100 million in humanitarian aid for Gaza and the West Bank on 18 Oct 2023, OIG called the area high-risk for diversion to Hamas and other foreign terrorist organizations, and said it expects prompt reporting of misuse. It cites two earlier False Claims Act settlements over grantees' false anti-terrorism certifications.",
    body="""## Key points
- Diversion patterns OIG has seen where terrorist groups operate: coercion of aid workers, taxes and fees on awardees and beneficiaries, and control over who gets aid and how displacement camps are run.
- Grant applicants must certify they have not given material support to sanctioned entities in the past three years. Settlements cited:
    - *United States v. Norwegian People's Aid* (S.D.N.Y. 2018): over $2 million, for concealing support to Iran, and to Hamas, the PFLP and the DFLP during the award.
    - *United States v. American University of Beirut* (S.D.N.Y. 2017): $700,000, for concealing support to three Hezbollah-linked organizations.
- Risk indicators in nonpermissive environments: vendors limited to those armed groups approve; monitors threatened or accompanied by armed men; resistance to beneficiary checks; pressure to add names to beneficiary lists; beneficiary receipts that look doctored; payments through unlicensed money-transfer agents.""",
    people_named=[],
    related=["wbgvetting", "wbgcash", "fx"], passing=["West Bank and Gaza, Lebanon (no vault notes)", "Iran (as a past recipient of support in the Norwegian People's Aid case)", "Norwegian People's Aid, American University of Beirut (no vault notes)"])

report("ukcoi",
    pdf="Fraud Alert Ukraine Dec 2023.pdf", number="Fraud alert, Dec 2023",
    extra=[("Fraud Alert Ukraine Conflict of Interest Dec 2023 (Ukrainian).pdf", "Ukrainian translation")],
    title="Fraud Alert - Conflicts of Interest in USAID's Ukraine Response, Dec 2023",
    slug="alert-ukraine-coi", date="2023-12-22", date_disp="Dec 2023", rtype="Fraud alert",
    date_note="The alert is dated 'December 2023'. The `date` property is the PDF's creation date.",
    to="USAID grantees and contractors in Ukraine", frm=OI,
    summary="OIG alert, in English and Ukrainian, on undisclosed conflicts of interest in USAID's Ukraine response. A subawardee employee checking cash-assistance eligibility was also a registered beneficiary; a procurement official had a personal relationship with a bidder; and an awardee's quality-control employee also worked for the subawardee being checked.",
    body="""## Detection and mitigation
- All three cases were caught by prime awardees doing due diligence: comparing beneficiary lists with staff lists, reviewing staff and vendor rosters, and visiting sites.
- OIG recommends conflict-of-interest policies with training on reporting to OIG, regular reviews of beneficiary lists and rosters, site visits and inspections, and OIG fraud-awareness briefings (OIGLegAffairs@usaid.gov).

## About the files
- This note covers both the English alert and its Ukrainian translation. Both are embedded below, followed by both texts.""",
    people_named=[], countries=["Ukraine"],
    related=["dbs"], passing=[])

# --- Iraq-Syria investigations dashboards ----------------------------------
DASH_FOOT = """
## About the dashboard
- A quarterly report from USAID OIG's Office of Investigations on its Iraq–Syria complex-crisis work since January 2015: one page of figures, then several pages of case narratives. Figures are cumulative. "Costs avoided" are USAID funds preserved for other uses after OIG referrals, tracked from January 2018.
- The narratives carry over from one dashboard to the next. Only the ones new in this edition are summarized here; the full text is below."""


def dash(key, pdf, period, date, date_disp, stats, cats, new, people, orgs, related, passing):
    alleg, opn, avoided, saved, brief = stats
    rows = "\n".join(f"| {a} | {b} |" for a, b in [("Allegations received", alleg), ("Open cases", opn), ("Costs avoided (since Jan 2018)", avoided), ("Savings and recoveries", saved), ("Fraud-awareness briefings (attendees)", brief)])
    report(key, pdf=pdf, number=f"Investigations dashboard, {period}",
        title=f"USAID OIG Investigations Dashboard - Iraq-Syria Complex Crisis, {period}",
        slug=f"dashboard-{key[3:]}", date=date, date_disp=date_disp, rtype="Investigations dashboard (Iraq–Syria)",
        to="", frm=OI,
        summary=f"Cumulative snapshot of OIG's investigations into Iraq and Syria crisis programs from January 2015: {alleg} allegations, {opn} open cases and {avoided} in costs avoided. Leading item new in this edition: {new[0][0][0].lower() + new[0][0][1:]}.",
        home=f"{alleg} allegations and {opn} open cases. New in this edition: " + "; ".join(h for h, _ in new) + ".",
        body="## Headline figures (cumulative)\n| Measure | Value |\n|---|---|\n" + rows + f"\n\nAllegations by type: {cats}.\n\n## New in this edition\n" + "\n".join(f"- **{h}.** {t}" for h, t in new) + "\n" + DASH_FOOT,
        people_named=people, orgs=orgs, countries=["Iraq", "Jordan", "Turkey"],
        related=related, passing=["Syria, Lebanon (no vault notes)"] + passing)


DPASS = ["UK DFID (predecessor of the UK FCDO; not tied)", "UN agencies (UNDP, WFP, UNHCR and others), Mercy Corps (no vault notes)", "Germany, Egypt (OIG offices in Frankfurt and Cairo)"]
dash("oir1806", "oir_dashboard_June_2018.pdf", "Jan 2015-Jun 2018", "2018-07-01", "1 Jul 2018",
     ("276", "20", "$180,211,689", "$20,185,161", "69 (1,700)"), "fraud 116, theft 64, armed-group involvement or diversion 47, bribery and kickbacks 13, other 36",
     [("USAID bills an NGO $610,782 over a Turkish vendor fraud ring", "A bid-rigging and kickback investigation of four NGOs in southeast Turkey led USAID to bill one NGO $610,782 in May 2018 and debar three people in June."),
      ("27 fired over aid diverted to HTS", "From March to May 2018 an NGO fired 27 people after OIG found its staff in Syria diverted USAID food kits to Hay'at Tahrir al-Sham, a designated terrorist group, and falsified beneficiary lists. USAID had suspended the $44.6 million program in February 2018."),
      ("Fifth Syria Investigations Working Group", "OIG co-hosted it with WFP in Rome in May 2018, with 41 members from 18 donors and international organizations.")],
     ["Tone Skogen"], ["WHO", "European Commission"], ["oir1809"], DPASS + ["Norway, Italy (workshop and meeting venues; no vault notes)"])
dash("oir1809", "oir_dashboard_Sept_2018.pdf", "Jan 2015-Sep 2018", "2018-10-01", "1 Oct 2018",
     ("312", "27", "$184,533,479", "$20,185,161", "77 (2,018)"), "fraud 124, theft 72, armed-group involvement or diversion 51, bribery and kickbacks 15, other 50",
     [("Briefings on armed-group diversion in Syria", "In August and September 2018 OIG briefed senior USAID and State officials, including David M. Satterfield and Brett McGurk, and National Security Council staff on diversions to HTS in Idlib. USAID suspended one implementer's work in HTS-controlled areas, affecting about $4.3 million."),
      ("Outreach to northeast Syria programs", "A July 2018 roundtable with 130 people from 54 implementers, and trips to Amman, Baghdad and Erbil as stabilization programming grew."),
      ("Pharmaceutical bid-rigging debarments", "Two people and four companies were debarred in September 2018 for rigging pharmaceutical tenders on an OFDA Syria cross-border program.")],
     ["David M. Satterfield", "Brett McGurk"], ["National Security Council", "WHO", "European Commission"], ["oir1806", "oir1812"], DPASS + ["Salboud Company, Yara Pharmacy, AlHmouz Pharmacy, Al Muzn for Medical Consumables (debarred companies; no vault notes)"])
dash("oir1812", "oir_dashboard_Dec_2018.pdf", "Jan 2015-Dec 2018", "2019-01-01", "1 Jan 2019",
     ("333", "27", "$184,533,479", "$20,185,161", "82 (2,178)"), "fraud 129, theft 78, armed-group involvement or diversion 54, bribery and kickbacks 17, other 55",
     [("Sixth Syria Investigations Working Group", "Hosted by the European Anti-Fraud Office (OLAF) in Brussels in November 2018, with more than 50 attendees from donors, UN agencies and the World Bank. USAID OIG's Jonathan Schofield gave opening and closing remarks."),
      ("OIG team visits Syria", "A trip in late November and early December 2018 for training, oversight and limited investigative work. Bad weather stopped all planned activities.")],
     ["Jonathan Schofield", "David M. Satterfield", "Brett McGurk"], ["National Security Council", "WHO", "European Commission"], ["oir1809", "oir1903"], DPASS + ["World Bank, Global Fund, IOM, Irish Aid (working-group attendees; not tied)"])
dash("oir1903", "oir-dashboard-Mar-2019.pdf", "Jan 2015-Mar 2019", "2019-03-31", "31 Mar 2019",
     ("358", "28", "$272,473,205", "$20,185,161", "83 (2,188)"), "fraud 137, theft 85, armed-group involvement or diversion 57, bribery and kickbacks 19, other 60",
     [("$87.9 million in northwest Syria programs resumes", "USAID had suspended the programs over terrorist diversion of food aid. It resumed them after adding post-award vetting, more third-party monitoring, risk-mitigation plans and restrictive award language, and after Treasury's OFAC issued a license in November 2018.")],
     ["Jonathan Schofield", "David M. Satterfield", "Brett McGurk"], ["National Security Council", "WHO", "European Commission"], ["oir1812", "oir1906"], DPASS + ["Treasury OFAC (no vault note)", "World Bank (working-group attendee; not tied)"])
dash("oir1906", "oir-dashboard-June-2019.pdf", "Jan 2015-Jun 2019", "2019-06-30", "30 Jun 2019",
     ("372", "27", "$272,473,205", "$20,562,187", "87 (2,309)"), "fraud 142, theft 86, armed-group involvement or diversion 60, bribery and kickbacks 19, other 65",
     [("Two debarred over falsified documents", "In March 2019 USAID debarred two former staff of the Jordan Health Aid Society, an International Medical Corps subawardee in southern Syria, for three years. Its finance manager faked payment vouchers and contracts for nonexistent hospital jobs, and its transport manager faked beneficiary lists and stole or diverted relief kits.")],
     ["Muhammed Abdel Raheem Tabib", "Mahmoud Abdallah Mahmoud", "Jonathan Schofield", "David M. Satterfield", "Brett McGurk"], ["National Security Council", "WHO", "European Commission"], ["oir1903"], DPASS + ["Jordan Health Aid Society, International Medical Corps (no vault notes)", "World Bank (working-group attendee; not tied)"])


# ---------------------------------------------------------------------------
# USAID OIG reports harvested from oig.usaid.gov: USAID, fiscal years 2020-2027 (_Sources/Scripts/harvest_oig.py).
# Curated details are in oig_fy2020_2024.py and oig_fy2025_2027.py; dates, files and report pages come from the harvest inventory.
import csv  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oig_fy2020_2024 as HV  # noqa: E402
import oig_fy2025_2027 as HV2  # noqa: E402

ENTRIES = {**HV.E, **HV2.E}

INVENTORY = os.path.join(SDIR, "oig_inventory.csv")
HARVEST = []  # keys of harvested reports, in inventory order
RELS = {}  # harvested key -> extra related reports from the entries
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
TIE_FOLDER = {"People": "people", "Organizations": "orgs", "Countries": "countries", "Topics": "topics", "Media": "media",
              "States": "states", "Social Media": "social", "Financial Institutions": "fin"}


def h_slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def pdftotext(path, *args):
    """pdftotext output; paths over Windows' 260-character limit are copied to a temp file first."""
    import shutil, tempfile
    tmp = None
    if len(os.path.abspath(path)) >= 250:
        fd, tmp = tempfile.mkstemp(suffix=".pdf")
        os.close(fd)
        shutil.copyfile(path, tmp)
    try:
        return subprocess.run(["pdftotext", "-enc", "UTF-8", *args, tmp or path, "-"], capture_output=True).stdout.decode("utf-8", "replace")
    finally:
        if tmp:
            os.remove(tmp)


def h_memo(path):
    """Addressee and sender from the cover memo (TO: ... FROM: ... SUBJECT:)."""
    out = pdftotext(path, "-l", "8")
    t = re.sub(r"\s+", " ", out)
    m = re.search(r"\bTO:\s*(.*?)\s*FROM:\s*(.*?)\s*SUBJECT:", t)
    if not m:
        return "", ""
    clean = lambda x: re.sub(r"\s*/s/\s*", "", re.sub(r"\bDATE:.*$", "", x)).strip(" ,;")
    return clean(m.group(1)), clean(m.group(2))


def h_series(title):
    """Series name for linking a report to its neighbors: the title without years and quarters."""
    t = re.sub(r"^[0-9A-Z]-[0-9A-Z]{3}-\d{2}-\d{3}-[A-Z] - ", "", title)
    t = re.sub(r",? (FY \d{4}( and \d{4})?|[A-Z][a-z]{2}-[A-Z][a-z]{2} \d{4})$", "", t)
    return t if t != title or re.search(r"FY \d{4}|\d{4}$", title) else None


def load_harvest():
    if not os.path.exists(INVENTORY):
        return
    rows = [r for r in csv.DictReader(open(INVENTORY, encoding="utf-8")) if r["status"] == "downloaded"]
    pages = {}
    for r in rows:
        pages.setdefault(r["page_url"], []).append(r)
    units = []
    for url, rs in pages.items():
        if url.endswith("/node/7103"):  # a combined page; every file on it is also on its own report page
            continue
        rel = lambda r: r["local_path"].split("_Sources/OIG Reports/", 1)[1]
        if url.endswith("/node/6743"):  # six separate ARPA audit reports share one page
            for r in rs:
                no = re.match(r"(4-936-24-00\d-U)", os.path.basename(r["local_path"])).group(1)
                units.append((no, dict(r, report_no=no), rel(r), [], []))
            continue
        briefs = [r for r in rs if re.search(r"brief", os.path.basename(r["local_path"]), re.I)]
        mains = sorted([r for r in rs if r not in briefs], key=lambda r: (bool(re.search(r"_\d+\.pdf$", r["local_path"], re.I)), r["local_path"]))
        m = mains[0]
        units.append((m["report_no"] or os.path.basename(m["local_path"]), m, rel(m), [(rel(b), "Report in brief") for b in briefs],
                      [rel(r) for r in mains[1:]]))
    folders = {}
    for folder in FOLDERS:
        for f in os.listdir(os.path.join(VAULT, folder)):
            if f.endswith(".md"):
                folders.setdefault(f[:-3], folder)
    missing = set()
    for key, inv, pdf, extra, versions in units:
        d = ENTRIES.get(key)
        if d is None:
            raise SystemExit(f"No entry in oig_fy2020_2024.py or oig_fy2025_2027.py for {key}")
        no = inv["report_no"]
        if not no and int(inv["fiscal_year"]) >= 2025:  # a report page listed without its number (3-000-25-001-U)
            m = re.match(r"([0-9A-Z]-[0-9A-Z]{3}-\d{2}-\d{3}-[A-Z])", os.path.basename(pdf))
            no = m.group(1) if m else ""
        title = f"{no} - {d['short']}" if no else d["short"]
        dt = __import__("datetime").datetime.strptime(inv["date"], "%b %d, %Y").date()
        to, frm = d["to"], d["frm"]
        if not (to and frm):
            mto, mfrm = h_memo(os.path.join(SDIR, pdf))
            to, frm = to or mto, frm or mfrm
        ties = {v: [] for v in TIE_FOLDER.values()}
        for n in d["ties"]:
            if n not in folders:
                missing.add(n)
                continue
            ties[TIE_FOLDER[folders[n]]].append(n)
        body = ""
        if d["findings"]:
            body = "## Findings\n" + "\n".join(f"- {x}" for x in d["findings"])
        oco = inv["section"].startswith("Overseas")
        k = "h-" + h_slug(key)
        report(k, pdf=pdf, number=no or "None (Lead IG report)", title=title, slug=h_slug(no) if no else h_slug(d["short"].replace("Lead IG Report - ", "lig-").replace("Special IG Report - ", "sig-")),
               date=dt.isoformat(), date_disp=f"{dt.day} {MONTHS[dt.month - 1]} {dt.year}", rtype=d["rtype"], to=to or "Not stated",
               frm=frm or "Not stated", summary=d["summary"], body=body, url=inv["page_url"], extra=extra, versions=versions,
               issuer="Lead IG agencies (DoD, State and USAID OIGs)" if oco else None, passing=d["passing"],
               people_named=d["people_named"], fiscal_year=int(inv["fiscal_year"]), section=inv["section"], site_title=inv["title"], **ties)
        assert k not in HARVEST, f"duplicate key {k}"
        HARVEST.append(k)
        if d.get("rel"):
            RELS[k] = d["rel"]
    if missing:
        raise SystemExit(f"oig_fy20xx entries tie to notes that don't exist: {sorted(missing)}")
    # link each report to the previous and next report in its series (FISMA, financial statements, a Lead IG operation ...)
    series = {}
    for k in HARVEST:
        s = h_series(R[k]["title"])
        if s:
            series.setdefault(s, []).append(k)
    for ks in series.values():
        ks.sort(key=lambda k: R[k]["date"])
        for i, k in enumerate(ks):
            R[k]["related"] = [x for x in (ks[i - 1] if i else None, ks[i + 1] if i + 1 < len(ks) else None) if x]
    # extra links named in the entries (`rel`): harvested keys or curated keys, made in both directions
    for k, rel in RELS.items():
        for x in rel:
            x = x if x in R else "h-" + h_slug(x)
            assert x in R, f"{k}: rel {x} is not a report"
            for a, b in ((k, x), (x, k)):
                if b not in R[a]["related"]:
                    R[a]["related"].append(b)


load_harvest()


ORDER = sorted(R, key=lambda k: R[k]["date"] or "9999")


# ---------------------------------------------------------------------------
def pdftext(pdf):
    out = pdftotext(pdf)
    pages = out.split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    return pages


def mhtml_text(path):
    """Article text of a saved web page: decode the HTML part, strip markup and site chrome."""
    import email, html
    from email import policy
    msg = email.message_from_binary_file(open(path, "rb"), policy=policy.default)
    h = next(p.get_payload(decode=True).decode("utf-8", "replace") for p in msg.walk() if p.get_content_type() == "text/html")
    h = re.sub(r"<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<(br|/p|/div|/h\d|/li|/tr|/section|/article)[^>]*>", "\n", h, flags=re.I)
    h = re.sub(r"<li[^>]*>", "\n- ", h, flags=re.I)
    h = html.unescape(re.sub(r"<[^>]+>", " ", h))
    lines = [re.sub(r"[ \t\u00a0]+", " ", l).strip() for l in h.splitlines()]
    lines = [l for l in lines if l and l not in ("-", "Share", "Facebook", "X", "LinkedIn", "Email", "Breadcrumb")]
    if "Press Releases" in lines:                      # justice.gov
        lines = lines[lines.index("Press Releases") + 1:]
    elif "Search" in lines:                            # oig.usaid.gov: content follows the search box
        lines = lines[len(lines) - lines[::-1].index("Search"):]
    for end in ("Related Content", "Browse by Topic"):
        if end in lines:
            lines = lines[:lines.index(end)]
    while lines and lines[-1] == "Recommendations":
        lines.pop()
    return ["\n\n".join(lines)]


def source_text(name):
    path = os.path.join(SDIR, name)
    return mhtml_text(path) if name.lower().endswith(".mhtml") else pdftext(path)


def clean_text(pg):
    txt = "\n".join(l.strip() for l in pg.splitlines())
    txt = re.sub(r"\n{3,}", "\n\n", txt).strip()
    txt = txt.replace("[[", "[ [").replace("]]", "] ]")
    return re.sub(r"(?m)^([#>|=\-*+]|\d+[.)] )", r"\\\1", txt)


def folder_of(name):
    for folder in FOLDERS:
        if os.path.exists(os.path.join(VAULT, folder, name + ".md")):
            return folder
    raise SystemExit(f"No vault note named {name!r}")


def topic_alias(name):
    m = re.search(r"^# 🟣 (.+)$", open(os.path.join(VAULT, "Topics", name + ".md"), encoding="utf-8").read(), re.M)
    return m.group(1) if m else name


def link(name, folder, alias=None):
    return f"[[{name}|{EMOJI[folder]} {alias or name}]]"


def esc(s):
    return s.replace("|", "\\|")


def write_notes():
    for k in ORDER:
        r = R[k]
        web = r["pdf"].lower().endswith(".mhtml")
        r["pages_text"] = source_text(r["pdf"])
        r["extra_text"] = [(f, label, source_text(f)) for f, label in r["extra"]]
        full = re.sub(r"\s+", " ", " ".join(r["pages_text"]))
        if re.search(STATE_PAT, full) and "State Department" not in r["orgs"]:
            r["orgs"] = ["State Department"] + r["orgs"]
        quarterly = k.startswith(("oesq", "oirq", "oarq"))
        fm = {
            "cssclasses": ["type-oig"], "type": "oig-report", "title": r["title"],
            "full_title": r["site_title"].replace(" Overseas Contingency Operations", "").strip() if r.get("site_title") else None,
            "date": r["date"], "date_note": r.get("date_note"),
            "report_type": r["rtype"], "report_number": r["number"],
            "issued_by": r.get("issuer") or ("Lead IG agencies (DoW, State and USAID OIGs)" if quarterly else "USAID Office of Inspector General"),
            "addressed_to": r["to"], "from": r["frm"]}
        fm.update({prop: [f"[[{x}]]" for x in r[key]] for _, key, prop in TIE_KEYS if r[key] or key in ("orgs", "countries", "topics", "media")})
        fm.update({
            "people_named": r["people_named"], "related_oig_reports": [f"[[{R[x]['title']}]]" for x in r["related"]],
            "source_file": SREL + r["pdf"], "source_url": r.get("url"),
            "companion_files": [SREL + f for f, _ in r["extra"]] or None,
            "other_versions": [SREL + f for f in r["versions"]] or None,
            "fiscal_year": r.get("fiscal_year"),
            "pages": None if web else len(r["pages_text"]) + sum(len(x[2]) for x in r["extra_text"]),
            "text_extraction": "Saved web page (MHTML), article text" if web else "PDF text layer (pdftotext)",
            "tags": ["oig-reports", f"oig/{r['slug']}"] + ([f"oig-fy{r['fiscal_year']}"] if r.get("fiscal_year") else []),
            "compiled": HARVEST_COMPILED if r.get("fiscal_year") else COMPILED,
        })
        out = ["---"] + [f"{a}: {json.dumps(b, ensure_ascii=False)}" for a, b in fm.items() if b not in ("", None)] + ["---", ""]
        npages = len(r["pages_text"]) + sum(len(x[2]) for x in r["extra_text"])
        out += [f"# 🔍 {r['title']}", "", f"> {r['summary']}", "", "| Field | Value |", "|---|---|",
                f"| Date | {r['date_disp']} |", f"| Report type | {esc(r['rtype'])} |", f"| Report number | {esc(r['number'])} |"]
        if r.get("site_title"):
            out.append(f"| Full title | {esc(r['site_title'].replace(' Overseas Contingency Operations', '').strip())} |")
        if r["to"]:
            out.append(f"| To | {esc(r['to'])} |")
        out.append(f"| From | {esc(r['frm'])} |")
        if r.get("date_note"):
            out.append(f"| Date note | {esc(r['date_note'])} |")
        out.append(f"| Original file | [[{SREL}{r['pdf']}\\|{os.path.basename(r['pdf'])}]] |")
        for f, label, _ in r["extra_text"]:
            out.append(f"| {label} | [[{SREL}{f}\\|{os.path.basename(f)}]] |")
        if r["versions"]:
            out.append("| Other versions | " + ", ".join(f"[[{SREL}{f}\\|{os.path.basename(f)}]]" for f in r["versions"])
                       + " (the same report, posted again) |")
        if r.get("fiscal_year"):
            out.append(f"| Fiscal year | {r['fiscal_year']} (as tagged on oig.usaid.gov) |")
        if r.get("url"):
            out.append(f"| Source page | {r['url']} |")
        if not web:
            out.append(f"| Pages | {npages} |")
        out += [f"| Tag | `#oig/{r['slug']}` |", ""]
        if r["body"].strip():
            out.append(r["body"].rstrip())
        if r["people_named"]:
            out += ["", "## People named", "No vault notes exist for these people; they are listed here for search.", "", ", ".join(r["people_named"])]
        out += ["", "## Ties to vault notes", f"Each linked note is tagged `#oig/{r['slug']}` and lists this report in its OIG reports section.", ""]
        for label, key, _ in TIE_KEYS:
            if r[key]:
                names = ", ".join(link(x, folder_of(x), topic_alias(x) if key == "topics" else None) for x in r[key])
                out.append(f"**{label}:** {names}  ")
        if r["related"]:
            out.append("**Related OIG reports:** " + ", ".join(link(R[x]["title"], "OIG Reports") for x in r["related"]) + "  ")
        if r["passing"]:
            out += ["", "## Passing mentions (not tagged)"] + [f"- {p}" for p in r["passing"]]
        if web:
            out += ["", "## Original document", "A saved web page (MHTML). Obsidian can't display it; open the file in a browser"
                    + (f", or see the source page: {r['url']}" if r.get("url") else "") + ".", "", "## Extracted text", "", clean_text(r["pages_text"][0]), ""]
        else:
            out += ["", "## Original document", f"![[{SREL}{r['pdf']}#height=700]]"]
            for f, label, _ in r["extra_text"]:
                out += ["", f"**{label}**", "", f"![[{SREL}{f}#height=700]]"]
            out += ["", "## Extracted text", ""]
            for i, pg in enumerate(r["pages_text"], 1):
                out += [f"**— Page {i} —**", "", clean_text(pg), ""]
            for f, label, pages in r["extra_text"]:
                out += [f"### {label}", ""]
                for i, pg in enumerate(pages, 1):
                    out += [f"**— Page {i} —**", "", clean_text(pg), ""]
        open(os.path.join(ODIR, r["title"] + ".md"), "w", encoding="utf-8", newline="\n").write("\n".join(out).rstrip() + "\n")


# ---------------------------------------------------------------------------
def split_note(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1).split("\n"), text[m.end():]


def drop_key(fm, key):
    """Remove a frontmatter key, including the "  - " items of a block list."""
    out, skip = [], False
    for l in fm:
        if l.startswith(key + ":"):
            skip = True
            continue
        if skip and l.startswith("  - "):
            continue
        skip = False
        out.append(l)
    return out


def update_entity(path, keys):
    text = open(path, encoding="utf-8").read()
    fm, body = split_note(text)
    fm = drop_key(fm, "oig_reports")
    for i, l in enumerate(fm):
        if l.startswith("tags:"):
            block = l.strip() == "tags:"  # Obsidian rewrites properties it edits as block lists
            j = i + 1
            if block:
                while j < len(fm) and fm[j].startswith("  - "):
                    j += 1
                old = [x[4:].strip().strip('"') for x in fm[i + 1:j]]
            else:
                old = json.loads(l[5:].strip())
            tags = [t for t in old if not t.startswith("oig/")]
            if keys:
                tags += [f"oig/{R[k]['slug']}" for k in keys]
            new = (["tags:"] + [f"  - {t}" for t in tags]) if block else ["tags: " + json.dumps(tags, ensure_ascii=False)]
            fm[i:j if block else i + 1] = new
            break
    body = re.sub(r"\n## OIG reports\n.*?(?=\n## |\Z)", "", body, flags=re.S).rstrip() + "\n"
    if keys:
        idx = next((i for i, l in enumerate(fm) if l.startswith("compiled:")), len(fm))
        fm.insert(idx, "oig_reports: " + json.dumps([f"[[{R[k]['title']}]]" for k in keys], ensure_ascii=False))
        sec = ["", "## OIG reports", ""] + [f"- {R[k]['date_disp']} · {link(R[k]['title'], 'OIG Reports')} — {R[k]['rtype']}" for k in keys]
        body = body + "\n".join(sec) + "\n"
    open(path, "w", encoding="utf-8", newline="\n").write("---\n" + "\n".join(fm) + "\n---\n" + body)


def replace_section(text, heading, new, before):
    pat = re.compile(rf"\n## {re.escape(heading)}\n.*?(?=\n## |\Z)", re.S)
    if pat.search(text):
        return pat.sub(lambda m: "\n" + new.rstrip("\n") + "\n", text, count=1)
    i = text.index(f"\n## {before}\n")
    return text[:i] + "\n" + new.rstrip("\n") + "\n" + text[i:]


GROUPS = [("Transition and closeout", ["keylessons", "severance", "sudan", "assets", "phassets", "thassets", "interest"]),
          ("Monitoring, vetting and audits of foreign assistance", ["wbgvetting", "wbgcash", "nfa", "g2g", "tpm", "dbs"]),
          ("USAID finances and compliance", ["travel", "piia25", "fs26", "fisma25", "fisma"]),
          ("Quarterly reports to Congress (Lead IG and Special IG)", ["oesq2", "oesq3", "oirq2", "oirq3", "oarq2", "oarq3"]),
          ("Fraud alerts and referrals (2023)", ["bec", "fx", "gaza", "ukcoi"]),
          ("OIG investigative summaries (2023–2024)", ["inv170186", "inv220646", "liberia", "sea", "psc"]),
          ("Prosecutions and settlements: Justice Department press releases (2022–2024)", ["vent", "pci", "souktel", "grahamplea", "okppp", "mdppp", "ms13", "grahamsent"]),
          ("Iraq–Syria investigations dashboards (2018–2019)", ["oir1806", "oir1809", "oir1812", "oir1903", "oir1906"])]
ORIG = [k for k in R if k not in HARVEST]  # the 29-30 Nov 2026 set
assert sorted(k for _, ks in GROUPS for k in ks) == sorted(ORIG), set(ORIG) ^ {k for _, ks in GROUPS for k in ks}
# harvested reports: one group per listing and fiscal year
HGROUPS = []
for _sec, _lab in (("Audits and memos", "Audits and memos"), ("Overseas contingency operations", "Lead IG reports and oversight plans")):
    for _fy in range(2020, 2028):
        _ks = sorted([k for k in HARVEST if R[k]["section"] == _sec and R[k]["fiscal_year"] == _fy], key=lambda k: R[k]["date"])
        if _ks:
            HGROUPS.append((f"{_lab}, FY{_fy}", _ks))


def n_files(keys=None):
    return sum(1 + len(R[k]["extra"]) for k in (ORIG if keys is None else keys))


def home_section():
    lines = ["## OIG reports",
             f"{len(ORIG)} documents from or about the USAID Office of Inspector General ({n_files()} files in `_Sources/OIG Reports/`), added 29–30 Nov 2026. "
             "Most are from 2026 and cover USAID after its functions moved to the State Department on 1 Jul 2025: audits, evaluations, advisories and six quarterly Lead IG and Special IG reports to Congress. "
             "The rest are earlier investigative material from 2018–2024: Iraq–Syria investigations dashboards, fraud alerts, investigative summaries and Justice Department press releases on cases OIG worked. "
             "Each has a 🔍 note with a summary, ties to vault notes, the original document and its full text. Tied notes carry an `#oig/...` tag.", ""]
    for label, keys in GROUPS:
        lines.append(f"**{label}**")
        for k in sorted(keys, key=lambda x: R[x]["date"] or "9999"):
            # first sentence; "U.S." and similar abbreviations don't end one
            first = R[k].get("home") or re.split(r"(?<=[a-z0-9)\]]\.)\s(?=[A-Z])", R[k]["summary"])[0]
            lines.append(f"- {link(R[k]['title'], 'OIG Reports')} ({R[k]['date_disp']}): {first}")
        lines.append("")
    if HARVEST:
        late = [k for k in HARVEST if R[k]["fiscal_year"] >= 2025]
        lines += ["### USAID OIG reports, FY2020–2027 (from oig.usaid.gov)",
                  f"{len(HARVEST)} reports ({n_files(HARVEST)} files) downloaded from oig.usaid.gov on 6 Dec 2026: every USAID report the site tags "
                  "with fiscal years 2020–2027 in its audit and overseas-contingency listings, except those already in the group above. "
                  f"{len(HARVEST) - len(late)} are from FY2020–2024: performance audits, the annual financial "
                  "statement, FISMA, charge card and improper payment audits, COVID-19 cost audits, and the Lead IG quarterly reports and oversight "
                  "plans for Afghanistan, Iraq and Syria, Africa, the Philippines and Ukraine. "
                  f"{len(late)} are from FY2025–2027 (October 2024 to December 2026): twelve Ukraine incurred-cost audits, performance audits from "
                  "West Africa to Pakistan, the FY 2024 and FY 2025 financial statements, asset disposition in El Salvador and Ukraine, and the "
                  "Lead IG reports up to mid-2025. Each note has a summary, findings, ties, the PDF and "
                  "its full text, and links to the previous and next report in its series. Search `tag:#oig-fy2020` … `tag:#oig-fy2027`.", ""]
        for label, keys in HGROUPS:
            lines.append(f"**{label} ({len(keys)})**")
            lines.append(" · ".join(link(R[k]["title"], "OIG Reports", re.sub(r"^Lead IG Report - ", "", R[k]["title"])) for k in keys))
            lines.append("")
    return "\n".join(lines)


def readme_section(tied):
    cnt = {label: len(keys) for label, keys in GROUPS}
    web = sum(R[k]["pdf"].lower().endswith(".mhtml") for k in ORIG)
    first4 = sum(list(cnt.values())[:3])
    hv = harvest_readme()
    return f"""## OIG reports group
- `_Sources/OIG Reports/` holds {n_files()} files from or about the USAID Office of Inspector General ({n_files() - web} PDFs and {web} saved web pages), added on 29–30 Nov 2026. `OIG Reports/` holds their {len(ORIG)} 🔍 notes (lime, `{COLOR}`). The documents are not part of the USAID release:
    - {first4} audits, evaluations, management advisories, information briefs and memos from 2026, addressed to the official performing the duties of Administrator
    - 6 quarterly reports to Congress from the Lead IG agencies (DoW, State and USAID OIGs): Operation Enduring Sentinel (Afghanistan), Operation Inherent Resolve (Iraq and Syria) and Operation Atlantic Resolve (Ukraine), each for Jan–Mar and Apr–Jun 2026
    - {cnt["Fraud alerts and referrals (2023)"]} fraud alerts and referral memos from 2023. The Ukraine conflict-of-interest alert and its Ukrainian translation share one note.
    - {cnt["OIG investigative summaries (2023–2024)"]} OIG investigative summaries from 2023–2024
    - {cnt["Prosecutions and settlements: Justice Department press releases (2022–2024)"]} Justice Department press releases (2022–2024) on cases USAID OIG investigated or supported
    - {cnt["Iraq–Syria investigations dashboards (2018–2019)"]} quarterly Iraq–Syria investigations dashboards, June 2018 to June 2019
- Each note has a summary, the key findings or case facts, who the document is addressed to and from, the people it names, ties to vault notes, the original document and its full extracted text. PDFs are embedded. Saved web pages (.mhtml) can't be displayed in Obsidian, so their notes give the source URL and the article text. The summaries were written by Claude from the documents and can contain mistakes; check the original before quoting.
- Dates: the quarterly reports' files state no release date, so their `date` is the last day of the period. Documents dated only by month use the first of the month, or the PDF's creation date where that falls in the month. The two numbered investigative summaries are undated and use the PDF's creation date. One web page is undated. A `date_note` property explains each case.
- Press releases about people charged with crimes describe charges, not convictions, and say so.
- Ties are curated per document from the text, and only where a vault note already exists. {tied} notes are tied, including U.S. state, social media and financial institution notes. The State Department is tied wherever a document discusses it. Countries and organizations without a vault note (Syria, Lebanon, Yemen, Israel, West Bank and Gaza, Liberia, Mozambique, South Africa, World Learning, Project Concern International and others) are listed under "Passing mentions", as are incidental matches.
- No people notes were created. None of the people named had a vault note, so each note lists them under "People named".
- Each tied note has an `oig_reports` property, an `#oig/<slug>` tag and an "OIG reports" section.
- `_Sources/Scripts/add_oig.py` builds all of this and is safe to re-run. It also updates Home, this section, the color key, the CSS snippet and the graph color group. Run it after the other `add_*.py` scripts, because some of them rewrite the notes it adds sections to.
{hv}"""


def harvest_readme():
    if not HARVEST:
        return ""
    files = n_files(HARVEST) + sum(len(R[k]["versions"]) for k in HARVEST)
    by = {label: len(keys) for label, keys in HGROUPS}
    audits = sum(v for k, v in by.items() if k.startswith("Audits"))
    tied = {n for k in HARVEST for _, key, _ in TIE_KEYS for n in R[k][key]}
    late = sum(R[k]["fiscal_year"] >= 2025 for k in HARVEST)
    return f"""
### USAID OIG reports, FY2020–2027 (added 6 Dec 2026)
- {len(HARVEST)} more notes, from {files} PDFs that `_Sources/Scripts/harvest_oig.py` downloaded from oig.usaid.gov on 6 Dec 2026: every file the site lists for USAID (organization filter) with fiscal years 2020–2027 in its "Audits and memos" ({audits} reports) and "Overseas contingency operations" ({len(HARVEST) - audits} reports) listings. Only PDF and Excel files were collected; there were no Excel files. The PDFs are in `_Sources/OIG Reports/FY2020/` … `FY2027/`, and `_Sources/OIG Reports/oig_inventory.csv` lists every file with its date, report number, title, source page, size and SHA-256.
- One note per report page. "Report in brief" PDFs are companion files on the same note. Pages that posted the same report twice (`_0`, `_1` …) keep one copy as the original and list the other under "Other versions". A combined page of twelve COVID-19 cost audits was skipped, because each audit also has its own page; a page holding six separate ARPA audits gives six notes.
- Dates are the dates on oig.usaid.gov. Fiscal years are the site's tags, so a few reports fall just outside the October–September year of their date. Notes carry `fiscal_year` and an `#oig-fy20xx` tag.
- To and From come from each report's cover memo; Lead IG reports are addressed to Congress. Summaries and findings were written by Claude from each report's memo, summary and key passages, not from a full reading; check the original before quoting.
- Ties are curated per report: the organizations, people and topics a report is about, and the countries it covers (other countries it names are picked up by `add_countries.py` under "Mentioned in"). {len(tied)} vault notes are tied, including people who sent, received or are named in the reports (administrators, assistant administrators and the inspectors general). Implementers without a vault note (World Vision, Catholic Relief Services, Save the Children, Abt Associates and others) are listed under "Passing mentions".
- Each report links to the previous and next report in its series (the annual FISMA, financial statement, charge card and improper payment audits, and each Lead IG operation), through `related_oig_reports`.
- FY2025–2027 ({late} notes) was a second pass, run with `harvest_oig.py list --fy 2025,2026,2027`. Fiscal years 2025–2027 cover October 2024 to the date of the harvest. Reports already in the group above (the 2026 audits and Lead IG reports added on 29–30 Nov 2026) were not downloaded again: 9 matched by report number and 6 were identical files. Two Lead IG report pages (Atlantic Resolve and Inherent Resolve, Apr–Jun 2025) had no PDF on the site, so those quarters have no note. These notes also link to related notes in the 2026 group, such as the FY 2026 financial statements and the other asset-disposition audits.
- The details are in `_Sources/Scripts/oig_fy2020_2024.py` and `oig_fy2025_2027.py`; `add_oig.py` reads them with the inventory.
"""


def update_home_readme(tied_count):
    p = os.path.join(VAULT, "Home.md")
    t = open(p, encoding="utf-8").read()
    t = re.sub(r"\n- 🔍 OIG reports \(\d+\)", "", t)
    t = t.replace("- 📑 Reports (9)\n", f"- 📑 Reports (9)\n- 🔍 OIG reports ({len(R)})\n", 1)
    t = replace_section(t, "OIG reports", home_section(), "Media")
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    p = os.path.join(VAULT, "README.md")
    t = open(p, encoding="utf-8").read()
    t = t.replace(" · 🔍 OIG reports", "").replace("📑 Reports · ", "📑 Reports · 🔍 OIG reports · ", 1)
    t = replace_section(t, "OIG reports group", readme_section(tied_count), "Media group")
    open(p, "w", encoding="utf-8", newline="\n").write(t)


def update_css_graph():
    p = os.path.join(VAULT, ".obsidian", "snippets", "type-colors.css")
    css = open(p, encoding="utf-8").read()
    if ".type-oig" not in css:
        c = COLOR
        css = css.rstrip() + f"""

/* OIG reports (lime) */
.type-oig {{ --tc: {c}; }}
.type-oig .inline-title,
.type-oig h1, .type-oig h2, .type-oig h3,
.type-oig .cm-header {{ color: {c}; }}
.type-oig h1, .type-oig h2 {{ border-bottom: 2px solid {c}55; padding-bottom: 2px; }}
.type-oig blockquote, .type-oig .cm-quote {{ border-left: 4px solid {c}; }}
.type-oig th {{ background: {c}22; border-bottom: 2px solid {c}; }}
.type-oig .metadata-container {{ border-left: 4px solid {c}; padding-left: 8px; }}
.nav-folder-title[data-path="OIG Reports"] .nav-folder-title-content {{ color: {c}; font-weight: 600; }}
.nav-file-title[data-path^="OIG Reports/"] {{ border-left: 3px solid {c}; border-radius: 0; }}
.nav-file-title[data-path^="OIG Reports/"] .nav-file-title-content {{ color: {c}; }}
"""
        open(p, "w", encoding="utf-8", newline="\n").write(css)
    p = os.path.join(VAULT, ".obsidian", "graph.json")
    g = json.load(open(p, encoding="utf-8"))
    q = 'path:"OIG Reports"'
    if not any(x.get("query") == q for x in g.get("colorGroups", [])):
        g.setdefault("colorGroups", []).append({"query": q, "color": {"a": 1, "rgb": int(COLOR[1:], 16)}})
        open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(g, indent=2))


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    write_notes()
    ties = {}
    for k in ORDER:
        for name in [n for _, key, _ in TIE_KEYS for n in R[k][key]]:
            ties.setdefault(name, []).append(k)
    seen = set()
    for folder in FOLDERS:
        for f in os.listdir(os.path.join(VAULT, folder)):
            if not f.endswith(".md"):
                continue
            name, p = f[:-3], os.path.join(VAULT, folder, f)
            if name in ties or "oig_reports:" in open(p, encoding="utf-8").read().split("\n---", 1)[0]:
                update_entity(p, sorted(ties.get(name, []), key=lambda k: R[k]["date"]))
                seen.add(name)
    missing = set(ties) - seen
    if missing:
        raise SystemExit(f"Missing notes: {missing}")
    update_home_readme(len(ties))
    update_css_graph()
    print(json.dumps({"notes": [R[k]["title"] for k in ORDER], "ties": {n: len(v) for n, v in sorted(ties.items())}}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
