"""Curated details for the USAID OIG reports harvested from oig.usaid.gov (USAID, fiscal years 2025-2027).

Same format as oig_fy2020_2024.py, plus `rel`: other reports to link to (a key of this module or of
oig_fy2020_2024.py, or a curated key from add_oig.py such as "fs26"). Links are made in both directions.
Reports already in the vault (the 2026 set added on 29-30 Nov 2026) were not downloaded again and have no entry here.
Dollar signs are escaped for Obsidian automatically.
Summaries were written by Claude from each report's memo and "Report in Brief" (or, for Lead IG reports, the
"In Brief" companion and executive summary); check the original before quoting.
"""
import re

E = {}


def _d(s):  # escape $ once; entries already written as \\$ are left alone
    return re.sub(r"(?<!\\)\$", lambda m: "\\$", s)


def e(key, short, rtype, summary, findings=(), ties=(), passing=(), to=None, frm=None, people_named=(), rel=()):
    E[key] = dict(short=short, rtype=rtype, summary=_d(summary), findings=[_d(x) for x in findings], ties=list(ties),
                  passing=list(passing), to=to, frm=frm, people_named=list(people_named), rel=list(rel))


TONSIL = "Gabriele Tonsil, Acting Assistant Inspector General for Audits, Inspections, and Evaluations"
ALDRIDGE = "Toayoa Aldridge, Assistant Inspector General for Audits, Inspections, and Evaluations"
WALKER = "Khadija Walker, Deputy Assistant Inspector General for Audits, Inspections, and Evaluations"
MARTIN = "Paul K. Martin, Inspector General"
RODGERS = "Jami J. Rodgers, Director, Office of Acquisition and Assistance, USAID Bureau for Management"
SHARMA = "Robin Sharma, Mission Controller, USAID/Ukraine"
LEWIN = "Jeremy Lewin, Deputy Administrator for Policy and Programming and Chief Operating Officer, USAID"
JACKSON = "Kenneth Jackson, Deputy Administrator for Management and Resources and Chief Financial Officer, USAID"
UELAND = "Eric Ueland, Performing the Duties of Administrator and Chief Operating Officer, USAID"
PREMIER = "Premier Group Services, Inc. (audit firm; no vault note)"
WADLEY = "Williams, Adley & Company-DC LLP (audit firm; no vault note)"
UKCOST = ["Ukraine", "USAID Ukraine", "Russia"]
SUMMARY_KEY = "3-000-25-001-U_0.pdf"

# ---------------------------------------------------------------------------------------------------------------
# FY2025: audits and memos
e("0-000-25-001-C", "Financial Statements, FY 2024 and 2023", "Audit (financial statements)",
  "Williams, Adley & Company-DC, under contract to OIG, gave an unmodified opinion: USAID's FY 2024 financial statements were presented fairly in all material respects. It found no material weaknesses and no reportable noncompliance.",
  ["Two significant deficiencies: internal control over personnel and payroll actions (a modified repeat finding) and lease reporting under SFFAS 54.",
   "OIG recommended that the Chief Financial Officer review personnel files quarterly, check payroll benefit and deduction calculations, and improve reconciliation with National Finance Center payroll records.",
   "The FY 2023 statements were audited by GKA, P.C., which also gave an unmodified opinion."],
  ["Government Accountability Office", "Paul Martin"], [WADLEY, "National Finance Center (no vault note)"],
  to="Reginald W. Mitchell, Chief Financial Officer, USAID", frm=MARTIN, people_named=["Reginald W. Mitchell (Chief Financial Officer)"],
  rel=["0-000-26-004-C"])
e("8-121-25-001-U", "Ukraine Response – OTI Engagement of Local Partners", "Audit (Ukraine supplemental funds)",
  "Williams, Adley & Company-DC, under contract to OIG, concluded that the Office of Transition Initiatives engaged local partners in its Ukraine response from February 2022 to December 2023 and monitored activities in line with Agency policy, given OTI's exemptions.",
  ["The firm found inaccurate indicator data for 3 of 15 sampled subawards under Chemonics' Ukraine Confidence Building Initiative task orders (UCBI III and UCBI 4), overstating results.",
   "Three recommendations: define indicators in subaward documents, train all parties on them, and correct errors in OTI's web-based database. OTI agreed and all three were closed."],
  ["USAID OTI", "USAID Bureau for Conflict Prevention and Stabilization", "Chemonics", "Ukraine", "USAID Ukraine", "Russia", "Paul Martin"], [WADLEY],
  to="Randy Flay, Director, Office of Transition Initiatives, USAID Bureau for Conflict Prevention and Stabilization", frm=MARTIN,
  people_named=["Randy Flay (Director, OTI)"], rel=["8-121-25-002-U"])
