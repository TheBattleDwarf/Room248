"""Add the USAID OIG reports in OIG Reports/ to the vault.

Creates one 🔍 note per PDF in OIG Reports/, then ties each report to existing
vault notes (oig_reports property, #oig/<slug> tag, "OIG reports" section).
Also updates Home, README, the type-colors CSS snippet and the graph color
groups. Safe to re-run: earlier OIG additions are removed first. Needs
pdftotext (Poppler) on PATH.

Run it after the other add_*.py scripts, because some of them rewrite the
notes this script adds sections to.

Usage: python -I add_oig.py <vault folder>
"""
import json, os, re, subprocess, sys

VAULT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", ".."))
ODIR = os.path.join(VAULT, "OIG Reports")
COMPILED = "2026-11-29"
COLOR = "#84cc16"
EMOJI = {"People": "🔴", "Organizations": "🔵", "Countries": "🟢", "Topics": "🟣", "Media": "📰", "OIG Reports": "🔍"}
STATE_PAT = r"Department of State|State Department|\(State\)"

R = {}


def report(key, **kw):
    kw["key"] = key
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
    related=["fs26"], passing=[])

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
    related=["oarq2", "tpm"], passing=["Netherlands, Slovakia, Hungary, Bulgaria, Moldova, Belarus and others (exercises, aid flows)", "U.S. International Development Finance Corporation, World Bank (funding tables)"])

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
    related=["oarq3", "tpm"], passing=["Netherlands, Slovakia, Hungary, Lithuania, United Kingdom and others", "Media outlets cited in endnotes (Reuters, Associated Press, Politico and others)"])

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
    related=["keylessons", "interest"], passing=["South Africa and the other Southern Africa countries (no vault notes)"])

ORDER = sorted(R, key=lambda k: R[k]["date"])


# ---------------------------------------------------------------------------
def pdftext(pdf):
    out = subprocess.run(["pdftotext", "-enc", "UTF-8", pdf, "-"], capture_output=True).stdout.decode("utf-8", "replace")
    pages = out.split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    return pages


def clean_text(pg):
    txt = "\n".join(l.strip() for l in pg.splitlines())
    txt = re.sub(r"\n{3,}", "\n\n", txt).strip()
    txt = txt.replace("[[", "[ [").replace("]]", "] ]")
    return re.sub(r"(?m)^([#>|=\-*+]|\d+[.)] )", r"\\\1", txt)


def folder_of(name):
    for folder in ["People", "Organizations", "Countries", "Topics", "Media"]:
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
        r["pages_text"] = pdftext(os.path.join(ODIR, r["pdf"]))
        full = re.sub(r"\s+", " ", " ".join(r["pages_text"]))
        if re.search(STATE_PAT, full) and "State Department" not in r["orgs"]:
            r["orgs"] = ["State Department"] + r["orgs"]
        fm = {
            "cssclasses": ["type-oig"], "type": "oig-report", "title": r["title"], "date": r["date"],
            "report_type": r["rtype"], "report_number": r["number"], "issued_by": "USAID Office of Inspector General" if not k.startswith(("oes", "oir", "oar")) else "Lead IG agencies (DoW, State and USAID OIGs)",
            "addressed_to": r["to"], "from": r["frm"],
            "organizations": [f"[[{x}]]" for x in r["orgs"]], "countries": [f"[[{x}]]" for x in r["countries"]],
            "topics": [f"[[{x}]]" for x in r["topics"]], "media": [f"[[{x}]]" for x in r["media"]],
            "people_named": r["people_named"], "related_oig_reports": [f"[[{R[x]['title']}]]" for x in r["related"]],
            "source_file": "OIG Reports/" + r["pdf"], "pages": len(r["pages_text"]), "text_extraction": "PDF text layer (pdftotext)",
            "tags": ["oig-reports", f"oig/{r['slug']}"], "compiled": COMPILED,
        }
        out = ["---"] + [f"{a}: {json.dumps(b, ensure_ascii=False)}" for a, b in fm.items() if b not in ("", None)] + ["---", ""]
        out += [f"# 🔍 {r['title']}", "", f"> {r['summary']}", "", "| Field | Value |", "|---|---|",
                f"| Date | {r['date_disp']} |", f"| Report type | {esc(r['rtype'])} |", f"| Report number | {esc(r['number'])} |"]
        if r["to"]:
            out.append(f"| To | {esc(r['to'])} |")
        out.append(f"| From | {esc(r['frm'])} |")
        out += [f"| Original file | [[OIG Reports/{r['pdf']}\\|{r['pdf']}]] |", f"| Pages | {len(r['pages_text'])} |", f"| Tag | `#oig/{r['slug']}` |", "", r["body"].rstrip()]
        if r["people_named"]:
            out += ["", "## People named", "No vault notes exist for these people; they are listed here for search.", "", ", ".join(r["people_named"])]
        out += ["", "## Ties to vault notes", f"Each linked note is tagged `#oig/{r['slug']}` and lists this report in its OIG reports section.", ""]
        for label, key, folder in [("Organizations", "orgs", "Organizations"), ("Countries", "countries", "Countries"), ("Topics", "topics", "Topics"), ("Media", "media", "Media")]:
            if r[key]:
                names = ", ".join(link(x, folder_of(x), topic_alias(x) if folder == "Topics" else None) for x in r[key])
                out.append(f"**{label}:** {names}  ")
        if r["related"]:
            out.append("**Related OIG reports:** " + ", ".join(link(R[x]["title"], "OIG Reports") for x in r["related"]) + "  ")
        if r["passing"]:
            out += ["", "## Passing mentions (not tagged)"] + [f"- {p}" for p in r["passing"]]
        out += ["", "## Original document", f"![[OIG Reports/{r['pdf']}#height=700]]", "", "## Extracted text", ""]
        for i, pg in enumerate(r["pages_text"], 1):
            out += [f"**— Page {i} —**", "", clean_text(pg), ""]
        open(os.path.join(ODIR, r["title"] + ".md"), "w", encoding="utf-8", newline="\n").write("\n".join(out).rstrip() + "\n")