e("8-121-25-002-U", "Ukraine Response – BHA Localization Approach", "Audit (Ukraine supplemental funds)",
  "Williams, Adley & Company-DC, under contract to OIG, concluded that the Bureau for Humanitarian Assistance set objectives and metrics for its Ukraine response, made sufficient early progress toward its localization goals and monitored implementers in line with Agency policy. The report made no recommendations.",
  ["The firm reviewed 20 BHA awards from February 2022 to December 2023; all had a monitoring, evaluation and learning plan and a workplan with clear indicators and targets.",
   "Many of the activities tested were not yet fully implemented, so OIG said it would keep watching BHA's localization approach and might do follow-up audits.",
   "Congress provided more than \\$113 billion across agencies for the Ukraine response in four 2022 supplemental appropriations."],
  ["USAID Bureau for Humanitarian Assistance", "Ukraine", "USAID Ukraine", "Russia", "Sonali Korde", "Paul Martin"], [WADLEY],
  to="Sonali Korde, Assistant to the Administrator, USAID Bureau for Humanitarian Assistance", frm=MARTIN, rel=["8-121-25-001-U"])
e(SUMMARY_KEY, "Ukraine Incurred Cost Audits – Tetra Tech and Summary", "Audit (incurred costs)",
  "The first of twelve audits, by Premier Group Services under contract to OIG, of costs that selected USAID awardees in Ukraine incurred from January 2018 to December 2022. Premier Group found that Tetra Tech met all eight audit objectives, with no questioned costs, no material weaknesses and no reportable noncompliance.",
  ["The audits cover Tetra Tech, Global Communities, Chemonics, Ukraine Helsinki Human Rights Union, Pact, 100% Life, Management Systems International, Internews Ukraine, Internews Network, CEPPS, Ednannia and DAI (3-000-25-001-U to -012-U).",
   "Tetra Tech's cost elements examined: labor, travel, other direct costs, equipment and subcontracts.",
   "On 13 January 2025 USAID said it had no comments on the report."],
  UKCOST + ["Chemonics", "DAI", "Internews", "IFES", "NDI"], [PREMIER, "Tetra Tech (no vault note)"],
  to=RODGERS, frm=WALKER, people_named=["Jami J. Rodgers", "Khadija Walker"])
e("3-000-25-002-U", "Ukraine Incurred Costs – Global Communities, 2018-2022", "Audit (incurred costs)",
  "Premier Group Services, under contract to OIG, found that Global Communities' costs on its Ukraine awards from 2018 to 2022 were allowable, allocable and reasonable and its controls effective, with no material weaknesses or reportable noncompliance.",
  ["Cost elements examined: personnel, fringe benefits and allowances, travel, supplies and indirect costs."],
  UKCOST, [PREMIER, "Global Communities (no vault note)"], to=RODGERS, frm=WALKER, rel=[SUMMARY_KEY])
e("3-000-25-003-U", "Ukraine Incurred Costs – Chemonics, 2018-2022", "Audit (incurred costs)",
  "Premier Group Services, under contract to OIG, found that Chemonics generally met the audit's requirements for its Ukraine contracts from 2018 to 2022, but questioned \\$53,983.41 because supporting documents did not meet federal acquisition rules.",
  ["Chemonics did not prepare supporting documents for incurred costs in line with the FAR, AIDAR, Department of State Standardized Regulations and its USAID contracts.",
   "Three recommendations: determine the allowability of the questioned costs and recover any unallowable amount; require clear documentation guidelines; and require staff training on documentation."],
  UKCOST + ["Chemonics"], [PREMIER], to=RODGERS, frm=WALKER, rel=[SUMMARY_KEY])
e("3-000-25-004-U", "Ukraine Incurred Costs – Ukraine Helsinki Human Rights Union, 2018-2022", "Audit (incurred costs)",
  "Premier Group Services, under contract to OIG, found that the Ukraine Helsinki Human Rights Union met all eight audit objectives on its USAID cooperative agreements from 2018 to 2022, with no material weaknesses or reportable noncompliance.",
  ["OIG issued the report without USAID's written comments, citing the Agency's uncertainty about providing them, and said it would reissue the report if comments came."],
  UKCOST + ["Human Rights Defenders & Civic Space"], [PREMIER, "Ukraine Helsinki Human Rights Union (no vault note)"], to=SHARMA, frm=WALKER, rel=[SUMMARY_KEY])
e("3-000-25-005-U", "Ukraine Incurred Costs – Pact, 2018-2022", "Audit (incurred costs)",
  "Premier Group Services, under contract to OIG, found that Pact generally met the audit's requirements on its Ukraine awards from 2018 to 2022, with no material weaknesses or reportable noncompliance, but questioned \\$32,438.89 it billed USAID.",
  ["OIG recommended that the Office of Acquisition and Assistance determine the allowability of the questioned costs and recover any unallowable amount."],
  UKCOST, [PREMIER, "Pact Inc. (no vault note)"], to=RODGERS, frm=WALKER, rel=[SUMMARY_KEY])
e("3-000-25-006-U", "Ukraine Incurred Costs – 100% Life, 2018-2022", "Audit (incurred costs)",
  "Premier Group Services, under contract to OIG, found that 100% Life, Ukraine's network of people living with HIV, generally met all eight audit objectives on its USAID awards from 2018 to 2022, with no material weaknesses or reportable noncompliance.",
  ["Cost elements examined included labor, fringe benefits, PEPFAR and COVID-19 costs, travel, other direct costs and subawards."],
  UKCOST + ["Health Information"], [PREMIER, "100% Life (no vault note)"], to=SHARMA, frm=WALKER, rel=[SUMMARY_KEY, "8-121-25-003-P"])
e("3-000-25-007-U", "Ukraine Incurred Costs – Management Systems International, 2018-2022", "Audit (incurred costs)",
  "Premier Group Services, under contract to OIG, found that Management Systems International met all eight audit objectives on its Ukraine contracts from 2018 to 2022, with no material weaknesses or reportable noncompliance.",
  ["On 13 January 2025 USAID said it had no comments on the report."],
  UKCOST, [PREMIER, "Management Systems International (no vault note)"], to=RODGERS, frm=WALKER, rel=[SUMMARY_KEY])
e("3-000-25-008-U", "Ukraine Incurred Costs – Internews Ukraine, 2018-2022", "Audit (incurred costs)",
  "Premier Group Services, under contract to OIG, found that Internews Ukraine met all eight audit objectives on its USAID awards from 2018 to 2022, but noted one instance of noncompliance: it paid employees a fixed monthly salary instead of on an hourly wage system.",
  ["OIG adopted the firm's recommendation to the USAID/Ukraine controller on the compensation finding."],
  UKCOST + ["Internews", "Independent Media"], [PREMIER], to=SHARMA, frm=WALKER, rel=[SUMMARY_KEY, "3-000-25-009-U"])
e("3-000-25-009-U", "Ukraine Incurred Costs – Internews Network, 2018-2022", "Audit (incurred costs)",
  "Premier Group Services, under contract to OIG, found that Internews Network generally met all eight audit objectives on its Ukraine awards from 2018 to 2022, but identified a significant deficiency in its controls to identify and prevent conflicts of interest in procurement and contracting.",
  ["Cost elements examined included labor, travel, subawards, field grants, equipment, supplies, other direct costs and value-added tax."],
  UKCOST + ["Internews", "Independent Media"], [PREMIER], to=RODGERS, frm=WALKER, rel=[SUMMARY_KEY, "3-000-25-008-U"])
e("3-000-25-010-U", "Ukraine Incurred Costs – CEPPS, 2018-2022", "Audit (incurred costs)",
  "Premier Group Services, under contract to OIG, found that the Consortium for Elections and Political Process Strengthening (CEPPS) met all eight audit objectives on its Ukraine awards from 2018 to 2022, with effective controls, no material weaknesses and no reportable noncompliance.",
  ["CEPPS is the consortium of IFES, NDI and the International Republican Institute that carries out most of USAID's election and political-process assistance."],
  UKCOST + ["IFES", "NDI", "Election Integrity"], [PREMIER, "International Republican Institute (no vault note)"], to=RODGERS, frm=WALKER, rel=[SUMMARY_KEY])
e("3-000-25-011-U", "Ukraine Incurred Costs – Ednannia (Joining Forces), 2018-2022", "Audit (incurred costs)",
  "Premier Group Services, under contract to OIG, found that Ednannia generally met seven of the eight audit objectives on its USAID award from 2019 to 2022, but had not acted on a prior audit recommendation and overbilled USAID by \\$27.16.",
  ["No material weaknesses or reportable noncompliance.",
   "OIG recommended that the USAID/Ukraine controller require Ednannia to find the root cause of the variance between its general ledger and its incurred cost submission."],
  UKCOST + ["Human Rights Defenders & Civic Space"], [PREMIER, "Ednannia (no vault note)"], to=SHARMA, frm=WALKER, rel=[SUMMARY_KEY])
e("3-000-25-012-U", "Ukraine Incurred Costs – DAI Global, 2018-2022", "Audit (incurred costs)",
  "Premier Group Services, under contract to OIG, found that DAI Global overcharged USAID by billing employee allowances and costs at a different currency exchange rate from the one it used to pay employees, and questioned \\$17,816.",
  ["Three recommendations: determine the allowability of the questioned costs and recover any unallowable amount; require DAI to bill at the same exchange rate it pays at; and require it to monitor its invoicing.",
   "OIG issued the report without USAID's written response because the Agency was not available to give management comments."],
  UKCOST + ["DAI"], [PREMIER], to=RODGERS, frm=WALKER, rel=[SUMMARY_KEY])