# ---------------------------------------------------------------------------
def split_note(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1).split("\n"), text[m.end():]


def update_entity(path, keys):
    text = open(path, encoding="utf-8").read()
    fm, body = split_note(text)
    fm = [l for l in fm if not l.startswith("oig_reports:")]
    for i, l in enumerate(fm):
        if l.startswith("tags:"):
            tags = [t for t in json.loads(l[5:].strip()) if not t.startswith("oig/")]
            if keys:
                tags += [f"oig/{R[k]['slug']}" for k in keys]
            fm[i] = "tags: " + json.dumps(tags, ensure_ascii=False)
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
        return pat.sub(lambda m: "\n" + new.rstrip("\n"), text, count=1)
    i = text.index(f"\n## {before}\n")
    return text[:i] + "\n" + new.rstrip("\n") + "\n" + text[i:]


def home_section():
    groups = [("Transition and closeout", ["keylessons", "severance", "sudan", "assets", "interest"]),
              ("Monitoring, vetting and audits of foreign assistance", ["wbgvetting", "wbgcash", "nfa", "g2g", "tpm"]),
              ("USAID finances and compliance", ["travel", "piia25", "fs26", "fisma"]),
              ("Quarterly reports to Congress (Lead IG and Special IG)", ["oesq2", "oesq3", "oirq2", "oirq3", "oarq2", "oarq3"])]
    lines = ["## OIG reports",
             f"{len(R)} USAID Office of Inspector General products added in `OIG Reports/` (29 Nov 2026), dated April to November 2026. They cover USAID after its functions moved to the State Department on 1 Jul 2025: audits, evaluations, advisories and briefs, plus six quarterly Lead IG and Special IG reports to Congress on Afghanistan, Iraq and Syria, and Ukraine. Each has a 🔍 note with a summary, findings and recommendations, ties to vault notes, the embedded PDF and its full text. Tied notes carry an `#oig/...` tag.", ""]
    for label, keys in groups:
        lines.append(f"**{label}**")
        for k in sorted(keys, key=lambda x: R[x]["date"]):
            # first sentence; "U.S." and similar abbreviations don't end one
            first = R[k].get("home") or re.split(r"(?<=[a-z0-9)\]]\.)\s(?=[A-Z])", R[k]["summary"])[0]
            lines.append(f"- {link(R[k]['title'], 'OIG Reports')} ({R[k]['date_disp']}): {first}")
        lines.append("")
    return "\n".join(lines)


def readme_section(tied):
    return f"""## OIG reports group
- `OIG Reports/` holds {len(R)} PDFs from the USAID Office of Inspector General, added on 29 Nov 2026, and one 🔍 note (lime, `{COLOR}`) for each. They are dated April to November 2026, after USAID's functions moved to the State Department on 1 Jul 2025, and are not part of the USAID release:
    - 14 audits, evaluations, management advisories, information briefs and memos addressed to the official performing the duties of Administrator
    - 6 quarterly reports to Congress from the Lead IG agencies (DoW, State and USAID OIGs): Operation Enduring Sentinel (Afghanistan), Operation Inherent Resolve (Iraq and Syria) and Operation Atlantic Resolve (Ukraine), each for Jan–Mar and Apr–Jun 2026
- Each note has a summary, the findings and recommendations, who the report is addressed to and from, the people it names, ties to vault notes, the embedded PDF and the full extracted text. The summaries were written by Claude from the reports and can contain mistakes; check the original before quoting.
- The quarterly reports' files do not state a release date, so their `date` is the last day of the reporting period.
- Ties are curated per report from the text, and only where a vault note already exists. {tied} notes are tied. The State Department is tied wherever a report discusses it. Countries without a vault note (Syria, Israel, West Bank and Gaza, Mozambique, South Africa, Egypt, Somalia, Peru and others) are listed under "Passing mentions". So are incidental matches: endnote citations of news outlets, OIG's own social-media links, and passing names.
- No people notes were created. None of the OIG officials or the people the reports name had a vault note, so each report lists them under "People named".
- Each tied note has an `oig_reports` property, an `#oig/<slug>` tag and an "OIG reports" section.
- `_Sources/Scripts/add_oig.py` builds all of this and is safe to re-run. It also updates Home, this section, the color key, the CSS snippet and the graph color group. Run it after the other `add_*.py` scripts, because some of them rewrite the notes it adds sections to.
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
    write_notes()
    ties = {}
    for k in ORDER:
        for name in R[k]["orgs"] + R[k]["countries"] + R[k]["topics"] + R[k]["media"]:
            ties.setdefault(name, []).append(k)
    seen = set()
    for folder in ["People", "Organizations", "Countries", "Topics", "Media"]:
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