e("4-000-25-001-P", "President's Malaria Initiative – Prioritizing High-Burden Countries", "Audit",
  "USAID did not carry out its 2021–2026 malaria strategy's shift to prioritize the 14 high-burden countries in Africa: they had about 81 percent of malaria deaths and cases in PMI countries but still got only about half of USAID's malaria funds in FY 2023, the same share as before the strategy.",
  ["In FY 2023 USAID got a \\$20 million increase for malaria, but none of the 14 countries received a year-over-year increase; the U.S. Global Malaria Coordinator did not use his authority to adjust allocations.",
   "USAID did not document how the strategy's priorities would affect budgets across countries.",
   "USAID has invested more than \\$9 billion in PMI since 2005; Congress appropriated \\$795 million for malaria in FY 2024.",
   "Three recommendations; USAID agreed with two and partially agreed with one."],
  ["USAID Global Health Bureau", "Health Information", "WHO"], ["U.S. Global Malaria Coordinator (not named)"],
  to="Nicholas Enrich, Acting Assistant Administrator, USAID Bureau for Global Health", frm=ALDRIDGE,
  people_named=["Nicholas Enrich (Acting Assistant Administrator, Global Health)"])
e("4-000-25-002-P", "Global Health Emergency Response Planning", "Audit",
  "USAID's plans for responding to global health emergencies aligned with most of 14 best practices OIG identified, but gaps remained in contingency planning, staffing, testing and lessons learned.",
  ["The Bureau for Humanitarian Assistance's plans met 12 of 14 best practices, Global Health's 10 of 14, and Agency task force plans 7 of 11.",
   "Plans lacked updated rosters of staff with key skills and contingencies for task force staffing shortfalls, problems seen in the two COVID-19 task forces.",
   "Global Health's plan said it could surge up to 30 full-time staff to the field but had no deployment procedures.",
   "Four recommendations; USAID agreed with all four."],
  ["USAID Global Health Bureau", "USAID Bureau for Humanitarian Assistance", "USAID COVID-19 Task Force", "WHO", "Health Information", "COVID-19 Information"], [],
  to="Nicholas Enrich, Acting Assistant Administrator, USAID Bureau for Global Health; Lynn Winston, Acting Assistant Administrator, USAID Bureau for Management",
  frm=ALDRIDGE, people_named=["Nicholas Enrich", "Lynn Winston"])
e("5-391-25-001-P", "Pakistan Construction Sustainability – Jacobabad Water and Sindh Schools", "Audit",
  "USAID/Pakistan did not ensure that recipients could use, operate and maintain a water supply system and schools it built in Sindh as intended: OIG tests in November 2024 found the water in Jacobabad unsafe to drink, and none of the selected schools had water.",
  ["The Jacobabad system, handed over in April 2021 under the Municipal Services Program-Sindh, supplied 5–6 million gallons a day against demand of 7–8 million, irregularly.",
   "Half of the selected schools built under the Sindh Basic Education Program did not increase or sustain enrollment; over half had nonfunctional or unsanitary latrines and no preventive maintenance.",
   "The mission did not reassess recipients' capacity after handover despite major changes such as high inflation.",
   "Four recommendations; the mission disagreed with three and partially agreed with one, and all four are open and unresolved."],
  ["Pakistan"], [],
  to="Veeraya Somvongsiri, Mission Director, USAID/Pakistan", frm=ALDRIDGE, people_named=["Veeraya Somvongsiri (Mission Director, USAID/Pakistan)"],
  rel=["5-391-20-001-P"])
e("8-267-25-001-P", "Iraq Economic Development – Business Competitiveness and Job Creation", "Audit",
  "USAID/Iraq made sure its contractor fixed compliance problems its third-party monitor found, but did not monitor progress toward the Business Competitiveness and Job Creation Initiative's goals of \\$25 million in investment and over 3,000 jobs.",
  ["The initiative is part of the Durable Communities and Economic Opportunities project, implemented by Chemonics; the third-party monitor was Management Systems International.",
   "The mission ensured reporting on all nine required indicators in FY 2021 but not on six of them in FY 2022 and 2023.",
   "It used its third-party monitor only for compliance (branding, marking, environment), not performance, and its staff made no site visits.",
   "Two recommendations; USAID agreed and took corrective action."],
  ["Iraq", "Chemonics", "State Department"], ["Management Systems International (third-party monitor; no vault note)"],
  to="Erin Mone-Marquez, Interim Mission Director, USAID/Iraq", frm=TONSIL, people_named=["Erin Mone-Marquez (Interim Mission Director, USAID/Iraq)"],
  rel=["OIR_Q2_FY25_Final_Report.pdf"])
e("8-121-25-002-P", "Ukraine Energy Security Project Procurement Oversight", "Audit",
  "USAID/Ukraine did not get the procurement information it needed to oversee Tetra Tech's Energy Security Project, which grew from \\$85 million to \\$920 million after Russia's attacks on Ukraine's power grid, and did not assess a Ukrainian government-controlled subcontractor.",
  ["The mission got little or no advance notice of seven sampled subcontracts worth \\$67.5 million, and received a Tetra Tech procurement compliance report 11 months late.",
   "It did not perform a required assessment before a \\$17.5 million subcontract with a Ukrainian government-controlled company with known vulnerabilities.",
   "Delivery of sampled equipment was verified, but monitoring was geographically limited, focused on generators, and left inventory, branding and property-transfer issues unresolved as of June 2024.",
   "Five recommendations; the Agency agreed with all five."],
  ["Ukraine", "USAID Ukraine", "Russia", "USAID Office of the General Counsel"], ["Tetra Tech (no vault note)"],
  to="Julie Nenon, Acting Mission Director, USAID/Ukraine; Frederick \"Rick\" Guy, General Counsel, USAID", frm=TONSIL,
  people_named=["Julie Nenon (Acting Mission Director, USAID/Ukraine)", "Frederick \"Rick\" Guy (General Counsel)"],
  rel=["8-121-27-001-P", "OAR_Q2_Mar2025_Final_508_0.pdf"])
e("1-000-25-001-P", "Colombia Assistance Limits Compliance", "Audit",
  "USAID complied with U.S. laws barring the use of assistance to Colombia for reparations to conflict victims, compensation to demobilized combatants or cash subsidies for agrarian reform, but risked future noncompliance because it had not documented the controls.",
  ["The limits date from appropriations laws after the 2016 Peace Accord with the FARC; the agrarian reform limit was added in 2024.",
   "Two recommendations to document policies and checklists; USAID elected not to comment on them."],
  ["Colombia", "USAID Colombia", "USAID LAC Bureau", "US Congress"], ["FARC, ELN (armed groups)", "Gustavo Petro (President of Colombia)"],
  to="Martin McLaughlin, Acting Assistant Administrator, USAID Bureau for Latin America and the Caribbean", frm=TONSIL,
  people_named=["Martin McLaughlin (Acting Assistant Administrator, LAC Bureau)", "Gustavo Petro"])
e("5-000-25-002-P", "Afghanistan Implementer Safety and Taliban Interference", "Audit",
  "USAID took effective steps to protect implementers in Afghanistan and manage Taliban interference, but coordination and award requirements were inconsistent and it gave no clear guidance on implementers' engagement with Taliban representatives, who used those engagements to gain information and access.",
  ["USAID/Afghanistan, the Bureau for Humanitarian Assistance and the Office of Security did not coordinate or consistently require security plans and incident reporting.",
   "Without guidance, Taliban officials could use agreements with implementers to exert control that benefits Afghanistan's de facto government.",
   "USAID had invested over \\$26 billion in Afghanistan since FY 2002.",
   "Four recommendations; the Agency agreed with three and disagreed with one."],
  ["Afghanistan", "USAID Bureau for Humanitarian Assistance", "USAID Office of Security", "Staff & Partner Security", "Jeremy Lewin"], [],
  to=LEWIN, frm=TONSIL, rel=["OES_Q1_Dec2024_Final_508.pdf"])
e("0-000-25-006-C", "Payment Integrity Compliance (PIIA), FY 2024", "Review (improper payments compliance)",
  "USAID did not comply with the Payment Integrity Information Act for FY 2024: it did not post its prior-year improper payment information with its financial statements, and, with no staff available to answer OIG, compliance with the other requirements could not be determined.",
  ["OIG included one matter for consideration as USAID functions moved to the State Department."],
  ["Kenneth Jackson", "State Department"], [],
  to=JACKSON, frm=TONSIL, rel=["piia25"])
e("4-624-25-003-P", "West Africa Preventing and Countering Violent Extremism", "Audit",
  "USAID/West Africa's three selected awards to prevent and counter violent extremism in coastal West Africa started late and missed nearly all first-year targets; the mission did not learn from the delays, measured outputs rather than outcomes, and did not use third-party monitors where staff could not travel.",
  ["Violent events linked to extremist groups along the borders of coastal West African countries rose by more than 250 percent in two years.",
   "Stakeholder interest from host governments, the State Department and other donors (Germany and the Netherlands) added coordination demands.",
   "OIG suggested the administration consider better implementation, outcome measurement and oversight of future programs in nonpermissive environments."],
  ["Ghana", "Côte d'Ivoire", "Benin", "Togo", "Niger", "Russia", "State Department", "Jeremy Lewin"], ["Germany, Netherlands (donors)"],
  to=LEWIN, frm=TONSIL)
e("8-121-25-003-P", "PEPFAR in Ukraine – Wartime Results and Monitoring", "Audit",
  "USAID/Ukraine's two PEPFAR HIV-testing programs, Healthlink and Community Action for HIV Control, kept operating through the war but did not reach their intended results for HIV testing and case finding, and the mission did no independent performance monitoring.",
  ["About 260,000 people in Ukraine lived with HIV before the full-scale invasion, the second-highest number in Europe.",
   "Implementers cited infrastructure damage, population movement, staffing and security as obstacles.",
   "The mission relied on implementers' self-monitoring and did not adapt with remote, virtual or third-party monitoring.",
   "One recommendation, which the Agency agreed with but OIG considers open and unresolved."],
  ["Ukraine", "USAID Ukraine", "Russia", "Health Information", "Ann Hopper"], ["Healthlink, Community Action for HIV Control (programs)"],
  to="Ann Hopper, Acting Mission Director, USAID/Ukraine", frm=TONSIL,
  rel=["3-000-25-006-U"])
e("0-000-25-007-C", "Purchase Card Risk Assessment, FY 2024", "Risk assessment (purchase cards)",
  "OIG could not perform the FY 2024 purchase card risk assessment because USAID had no staff available to respond to its information requests; on 12 March 2025 officials said the Agency could not respond.",
  ["OIG said USAID did not fulfill its responsibilities under the Inspector General Act, which entitles OIG to all records related to its work.",
   "The FY 2023 assessment by GKA, P.C. had found low risk."],
  ["Kenneth Jackson"], [], to=JACKSON, frm=TONSIL)

# FY2026 and FY2027
e("0-000-26-004-C", "Financial Statements, FY 2025", "Audit (financial statements)",
  "Williams, Adley & Company-DC could not give an opinion on USAID's FY 2025 financial statements (a disclaimer) because USAID failed to keep adequate processes, controls and records to support its transactions and balances.",
  ["Four material weaknesses: poor recordkeeping and data integrity, a disconnect between written policies and practice, inability to produce a reliable trial balance and statements, and ineffective entity-level controls.",
   "Three significant deficiencies (IT general controls documentation, personnel and payroll actions, lease reporting) and two instances of noncompliance with FMFIA and GMRA.",
   "Recommendations to the Chief Financial Officer include reconciling key balances in Phoenix, obtaining alternative evidence for missing support, and an Agency closeout checklist."],
  ["Eric Ueland"], [WADLEY], to=UELAND, frm=WALKER, rel=["fs26"])
e("1-000-26-001-P", "El Salvador Asset Disposition for Terminated Awards", "Audit",
  "USAID/El Salvador approved disposition plans for all nine selected terminated awards, and implementers donated or kept the 40 priority assets (bought for about \\$1.1 million) in line with the plans.",
  ["One of a series of audits of asset disposition at eight USAID missions after Executive Order 14169 and the termination of over \\$76.5 billion of \\$159 billion in awards.",
   "18 programmatic awards were terminated between 20 January and 11 March 2025; additional guidance might have helped the mission collect information more uniformly.",
   "Some implementers safeguarded assets temporarily, for example by renting commercial space. No recommendations."],
  ["El Salvador", "Eric Ueland"], [], to=UELAND, frm=TONSIL, rel=["assets", "phassets", "thassets", "8-121-27-001-P"])
e("8-121-27-001-P", "Ukraine Asset Disposition for Terminated Awards", "Audit",
  "USAID/Ukraine approved disposition plans for 16 of 17 terminated awards with priority assets, but one plan for nearly \\$1 million in assets never came, and over \\$400 million in energy equipment, some still being manufactured, was pending disposition and at risk of waste.",
  ["Implementers disposed of, or planned to dispose of, nearly \\$10 million in priority assets on three selected awards, mostly by donation or transfer.",
   "The energy equipment was bought under the Energy Security Project; OIG asked State Department officials to verify that undelivered equipment is transferred to the active follow-on award.",
   "OIG's site visits ran until 11 June 2025, before many USAID functions moved to the State Department.",
   "Two recommendations, plus one matter for State to consider."],
  ["Ukraine", "USAID Ukraine", "State Department", "Russia"], ["Bill Woolf (performing the duties of Administrator; no vault note)"],
  to="Bill Woolf, Performing the Duties of Administrator, USAID", frm=TONSIL, people_named=["Bill Woolf"],
  rel=["8-121-25-002-P", "1-000-26-001-P", "assets", "dbs"])

# ---------------------------------------------------------------------------------------------------------------
# Lead IG quarterly reports (FY2025). The "In Brief" PDF is a companion file on each note.
LIG = "Lead Inspector General quarterly report to Congress"
SIG = "Special Inspector General quarterly report to Congress"
OIR = ["Iraq", "Syria", "Department of Defense", "State Department", "USAID Bureau for Humanitarian Assistance"]
OES = ["Afghanistan", "Pakistan", "Department of Defense", "State Department", "USAID Bureau for Humanitarian Assistance"]
OAR = ["Ukraine", "Russia", "NATO", "Department of Defense", "State Department", "USAID Ukraine"]


def q(fname, title, summary, findings=(), ties=(), rtype=LIG, passing=(), people_named=(), rel=()):
    e(fname, title, rtype, summary, findings, ties, passing, to="U.S. Congress",
      frm="Lead IG agencies: DoD OIG (Lead IG), State OIG and USAID OIG", people_named=people_named, rel=rel)


q("OIR_Q4_Sep2024_Final_508_1.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Jul-Sep 2024",
  "The United States and Iraq announced that the Coalition's military mission in Iraq would end by September 2025, moving to a bilateral security partnership, with operations against ISIS in Syria continuing from Iraq through at least September 2026.",
  ["Iran-aligned militias attacked bases hosting U.S. personnel; ISIS targeted oil infrastructure in SDF-held Syria.",
   "The SDF halted repatriations of Iraqis from al-Hol; about 41,000 people, mostly children, remained there."],
  OIR + ["Iran", "Turkey", "Paul Martin"], passing=["Bahrain, Jordan (munitions storage oversight)", "Egypt, Tunisia (Iraqi diplomacy)"])
q("OAR_Q4_Final.pdf",
  "Special IG Report - Operation Atlantic Resolve (Ukraine), Jul-Sep 2024",
  "Ukraine's incursion into Russia's Kursk region seized about 1,000 sq km; appropriations for the Ukraine response reached \\$183 billion, and USAID gave \\$3.9 billion to keep Ukraine's government running, but most USAID awards had no third-party monitoring.",
  ["G7 partners agreed on \\$50 billion in loans to Ukraine, \\$20 billion from the U.S., repaid from interest on immobilized Russian assets.",
   "Russia revised its nuclear doctrine; the U.S. planned to deploy long-range missiles to Germany in 2026.",
   "26 oversight reports this quarter, including USAID OIG findings that direct budget support aligned with federal standards and that USAID did not consistently do due diligence on agreements with public international organizations."],
  OAR + ["Germany", "Paul Martin"], rtype=SIG)
q("OES_Q4_Sep2024_Final_508.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Jul-Sep 2024",
  "The Taliban issued a morality edict declaring women's voices forbidden in public, which USAID and State feared would further limit aid; ISIS-Khorasan kept the intent and capability to attack outside Afghanistan.",
  ["Tehreek-e Taliban Pakistan killed 722 people in attacks during the quarter.",
   "Afghanistan's economy shrank to \\$15 billion from \\$20 billion before the takeover; 12.4 million Afghans were food insecure, and USAID gave \\$130 million to the World Food Programme.",
   "State had \\$1.4 billion left for Afghan relocation and issued more than 9,000 Special Immigrant Visas; USAID lacked third-party monitoring for many programs."],
  OES + ["Qatar", "Albania", "Paul Martin"], passing=["World Food Programme (no vault note)"])
q("Lead_IG_OIR_Q1_FY25_Final.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Oct-Dec 2024",
  "The Assad regime fell to a rebel advance led by Hayat Tahrir al-Sham; ISIS seized weapons from abandoned depots, and the U.S. carried out dozens of airstrikes in Syria while U.S. diplomats met the interim authorities in Damascus.",
  ["Fighting between Turkish-backed Syrian National Army factions and the SDF limited operations against ISIS and the security of ISIS detainees.",
   "About 1 million Syrians were displaced after late November; a cholera outbreak hit al-Hol, and Iraq repatriated 706 people from it.",
   "The Iraqi Kurdistan Region held parliamentary elections. USAID OIG reported on safety at BHA's warehouse in the United Arab Emirates."],
  OIR + ["Russia", "Iran", "Turkey", "United Arab Emirates"], people_named=["Marc A. Meyer (Acting Deputy IG performing the duties of the IG, USAID OIG)"])
q("OAR_Q1_Dec2024_Final_508_2.pdf",
  "Special IG Report - Operation Atlantic Resolve (Ukraine), Oct-Dec 2024",
  "As the full-scale war passed its 1,000th day, Russia took more than 2,500 square miles in 2024 at the cost of some 400,000 casualties; appropriations for the Ukraine response totaled \\$182.8 billion, including \\$30.2 billion in U.S. direct budget support.",
  ["Ukraine fired U.S.-made ATACMS missiles into Kursk; Russia answered with a multi-warhead ballistic missile.",
   "Ukraine's Prosecutor General resigned amid a corruption scandal in his agency; U.S. advisers helped pass anti-bribery legislation.",
   "USAID announced a \\$1.7 billion expansion of its agriculture program and, with State and CDC, programs against antimicrobial resistance; \\$425 million went to energy repairs and generators."],
  OAR + ["North Korea", "CDC"], rtype=SIG,
  people_named=["Marc A. Meyer (USAID OIG)", "Andriy Kostin (former Prosecutor General of Ukraine)"])
q("OES_Q1_Dec2024_Final_508.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Oct-Dec 2024",
  "An ISIS-Khorasan suicide bomber killed Khalil Rahman Haqqani, the Taliban's refugees minister and the most senior Taliban member killed since 2021; Pakistan struck Tehrik-e Taliban Pakistan camps in Afghanistan.",
  ["Nearly half of Afghans (22.9 million) will need humanitarian aid in 2025; the U.S. had given more than \\$2 billion since the fall of Kabul.",
   "State's implementing partners paid the Taliban \\$1.8 million in taxes and fees from September 2021 to December 2024 under Treasury general licenses.",
   "USAID OIG was auditing USAID's oversight of implementer security and Taliban interference."],
  OES, people_named=["Marc A. Meyer (USAID OIG)", "Khalil Rahman Haqqani", "Haibatullah Akhundzada"], rel=["5-000-25-002-P"])
q("OIR_Q2_FY25_Final_Report.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Jan-Mar 2025",
  "The executive order pausing foreign assistance halted State and USAID programs in Iraq and Syria, including the implementer running Syria's displacement camps; U.S. and Iraqi forces killed Abdullah al-Rifa'i, ISIS's chief of global operations.",
  ["Syria's partner forces (the SDF and the Syrian Free Army) agreed to join the interim authorities; the U.S. had not recognized a new government in Damascus.",
   "The U.S. ended Iraq's waiver to buy Iranian electricity under its maximum pressure policy toward Iran.",
   "Bureaus could not say how many programs were terminated. The quarter's one oversight report was USAID OIG's audit of the Iraq job-creation initiative."],
  OIR + ["Iran", "Turkey", "Toayoa Aldridge"], rel=["8-267-25-001-P", "oirq2"])
q("OAR_Q2_Mar2025_Final_508_0.pdf",
  "Special IG Report - Operation Atlantic Resolve (Ukraine), Jan-Mar 2025",
  "Nearly all foreign assistance to Ukraine stopped on 20 January pending review; USAID ended its third-party monitoring contract and the contract overseeing Direct Budget Support, and military aid paused from 3 to 11 March.",
  ["Ukraine and Russia agreed to an energy-infrastructure ceasefire but accused each other of violating it; the U.S. and Ukraine signed the Reconstruction Investment Fund agreement.",
   "Russia used an estimated 12,000 North Korean troops; a drone struck the Chernobyl plant's protective shell.",
   "The U.S. had obligated \\$147.8 billion on the Ukraine response; 25 oversight reports included USAID OIG's energy procurement audit."],
  OAR + ["North Korea", "Toayoa Aldridge", "Foreign Malign Influence"], rtype=SIG, rel=["8-121-25-002-P", "dbs", "tpm", "oarq2"])
q("OES_Q2_Mar2025_Final_508.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Jan-Mar 2025",
  "Nearly all aid to Afghanistan stopped on 20 January; in early April State terminated all USAID development programs there except two education programs and a global health program, and USAID's third-party monitoring mechanism.",
  ["ODNI called ISIS-K the most dangerous ISIS branch; Pakistan arrested and handed over \"Jafar,\" charged in the 2021 Kabul airport attack.",
   "The refugee admissions program was suspended and Special Immigrant Visas fell to 3,553 from 9,926.",
   "The highest-level U.S.–Taliban meeting since 2021 took place in Kabul; the Taliban released four Americans."],
  OES + ["Office of the Director of National Intelligence", "Toayoa Aldridge"], passing=["SIGAR (no vault note)"],
  people_named=["Mohammad Sharifullah (\"Jafar\")"])
q("OES_Q3_Jun2025_Final_508_0.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Apr-Jun 2025",
  "State terminated all State- and USAID-funded development and humanitarian projects in Afghanistan; USAID abandoned more than \\$119.3 million in power-sector equipment, and local security forces raided implementers' compounds after the terminations.",
  ["The return of 1.2 million Afghans from Pakistan and Iran worsened the humanitarian situation.",
   "DHS ended Temporary Protected Status for about 11,700 Afghans; State planned to conclude the Enduring Welcome relocation effort.",
   "On 1 July State took over most foreign assistance from USAID; staffing limits hindered the transfer of knowledge and oversight. No In Brief was posted for this report."],
  OES + ["Iran", "Tajikistan", "Turkmenistan", "Uzbekistan", "Department of Homeland Security", "Toayoa Aldridge"],
  people_named=["Gen. Michael \"Erik\" Kurilla (USCENTCOM)", "Steven A. Stebbins (Acting DoD IG)", "Arne B. Baker (Acting State IG)"],
  rel=["oesq2"])
