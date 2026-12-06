"""Curated details for the USAID OIG reports harvested from oig.usaid.gov (USAID, fiscal years 2020-2024).

One E(...) per report, keyed by report number (or by file name for reports without one).
add_oig.py reads this module, takes date, file, companion files, report page and fiscal year from
_Sources/OIG Reports/oig_inventory.csv, and the To/From lines from each report's cover memo unless given here.

Fields:
  short     note title after the report number (no : / ? " characters)
  rtype     report type as shown on the note
  summary   one- to three-sentence summary (the note's lead and its Home line)
  findings  bullet points for the Findings section
  ties      vault notes to link: organizations, countries (subject only), topics, people, institutions...
  passing   names mentioned without a vault note, or not tied
  to, frm   override the cover-memo addressee and sender
Summaries were written by Claude from each report's memo and summary pages; check the original before quoting.
"""
E = {}


def e(key, short, rtype, summary, findings=(), ties=(), passing=(), to=None, frm=None, people_named=()):
    E[key] = dict(short=short, rtype=rtype, summary=summary, findings=list(findings), ties=list(ties), passing=list(passing),
                  to=to, frm=frm, people_named=list(people_named))


# ---------------------------------------------------------------------------------------------------------------
# FY2020: audits and memos
e("0-000-20-010-C", "Charge Card Risk Assessment, FY 2019", "Audit (charge card risk assessment)",
  "GKA, P.C., under contract to OIG, assessed the risk of illegal, improper or erroneous purchases and payments in USAID's purchase and travel card programs for FY 2019 and found it low.",
  ["Risk rated low for the purchase card program and for the travel card program, including convenience checks and fleet cards.",
   "Required by the Government Charge Card Abuse Prevention Act of 2012; the low rating meant no follow-on audit was needed."],
  ["Government Accountability Office"])
e("5-391-20-001-P", "Pakistan Education Program Oversight", "Audit",
  "USAID/Pakistan's education program aligned with U.S. strategy, but the mission did not fully use the oversight mechanisms USAID policy calls for, which could impede accountability for results.",
  ["The program supported access to, quality of and accountability in education, and stayed aligned with the July 2018 Country Development Cooperation Strategy.",
   "Over 2.5 years only 6 site visits were made to more than 3,200 sites of one project's non-construction activities.",
   "Five recommendations to strengthen oversight; one closed and four resolved but open at issue."],
  ["Pakistan", "State Department", "UNESCO"], ["Afghanistan (context)"])
e("4-936-20-002-P", "Global Health Supply Chain Risk Management", "Audit",
  "USAID's risk identification for the in-country parts of its Global Health Supply Chain program was siloed by country, and mission-level supply chain risks were not reported up to the Bureau for Global Health.",
  ["Missions used country tools and outside assessments to identify supply chain weaknesses, but no one looked across missions for broader risk patterns.",
   "Global Health's 2018 risk profile listed no risks for its supply chain program.",
   "Missions in Malawi, Mozambique, Nigeria and Tanzania were reviewed for practices addressing root causes and local ownership. Two recommendations."],
  ["USAID Global Health Bureau", "Malawi", "Mozambique", "Nigeria", "Tanzania", "World Bank", "Chemonics"])
e("A-000-20-006-P", "Protecting Information on Personal Devices", "Audit",
  "USAID had some controls over staff use of personal devices to reach an external cloud system, but did not fully implement key controls for access, roles, ethics and legal concerns, asset management and privacy, and devices and applications.",
  ["USAID did not always identify or cancel contractors' cloud accounts when they were no longer needed.",
   "OIG identified four reasons the controls were not implemented and made four recommendations to the Chief Information Officer."],
  ["USAID Office of the Chief Information Officer", "Cybersecurity"])
e("0-000-20-007-C", "Improper Payments Compliance (IPERA), FY 2019", "Audit (improper payments compliance)",
  "GKA, P.C., under contract to OIG, concluded that USAID complied with the Improper Payments Elimination and Recovery Act of 2010, as amended, in FY 2019. The report made no recommendations.",
  ["GKA tested the accuracy and completeness of USAID's improper payment reporting, its performance in reducing and recovering improper payments, and its program risk assessments."],
  ["Government Accountability Office"])
e("0-000-20-002-C", "Grant Closeout and the GONE Act", "Audit (grant closeout)",
  "RMA Associates, under contract to OIG, found that USAID complied with the Grants Oversight and New Efficiency (GONE) Act but still had a high risk of delayed grant closeout.",
  ["USAID's grant closeout process lacked internal and central communication.",
   "Its closeout procedures did not follow the timeline in 2 CFR 200.343(g)."],
  ["Government Accountability Office"])
e("A-000-20-005-C", "Information Security Program (FISMA), FY 2019", "Audit (FISMA)",
  "CliftonLarsonAllen, under contract to OIG, concluded that USAID generally implemented an effective information security program for FY 2019, implementing 144 of 157 selected security controls.",
  ["CLA tested 6 of 45 systems in USAID's inventory against NIST SP 800-53 controls.",
   "Fieldwork ran from May to October 2019 at USAID headquarters."],
  ["Cybersecurity", "Department of Homeland Security", "USAID Office of the Chief Information Officer"])
e("8-000-20-001-P", "Democracy, Human Rights and Governance Programs", "Audit",
  "OIG found no instance of partisanship affecting USAID's democracy, human rights and governance (DRG) programs, but weaknesses in the DRG award process and an outdated policy could unintentionally expose USAID to bias.",
  ["USAID relied on a single consortium to implement most political party assistance in Europe, Eurasia and the Middle East, which carries risks.",
   "OIG reviewed programs in Georgia, Jordan, Kosovo and Ukraine."],
  ["USAID DRG Bureau", "State Department", "NDI", "IFES", "Georgia", "Jordan", "Kosovo", "Ukraine", "USAID Georgia", "USAID Ukraine", "Mark Green"],
  ["International Republican Institute (no vault note)"],
  to='Bonnie Glick, Deputy Administrator, USAID', frm='Thomas E. Yatsco, Assistant Inspector General for Audit')
e("0-000-20-006-C", "Financial Statements, FY 2019 and 2018", "Audit (financial statements)",
  "GKA, P.C., under contract to OIG, gave an unmodified opinion: USAID's FY 2019 financial statements were presented fairly in all material respects.",
  ["The audit also evaluated internal control over financial reporting and compliance with laws and regulations.",
   "The statements cover loan guarantee programs for Israel, Ukraine, Iraq, Tunisia and Jordan, among others."],
  ["U.S. Department of Agriculture", "U.S. International Development Finance Corporation"], ["Israel, Ukraine, Iraq, Tunisia, Jordan (loan guarantees)"])
e("0-000-20-001-C", "DATA Act Compliance, FY 2019", "Audit (DATA Act)",
  "Brown & Company, under contract to OIG, concluded that USAID complied with the Digital Accountability and Transparency Act in FY 2019 and that its first-quarter data met the completeness, timeliness, quality and accuracy standards.",
  ["The firm tested a statistical sample of 222 of 2,197 records against 57 OMB and Treasury data standards.",
   "Recommendations addressed the weaknesses the firm did find."],
  ["Government Accountability Office"])
e("4-936-20-001-P", "Health Systems Strengthening Guidance and Tracking", "Audit",
  "All 11 missions reviewed designed health systems strengthening (HSS) activities aligned with USAID's vision, but HSS remained a secondary priority, and more guidance and tracking would bolster the effort.",
  ["HSS budgets were a minority of each mission's health budget; earmarked health funding left missions little flexibility.",
   "HSS lacks a dedicated funding source and takes longer to show results than direct interventions.",
   "OIG did not assess whether HSS activities succeeded. Recommendations went to the Bureau for Global Health."],
  ["USAID Global Health Bureau", "WHO", "World Bank", "Ghana", "Haiti", "Liberia", "Jordan", "Democratic Republic of the Congo"])

# FY2021: audits and memos
e("4-000-21-003-P", "RISE Resilience Program in the Sahel", "Audit",
  "USAID's Resilience in the Sahel Enhanced (RISE) program in Burkina Faso and Niger aligned with resilience policies but lacked robust monitoring, and weaknesses from RISE I may persist in RISE II.",
  ["The monitoring and evaluation contractor did not finish required work on time, including a timely impact evaluation of RISE I.",
   "USAID did not make sure all RISE I performance indicators were useful for course corrections.",
   "Lessons on implementation were applied to RISE II, but the monitoring weaknesses were not."],
  ["USAID Bureau for Humanitarian Assistance", "Burkina Faso", "Niger", "Senegal", "Sarah Charles"])
e("9-000-21-009-P", "Contract Termination Guidance", "Audit",
  "USAID's contract termination guidance aligned with federal contracting requirements, but contracting officers could use more resources, and some said leadership did not support terminations for default.",
  ["OIG surveyed contracting officers on awards of at least \\$150,000 from FY 2014–2016; 72 responded.",
   "One recommendation to the Office of Acquisition and Assistance to strengthen the terminations process."],
  ["Congressional Research Service"])
e("A-000-21-001-P", "Privacy Program and Personally Identifiable Information", "Audit",
  "USAID implemented some elements of an effective privacy program, but lacked key controls to protect personally identifiable information: data loss procedures, role-based privacy training and complete tracking of third-party websites.",
  ["USAID had no updated data loss prevention procedures, including periodic review of its DLP tool rules.",
   "Role-based privacy training was not required by policy, and the process to identify who needed it was not followed.",
   "USAID could not know all its third-party websites and did not treat social media pages as such. An October 2014 OIG audit had found similar gaps."],
  ["Cybersecurity", "USAID Bureau for Legislative and Public Affairs", "USAID Office of the Chief Information Officer", "Google"])
e("0-000-21-009-C", "Travel Card Program Compliance, FY 2020", "Audit (travel card)",
  "GKA, P.C., under contract to OIG, concluded that USAID's travel card program complied with the Government Charge Card Abuse Prevention Act in FY 2020 and that the risk of improper purchases and payments was low.",
  ["USAID's travel card controls were effectively designed and implemented to prevent and detect fraud and misuse.",
   "Follows the FY 2019 risk assessment (0-000-20-010-C)."])
e("9-000-21-008-P", "Branding and Marking Policies and Waivers", "Audit",
  "USAID communicated and enforced its branding and marking policies, but waiver decisions were not always documented or filed properly, \"blanket waiver\" was undefined, and some monitoring responsibilities were not assigned.",
  ["Three of five sampled waivers did not record the results of consultations with security staff, such as the risk that the USAID logo would expose implementers to harassment.",
   "No sampled waiver documented the branding approaches of other donors or strategic competitors.",
   "ADS chapter 320 did not specify where approved waivers should be filed; USAID clarified \"blanket waiver\" during the audit."],
  ["USAID Bureau for Legislative and Public Affairs", "Staff & Partner Security", "Ukraine", "Nigeria", "Jordan", "Guatemala", "Bangladesh", "Margaret Taylor"])
e("0-000-21-007-C", "Purchase Card Risk Assessment, FY 2020", "Audit (charge card risk assessment)",
  "GKA, P.C., under contract to OIG, rated the risk of illegal, improper or erroneous purchases through USAID's purchase card program in FY 2020 as low and found no audit warranted.")
e("9-000-21-007-P", "Program Monitoring During COVID-19", "Audit",
  "USAID adapted to keep monitoring programs during COVID-19, using remote and third-party methods, but whether these efforts worked was still to be determined.",
  ["USAID itself found that losing in-person site visits left vulnerabilities to fraud, waste and abuse; missions preferred in-person monitoring.",
   "Connectivity problems disrupted remote meetings with implementers.",
   "OIG reviewed the missions in Burma, Egypt, Haiti and Nigeria and did not assess the quality of the monitoring itself."],
  ["USAID Bureau for Policy, Planning and Learning", "USAID COVID-19 Task Force", "Burma", "Egypt", "Haiti", "Nigeria", "Michele Sumilas"])
e("0-000-21-005-C", "Payment Integrity Compliance (PIIA), FY 2020", "Audit (improper payments compliance)",
  "GKA, P.C., under contract to OIG, concluded that USAID complied with the Payment Integrity Information Act of 2019 for FY 2020. No recommendations.")
e("9-000-21-006-P", "Preventing Sexual Exploitation and Abuse of Beneficiaries", "Audit",
  "USAID took a zero-tolerance stance on sexual exploitation and abuse (SEA) of beneficiaries, but did not require key pre-award prevention measures across all awards, lacked monitoring guidance, and had no centralized tracking of allegations.",
  ["Pre-award SEA measures varied across acquisition and assistance awards and between humanitarian and development assistance.",
   "USAID did not monitor selected projects' SEA prevention; as of June 2020 it had no requirements or guidance for doing so.",
   "Requirements for implementers to report misconduct did not say when, what or how USAID should respond. Offices tracked allegations in separate Excel files.",
   "Nine recommendations, all resolved but open."],
  ["USAID Bureau for Humanitarian Assistance", "Samantha Power", "Colombia"], ["Adam Kaplan named here is OIG's deputy general counsel, not the vault note"])
e("A-000-21-001-U", "Development Information Solution (DIS) System", "Audit",
  "CliftonLarsonAllen, under contract to OIG, concluded that USAID's deployment of its Development Information Solution portfolio management system was behind schedule and not on track to meet its performance and cost-savings goals.",
  ["USAID needed to strengthen realization of cost savings from retiring redundant systems.",
   "It needed better mission adoption and system integration before deployment, and less use of redundant systems and outside IT resources."],
  ["USAID Office of the Chief Information Officer", "Cybersecurity"])
e("9-000-21-005-P", "Venezuela Regional Crisis Response", "Audit",
  "USAID faced significant policy, coordination and planning challenges in its Venezuela regional crisis response, and needed better processes and implementer requirements to address fraud risks.",
  ["USAID had no process to document directives from the Office of the Administrator that departed from humanitarian principles and exceeded risk tolerance to carry out National Security Council and State Department policy.",
   "USAID and State struggled to coordinate the humanitarian response, with overlap and competing interests.",
   "Commodities moved at the border included ready-to-use supplemental food OFDA and FFP had judged unnecessary; one organization involved had never received USAID funding.",
   "Covers programs in Venezuela, Colombia, Peru, Ecuador and Brazil."],
  ["Venezuela", "Colombia", "Peru", "Ecuador", "Brazil", "State Department", "National Security Council", "USAID Bureau for Humanitarian Assistance", "USAID Office of the Administrator", "Department of Defense", "USAID Colombia", "Gloria Steele", "Colleen Allen", "Interagency Coordination"])
e("9-000-21-004-P", "Global Health Supply Chain Project (GHSC-PSM) Award and Oversight", "Audit",
  "Award planning and oversight weaknesses impeded the performance of USAID's largest global health supply chain project, the Chemonics-run Global Health Supply Chain–Procurement and Supply Management (GHSC-PSM) project.",
  ["USAID did not sufficiently document why it chose a single implementer and cost-plus-fixed-fee task orders, or how it would handle the risk of that implementer underperforming.",
   "In choosing the winner, USAID did not verify the management information system the winning bidder proposed, though it was a deciding factor.",
   "The project did not track how much the regional distribution centers were used, so USAID could not judge their effectiveness."],
  ["Chemonics", "USAID Global Health Bureau", "Van Nguyen"],
  to='Kerry Pelzman, Acting Assistant Administrator, USAID Bureau for Global Health; Mark Walther, Director, Office of Acquisition and Assistance', frm='Van Nguyen, Principal Deputy Assistant Inspector General for Audit')
e("8-306-21-002-P", "Afghanistan Posture Adjustment Risk Management", "Audit",
  "As USAID reduced staff and programs in Afghanistan, the mission did not fully identify and assess the risks of program cuts to sustainability, and needed a comprehensive risk management process and better communication.",
  ["Mission spreadsheets did not list all programs proposed for cuts, assess each cut's risk or impact, or plan responses.",
   "Mission staff and other federal agencies worried about sustaining development gains; the mission did not say how they would be sustained.",
   "The mission made its posture recommendations before receiving a report it had commissioned."],
  ["Afghanistan", "US Congress", "State Department"])
e("8-000-21-001-P", "Syria Response Fraud Risk Oversight", "Audit",
  "Weaknesses in USAID's oversight of its Syria cross-border response point to the need for better fraud risk management in humanitarian assistance. OIG questioned \\$11.6 million in costs.",
  ["USAID's OFDA and FFP and the International Rescue Committee responded to fraud schemes OIG investigations had uncovered, but USAID had no fraud risk management framework to identify all significant risks.",
   "Questioned costs: \\$11,601,969 (\\$11,595,045 ineligible, \\$6,924 unsupported). Four recommendations."],
  ["Syria", "Turkey", "International Rescue Committee", "USAID Bureau for Humanitarian Assistance", "Sarah Charles", "Colleen Allen"])
e("4-936-21-002-P", "COVID-19 Ventilator Donations", "Audit",
  "USAID had limited control over its COVID-19 ventilator donations, which departed from its customary, needs-based response to public health emergencies.",
  ["Before April 2020 USAID followed its usual practice: technical teams, WHO guidance and interagency input set priority countries and interventions.",
   "The ventilator program was directed from outside USAID's usual process, and USAID did not control which countries received ventilators or how many.",
   "OIG did not test the allowability of payments, confirm delivery or verify use."],
  ["USAID Global Health Bureau", "USAID COVID-19 Task Force", "WHO", "CDC", "Department of Defense", "State Department", "National Security Council", "Health Information"],
  ["Russia, South Africa, Pacific island states and others (recipient countries)"])
e("9-266-21-003-P", "Iraq Humanitarian Transition Planning and Third-Party Monitoring", "Audit",
  "USAID's guidance and practices did not encourage a transition away from humanitarian assistance in Iraq, and its third-party monitoring there needed improvement.",
  ["OFDA's annual planning had no steps to prepare to end or transition humanitarian assistance.",
   "No forum formally coordinated OFDA's humanitarian aid with USAID/Iraq's stabilization assistance.",
   "Implementers' transition plans were mostly incomplete, and OFDA did not review them closely."],
  ["Iraq", "UNDP", "USAID Bureau for Humanitarian Assistance", "USAID Bureau for Conflict Prevention and Stabilization", "Sarah Charles", "Van Nguyen"])
e("A-000-21-004-C", "Information Security Program (FISMA), FY 2020", "Audit (FISMA)",
  "CliftonLarsonAllen, under contract to OIG, concluded that USAID generally implemented an effective information security program for FY 2020, implementing 123 of 135 selected security controls.",
  ["Tested against NIST SP 800-53 controls for selected systems."],
  ["Cybersecurity", "Department of Homeland Security", "USAID Office of the Chief Information Officer"])
e("9-000-21-002-P", "Journey to Self-Reliance Metrics and Mission Budgets", "Audit",
  "Missions in Ethiopia, Ukraine and Zambia applied USAID's Journey to Self-Reliance metrics inconsistently in their country strategies, and their budgets did not fully align with the approach; USAID updated its guidance.",
  ["Staff found the broad national metrics hard to apply to country activities and were unsure whether they would be held accountable for the scores.",
   "USAID/Ukraine used the metrics as a starting point but listed none in its final results framework.",
   "Missions were unaware of, or did not fully apply, guidance on aligning budgets with the approach."],
  ["USAID Bureau for Policy, Planning and Learning", "Ethiopia", "Ukraine", "Zambia", "USAID Ukraine", "World Bank", "Mark Green"])
e("5-000-21-001-P", "Private Sector Engagement", "Audit",
  "USAID was advancing private sector engagement, but improved guidance, data and metrics would help it get the most from the policy.",
  ["Reviewed missions included India, Colombia, Indonesia, South Africa and Kenya.",
   "Recommendations to the Deputy Administrator on guidance, data collection and metrics for private sector engagement."],
  ["U.S. International Development Finance Corporation", "U.S. Global Development Lab", "USAID India", "USAID Colombia", "India", "Colombia", "Indonesia", "South Africa", "John Barsa", "Mark Green", "Gates Foundation"])
e("9-598-21-001-P", "El Salvador Crime and Violence Prevention", "Audit",
  "USAID/El Salvador's crime and violence prevention programs worked mostly with high-risk communities at large and needed to focus more on high-risk individuals to advance security goals.",
  ["All five programs in 2015–2018 worked at the primary level in 50 at-risk municipalities; two served at-risk youth and one pilot targeted serious offenders.",
   "The LAC Bureau set no implementation priorities for the security goals of the Central America strategy, and mission staff had limited crime-prevention experience.",
   "A license the LAC Bureau sought in 2015 was not received until 2017."],
  ["El Salvador", "USAID LAC Bureau", "USAID Bureau for Conflict Prevention and Stabilization", "State Department", "Van Nguyen"])
e("0-000-21-001-C", "Financial Statements, FY 2020 and 2019", "Audit (financial statements)",
  "GKA, P.C., under contract to OIG, gave an unmodified opinion on USAID's FY 2020 and 2019 financial statements. It found no material weaknesses but reported two significant deficiencies in internal control.",
  ["The statements include loan guarantee programs for Israel, Ukraine, Iraq, Tunisia and Jordan."],
  ["U.S. International Development Finance Corporation", "U.S. Department of Agriculture"])
e("4-000-21-001-P", "Lake Chad Region Humanitarian Assistance", "Audit",
  "USAID had gaps in planning, risk mitigation and monitoring of its humanitarian assistance in Africa's Lake Chad region.",
  ["OFDA and FFP had no formal process to assign responsibility for planning and procuring the third-party monitoring contract.",
   "Due diligence on 16 awards worked as designed, but USAID did not require implementers to send post-distribution monitoring reports.",
   "Implementers could use noncompetitive procurements without telling USAID, so OFDA and FFP did not know how often they were used."],
  ["Chad", "Nigeria", "Niger", "Cameroon", "USAID Bureau for Humanitarian Assistance", "Ann Calvaresi Barr"])

# FY2022: audits and memos
e("A-000-22-009-C", "Information Security Program (FISMA), FY 2022", "Evaluation (FISMA)",
  "CliftonLarsonAllen, under contract to OIG, rated USAID's information security program against the 20 FY 2022 core IG metrics: optimized for 4, managed and measurable for 10, consistently implemented for 3 and defined for 3.",
  ["An evaluation of maturity levels only; it did not look at causes or make recommendations to raise them."],
  ["Cybersecurity", "Department of Homeland Security", "CISA", "Jason Gray"])
e("0-000-22-015-C", "Purchase Card Risk Assessment, FY 2021", "Audit (charge card risk assessment)",
  "GKA, P.C., under contract to OIG, rated the risk of illegal, improper or erroneous purchases through USAID's purchase card program in FY 2021 as low and found no audit warranted.")
e("0-000-22-014-C", "Travel Card Program Compliance, FY 2021", "Audit (travel card)",
  "GKA, P.C., under contract to OIG, concluded that USAID's travel card program complied with the Government Charge Card Abuse Prevention Act in FY 2021, with low risk and effective controls.")
e("8-199-22-003-P", "Yemen Humanitarian Assistance Risk Management", "Audit",
  "The Bureau for Humanitarian Assistance's Yemen team could strengthen its risk management: it had no standardized way to identify risks and did not regularly update its risk mitigation plan.",
  ["BHA/Yemen's monitoring plan organized its approach, but staff did not systematically identify, assess and document risks for it.",
   "BHA/Yemen had no process to judge whether controls had brought risks to an acceptable level.",
   "A 2018 OIG audit had found USAID did not manage risks of awards to public international organizations."],
  ["Yemen", "USAID Bureau for Humanitarian Assistance", "Sarah Charles"])
e("0-000-22-013-C", "Payment Integrity Compliance (PIIA), FY 2021", "Audit (improper payments compliance)",
  "GKA, P.C., under contract to OIG, concluded that USAID complied with the Payment Integrity Information Act for FY 2021, but its data on PaymentAccuracy.gov did not reconcile with its Agency Financial Report.",
  ["One recommendation to the Chief Financial Officer."])
e("9-000-22-001-P", "Strategic Workforce Planning", "Audit",
  "USAID did not reach congressionally funded staffing levels despite hiring plans, and it lacked a definition of \"skill gap\" and any central tracking of skill gaps across its hiring mechanisms.",
  ["USAID planned to reach 1,600 Civil Service and 1,850 Foreign Service staff by the end of FY 2021 but missed its targets.",
   "Funded staffing levels for each unit were not set until the February 2020 workforce plan.",
   "USAID had trouble communicating changes to its hiring processes."],
  ["US Congress", "Peter Malnak"])
e("8-199-22-002-P", "Countering Malign Kremlin Influence (CMKI) Framework", "Audit",
  "USAID's Europe and Eurasia Bureau did not document the deliberative process, including risks, when it designed its Countering Malign Kremlin Influence development framework, and did not engage all stakeholders.",
  ["The Countering America's Adversaries Through Sanctions Act directed existing funds to this programming; it created no new money.",
   "Selected missions in Azerbaijan, Georgia, Kosovo and Ukraine were reviewed for how they integrated the framework.",
   "USAID missed chances to monitor risks and coordinate with stakeholders."],
  ["Foreign Malign Influence", "USAID Europe & Eurasia Bureau", "Russia", "Ukraine", "Georgia", "Azerbaijan", "Kosovo", "USAID Ukraine", "USAID Georgia", "National Security Council", "State Department", "Margot Ellis"])
e("8-000-22-001-P", "Water, Sanitation and Hygiene (WASH) High-Priority Countries", "Audit",
  "USAID faced challenges directing WASH assistance to the countries with the greatest need under the Senator Paul Simon Water for the World Act, and did not report complete and timely information to Congress.",
  ["USAID did not document how it designated high-priority countries or interpreted the Act's key terms.",
   "From FY 2016 to 2019 high-priority countries did not get the required 50 percent of WASH funding.",
   "The Act required them to be the \"primary recipients\" without defining the term."],
  ["US Congress", "USAID Bureau for Legislative and Public Affairs", "WHO", "UNICEF"],
  to='Maura Barry, Senior Deputy Assistant Administrator and Interim Global Water Coordinator, Bureau for Resilience and Food Security; Diala Jadallah-Redding, Deputy Assistant Administrator, Bureau for Legislative and Public Affairs', frm='David Thomanek, Audit Director, OIG Middle East and Eastern Europe Regional Office')
e("4-936-22-001-P", "PEPFAR in Africa – Local Partners", "Audit",
  "USAID expanded its use of local partners in PEPFAR programs in Africa, but its budgets were not on track for local partner funding goals and it should reassess local partner capacity.",
  ["Aggressive time frames set by the State Department's Office of the Global AIDS Coordinator and low starting baselines slowed progress.",
   "South Africa was the only mission that did not increase PEPFAR funding to local partners.",
   "17 of the 20 African missions reviewed had strategies aligned with the Local Partner Strategy."],
  ["USAID Global Health Bureau", "State Department", "South Africa", "Nigeria", "Kenya", "Zimbabwe", "Zambia", "Uganda", "Tanzania", "Mozambique", "Health Information"])
e("A-000-22-005-C", "Information Security Program (FISMA), FY 2021", "Audit (FISMA)",
  "CliftonLarsonAllen, under contract to OIG, concluded that USAID implemented an effective information security program for FY 2021, reaching an overall Managed and Measurable maturity level.",
  ["Recommendations to the Chief Information Officer addressed remaining weaknesses."],
  ["Cybersecurity", "Department of Homeland Security", "USAID Office of the Chief Information Officer"])
e("5-000-22-002-P", "Cost Sharing in Asia", "Audit",
  "USAID's Asia Bureau should improve guidance and training so missions verify awardees' cost-sharing contributions: four of six missions reviewed had gaps.",
  ["No gaps in Burma and Cambodia; in Bangladesh, Indonesia, Nepal and Pakistan neither missions nor external auditors verified contributions.",
   "Training for external auditors did not lead them to verify reported cost sharing."],
  ["USAID Asia Bureau", "Bangladesh", "Indonesia", "Nepal", "Pakistan", "Burma", "Cambodia"])
e("5-000-22-001-P", "Third-Party Monitoring in Bangladesh, Nepal and Pakistan", "Audit",
  "Improved guidance and processes would strengthen USAID's use of third-party monitors in Bangladesh, Nepal and Pakistan; issues monitors found were not always resolved on time or documented.",
  ["USAID had no formal process with defined roles to track and resolve issues raised by monitoring contractors.",
   "Earlier OIG audits (Afghanistan, Lake Chad) found similar gaps, including no criteria for when a monitor is needed."],
  ["Bangladesh", "Nepal", "Pakistan", "USAID Asia Bureau", "Sepideh Keyvanshad", "Research & Monitoring"])
e("0-000-22-005-C", "Financial Statements, FY 2021 and 2020", "Audit (financial statements)",
  "GKA, P.C., under contract to OIG, gave an unmodified opinion on USAID's FY 2021 and 2020 financial statements and found no material weaknesses or significant deficiencies.",
  [], ["U.S. Department of Agriculture", "U.S. International Development Finance Corporation"])
e("0-000-22-002-C", "DATA Act Compliance, FY 2021", "Audit (DATA Act)",
  "Brown & Company, under contract to OIG, concluded that USAID complied with the DATA Act in FY 2021; its fourth-quarter FY 2020 data met the 59 OMB and Treasury data standards in all material respects.",
  ["Recommendations to the Chief Financial Officer addressed the weaknesses found."])

# FY2023: audits and memos
e("8-294-23-003-P", "West Bank and Gaza Risk Assessment After Funding Resumed", "Audit",
  "USAID/West Bank and Gaza followed Agency guidance in identifying and assessing risks after funding and programming resumed, but did not document its deliberative process and did not identify security, legal, fiduciary or IT risks.",
  ["The mission did not record the assumptions and methods behind its risk profiles.",
   "It missed the benefits of a transparent process involving all key stakeholders."],
  ["West Bank and Gaza", "Israel", "State Department"])
e("5-000-23-001-P", "Counter-Trafficking in Persons in Asia", "Audit",
  "Selected USAID missions in Asia did not fully follow the Counter-Trafficking in Persons (C-TIP) Policy's programming objectives or consistently enforce implementers' trafficking-prevention requirements; better guidance and training would help.",
  ["Missions did not consistently integrate C-TIP across sectors or engage trafficking survivors.",
   "C-TIP coordinators at USAID/RDMA, Central Asia and the Philippines and Pacific Islands mission were untrained and their duties were not in their position descriptions.",
   "Missions did not consistently monitor implementers' compliance with TIP prevention and detection requirements."],
  ["USAID RDMA", "USAID Philippines", "USAID DRG Bureau", "State Department", "Philippines", "Thailand", "Mongolia", "Migration & Human Smuggling", "Paloma Adams-Allen", "Isobel Coleman", "Toayoa Aldridge"])
e("A-000-23-004-C", "Information Security Program (FISMA), FY 2023", "Audit (FISMA)",
  "CliftonLarsonAllen, under contract to OIG, concluded that USAID generally implemented an effective information security program for FY 2023, with weaknesses in risk management, configuration management and identity and access management.",
  [], ["Cybersecurity", "CISA", "Jason Gray"])
e("0-000-23-010-C", "Purchase Card Risk Assessment, FY 2022", "Audit (charge card risk assessment)",
  "GKA, P.C., under contract to OIG, rated the risk of improper purchases through USAID's purchase card program in FY 2022 as low, but cardholders and approving officials did not keep supporting documents and training records as required.",
  ["Recommendations to the Chief Financial Officer on documentation and monitoring."])
e("0-000-23-009-C", "Travel Card Program Compliance, FY 2022", "Audit (travel card)",
  "GKA, P.C., under contract to OIG, concluded that USAID's travel card program complied with the Government Charge Card Abuse Prevention Act in FY 2022, with low risk and effective controls. USAID gave no formal management response.")
e("9-000-23-001-P", "Northern Central America Humanitarian Response and Sanctioned Groups", "Audit",
  "The Bureau for Humanitarian Assistance took steps to mitigate fraud risks in its Northern Central America response, but did not consistently follow its guidance on assessing risks from sanctioned groups, approving 7 of 14 awards without the required assessment.",
  ["BHA did not make sure applicants followed external guidance on sanctioned-group risk in the region.",
   "Covers humanitarian awards in El Salvador, Guatemala and Honduras."],
  ["USAID Bureau for Humanitarian Assistance", "El Salvador", "Guatemala", "Honduras", "Migration & Human Smuggling", "Sarah Charles"])
e("0-000-23-006-C", "Payment Integrity Compliance (PIIA), FY 2022", "Audit (improper payments compliance)",
  "GKA, P.C., under contract to OIG, concluded that USAID complied with the Payment Integrity Information Act for FY 2022 and made recommendations on the weaknesses it found.")
e("8-263-23-002-P", "Egypt Higher Education Programs", "Audit",
  "USAID/Egypt's education office did not always document how it set performance indicator targets or why results differed from them, and for one activity did not track most indicators.",
  ["In all four activities reviewed, the office did not fully document links between work activities and results.",
   "Better use of information would help maximize graduates' workforce development and the strength of Egyptian universities."],
  ["Egypt"])
e("8-278-23-001-P", "Jordan Cash Transfer Program", "Audit",
  "USAID generally followed the grant agreement and Agency policy in managing the Jordan cash transfer program, with some due diligence exceptions, including an outdated institutional risk assessment.",
  ["The 2021 cash transfer supported debt payments and general budget support and stayed within the government's expenditures and debt.",
   "USAID/Jordan did not update its institutional risk assessment for the program's life and its higher funding."],
  ["Jordan", "USAID Jordan", "State Department", "Congressional Research Service"])
e("0-000-23-001-C", "Financial Statements, FY 2022 and 2021", "Audit (financial statements)",
  "GKA, P.C., under contract to OIG, gave an unmodified opinion on USAID's FY 2022 and 2021 financial statements. It found no material weaknesses but reported two significant deficiencies.",
  [], ["U.S. Department of Agriculture", "USAID Office of the Chief Information Officer"])

# FY2024: audits and memos
RODGERS = "Jamie J. Rodgers, Director, Office of Acquisition and Assistance, USAID Bureau for Management"
ALDRIDGE = "Toayoa D. Aldridge, Assistant Inspector General for Audits, Inspections, and Evaluations"
MITCHELL = "Reginald W. Mitchell, Chief Financial Officer, USAID"
e("A-000-24-005-C", "Information Security Program (FISMA), FY 2024", "Audit (FISMA)",
  "RMA Associates, under contract to OIG, concluded that USAID implemented an effective information security program for FY 2024, but longstanding weaknesses persisted in identity and access management and continuous monitoring.",
  ["Recommended that the Chief Information Officer have USAID's risk management council track the risk of untimely fixes as a significant deficiency."],
  ["Cybersecurity", "USAID Office of the Chief Information Officer", "Jason Gray", "Sepideh Keyvanshad", "Paul Martin"],
  to="Jason Gray, Chief Information Officer; Sepideh Keyvanshad, Acting Chief Human Capital Officer", frm="Paul K. Martin, Inspector General")
e("A-000-24-004-P", "Cloud Computing Controls", "Audit",
  "USAID did not consistently follow three of five requirements for procuring and monitoring cloud services: cost-benefit and alternatives analyses, approval of acquisition plans, and service-level agreement monitoring.",
  ["OCIO officials did not follow the ADS on cloud procurement.",
   "Recommendations addressed protecting Agency data in the cloud."],
  ["Cybersecurity", "USAID Office of the Chief Information Officer", "Jason Gray", "Paul Martin"],
  to="Jason K. Gray, Chief Information Officer; Zecharia S. Kahn, IT Operations Division Chief; Sheila D. Wright, Deputy Chief Human Capital Officer", frm="Paul K. Martin, Inspector General")
e("0-000-24-008-C", "Travel Card Program Compliance, FY 2023", "Audit (travel card)",
  "GKA, P.C., under contract to OIG, concluded that USAID's travel card program complied with the Government Charge Card Abuse Prevention Act in FY 2023, with low assessed risk. USAID gave no formal management response.",
  [], ["Toayoa Aldridge"], to=MITCHELL, frm=ALDRIDGE)
e("0-000-24-009-C", "Purchase Card Risk Assessment, FY 2023", "Audit (charge card risk assessment)",
  "GKA, P.C., under contract to OIG, rated the risk of improper purchases through USAID's purchase card program in FY 2023 as low, but management did not enforce its policies for monitoring cardholders.",
  ["Recommendations to the Chief Financial Officer and the Office of Acquisition and Assistance."],
  ["Toayoa Aldridge"], to=MITCHELL, frm=ALDRIDGE)
e("5-000-24-002-P", "Climate Strategy Information Quality", "Audit",
  "USAID did not have quality data to support its 2022–2030 climate strategy: FACTS Info did not deliver quality results data, and its performance management process produced little useful information on mitigation results.",
  ["USAID could not assess the success of its climate mitigation efforts.",
   "The strategy follows President Biden's 2021 executive order on the climate crisis."],
  ["State Department", "U.S. International Development Finance Corporation", "USAID India", "USAID Indonesia", "India", "Indonesia", "Dina Esposito", "Gillian Caldwell"])
e("4-000-24-002-P", "PRC Influence Programming in Africa (Memorandum)", "Memorandum (audit report withheld as SBU)",
  "A one-page memo acknowledging an audit of whether selected USAID missions in Africa shifted programming to respond to the influence of the People's Republic of China under the 2018 Clear Choice Framework. At USAID's request the full report was labeled Sensitive but Unclassified and not published.",
  ["Three recommendations: two closed and one resolved but open."],
  ["China", "Foreign Malign Influence"],
  to='Not stated (a memorandum acknowledging the report)', frm='USAID Office of Inspector General')
e("3-000-24-005-U", "COVID-19 Costs Incurred by World Vision", "Audit (incurred costs)",
  "Kearney & Company, under contract to OIG, found that World Vision met three of eight objectives and did not meet four, questioning \\$3.1 million in labor costs it could not accurately allocate.",
  ["World Vision lacked a sufficient process to allocate labor costs to the cost objective: \\$3,098,895 questioned.",
   "One sampled cost allocation was unsupported: \\$144,372 questioned."],
  [], ["World Vision (no vault note)"], to=RODGERS, frm=ALDRIDGE)
e("3-000-24-007-U", "COVID-19 Costs Incurred by Catholic Relief Services", "Audit (incurred costs)",
  "Kearney & Company, under contract to OIG, found that Catholic Relief Services–United States Conference of Catholic Bishops complied with its awards and that its COVID-19 costs were allowable, allocable and reasonable. No findings.",
  ["USAID did not require the recipient to separate COVID-19 from other funds in expenditure reports, so the tested population could not be fully reconciled."],
  [], ["Catholic Relief Services (no vault note)"], to=RODGERS, frm=ALDRIDGE)
e("3-000-24-013-U", "COVID-19 Costs Incurred by the International Rescue Committee", "Audit (incurred costs)",
  "Kearney & Company, under contract to OIG, found that the International Rescue Committee's COVID-19 costs were allowable, allocable and reasonable, with one finding: two reports lacked the environmental information the award required.",
  ["USAID did not require IRC to separate COVID-19 from other funds in its reports."],
  ["International Rescue Committee"], to=RODGERS, frm=ALDRIDGE)
e("3-000-24-012-U", "COVID-19 Costs Incurred by Right to Care", "Audit (incurred costs)",
  "Kearney & Company, under contract to OIG, found that Right to Care complied with its award and that its COVID-19 costs were allowable, allocable and reasonable. No findings.",
  ["Activities in South Africa, Lesotho and Malawi."], ["South Africa"], ["Right to Care (no vault note)"], to=RODGERS, frm=ALDRIDGE)
e("3-000-24-011-U", "COVID-19 Costs Incurred by JSI Research & Training", "Audit (incurred costs)",
  "Kearney & Company, under contract to OIG, found that JSI Research & Training Institute complied with its awards and that its COVID-19 costs were allowable, allocable and reasonable. No findings.",
  [], [], ["JSI Research & Training Institute (no vault note)"], to=RODGERS, frm=ALDRIDGE)
e("3-000-24-010-U", "COVID-19 Costs Incurred by Save the Children", "Audit (incurred costs)",
  "Kearney & Company, under contract to OIG, found that Save the Children complied with its awards and that its COVID-19 costs were allowable, allocable and reasonable. No findings.",
  [], [], ["Save the Children (no vault note)"], to=RODGERS, frm=ALDRIDGE)
e("3-000-24-009-U", "COVID-19 Costs Incurred by Chemonics", "Audit (incurred costs)",
  "Kearney & Company, under contract to OIG, found that Chemonics International complied with its awards and that its COVID-19 costs were allowable, allocable and reasonable. No findings.",
  [], ["Chemonics"], to=RODGERS, frm=ALDRIDGE)
e("3-000-24-008-U", "COVID-19 Costs Incurred by Abt Associates", "Audit (incurred costs)",
  "Kearney & Company, under contract to OIG, found that Abt Associates complied with its awards and that its COVID-19 costs were allowable, allocable and reasonable. No findings.",
  [], [], ["Abt Associates (no vault note)"], to=RODGERS, frm=ALDRIDGE)
e("3-000-24-006-U", "COVID-19 Costs Incurred by CARE USA", "Audit (incurred costs)",
  "Kearney & Company, under contract to OIG, found that CARE USA complied with its awards and that its COVID-19 costs were allowable, allocable and reasonable. No findings.",
  [], [], ["CARE USA (no vault note)"], to=RODGERS, frm=ALDRIDGE)
e("3-000-24-004-U", "COVID-19 Costs Incurred by FHI 360", "Audit (incurred costs)",
  "Kearney & Company, under contract to OIG, found that FHI 360's COVID-19 costs were allowable, allocable and reasonable, with one finding: it billed a compensated personal absence rate not in its negotiated indirect cost rate agreement.",
  [], ["FHI 360"], to=RODGERS, frm=ALDRIDGE)
e("3-000-24-003-U", "COVID-19 Costs Incurred by Jhpiego", "Audit (incurred costs)",
  "Kearney & Company, under contract to OIG, found that Jhpiego's COVID-19 costs were allowable, allocable and reasonable, with one internal control finding: its policies lacked detail on approvals for access revocation, onboarding and salary decisions.",
  [], ["JHPIEGO"], to=RODGERS, frm=ALDRIDGE)
e("9-000-24-004-P", "Pre-Award Risk Management of Local Entities in Latin America", "Audit",
  "USAID and the Inter-American Foundation missed opportunities to manage the risks of awards to local entities in Latin America and the Caribbean, including required drug-trafficking reviews.",
  ["Two of three USAID missions did not request or document the required reviews for known involvement with drug trafficking.",
   "Two missions did not consistently obtain signed certifications of compliance with U.S. law and USAID policy.",
   "IAF did not follow some federal requirements and had no formal enterprise risk management framework.",
   "Missions reviewed: Dominican Republic, Mexico and Peru."],
  ["Dominican Republic", "Mexico", "Peru", "Isobel Coleman", "Colleen Allen", "Michael Camilleri", "Toayoa Aldridge"],
  ["Inter-American Foundation (no vault note)"],
  to='Sara Aviel, President and CEO, Inter-American Foundation; Isobel Coleman, Deputy Administrator for Policy and Programming; Colleen R. Allen, Assistant Administrator, Bureau for Management', frm='Toayoa D. Aldridge, Assistant Inspector General for Audits, Inspections, and Evaluations')
e("3-000-24-002-U", "COVID-19 Costs Incurred by International Medical Corps", "Audit (incurred costs)",
  "Kearney & Company, under contract to OIG, found that International Medical Corps complied with its awards and that its COVID-19 costs were allowable, allocable and reasonable. No findings.",
  [], [], ["International Medical Corps (no vault note)"], to=RODGERS, frm=ALDRIDGE)
e("0-000-24-006-C", "Payment Integrity Compliance (PIIA), FY 2023", "Audit (improper payments compliance)",
  "GKA, P.C., under contract to OIG, concluded that USAID complied with the Payment Integrity Information Act for FY 2023; none of its programs reported improper payments above the statutory threshold.",
  ["A prior-year recommendation to the Office of the Chief Financial Officer remained."], ["Toayoa Aldridge"])
GAWANDE = "Dr. Atul Gawande, Assistant Administrator, USAID Bureau for Global Health"
MASON = "Rob Mason, Audit Director, OIG Africa Regional Office"
ARPA = ["USAID Global Health Bureau", "USAID COVID-19 Task Force", "Health Information"]
e("4-936-24-001-U", "ARPA COVID-19 Vaccine Readiness", "Audit (American Rescue Plan Act funds)",
  "Williams, Adley & Company, under contract to OIG, concluded that USAID allocated, spent and monitored American Rescue Plan Act funds for COVID-19 vaccine readiness (Congressional Notification #18) as intended.",
  ["Fieldwork in 12 countries, including Bangladesh, Ghana, Indonesia, the Philippines, South Africa and Vietnam.",
   "All eleven activities fit the notification's strategic areas and stayed within its funding limits."],
  ARPA + ["WHO", "UNICEF", "Philippines", "South Africa", "Ghana"], to=GAWANDE, frm=MASON)
e("4-936-24-002-U", "ARPA Global Health COVID-19 Response", "Audit (American Rescue Plan Act funds)",
  "Williams, Adley & Company, under contract to OIG, concluded that activities funded under Congressional Notification #164 for USAID's global health COVID-19 response were consistent with the notification and properly monitored.",
  ["Fieldwork in 16 countries; obligations stayed within the \\$400 million notified.",
   "Funds supported oxygen and clinical care, pharmaceuticals and health commodities."],
  ARPA + ["WHO", "JHPIEGO", "Philippines", "Georgia", "Ghana", "Bangladesh"], to=GAWANDE, frm=MASON)
e("4-936-24-003-U", "PEPFAR Funds Adapted for COVID-19", "Audit (American Rescue Plan Act funds)",
  "Williams, Adley & Company, under contract to OIG, found that USAID developed, submitted and approved its adaptations of PEPFAR funds for COVID-19 (about \\$20.3 million by June 2023) in line with guidance, but could not confirm the total because State Department data had errors.",
  ["A judgmental sample of \\$10.3 million was compatible with PEPFAR priorities.",
   "The State Department's PEPFAR office kept the adaptation data, which limited the audit's scope."],
  ARPA + ["State Department", "South Africa"], to=GAWANDE, frm=MASON)
e("4-936-24-004-U", "ARPA COVID-19 Rapid Response Commodities", "Audit (American Rescue Plan Act funds)",
  "Williams, Adley & Company, under contract to OIG, concluded that commodities bought for COVID-19 rapid response under Congressional Notifications #41 and #165 were used as intended and matched host-government priorities, and that USAID coordinated with other donors.",
  ["Fieldwork in eight countries, including Bangladesh, Mozambique, the Philippines, South Africa and Vietnam."],
  ARPA + ["WHO", "UNICEF", "FHI 360", "Philippines", "South Africa", "Mozambique", "Bangladesh"], to=GAWANDE, frm=MASON)
e("4-936-24-005-U", "ARPA Funds for PEPFAR", "Audit (American Rescue Plan Act funds)",
  "Williams, Adley & Company, under contract to OIG, found that USAID obligated nearly \\$125.7 million in American Rescue Plan Act funds for PEPFAR across 46 countries, allocated through PEPFAR's planning process; all but one activity was completed on time.",
  ["Other matter: PEPFAR ARPA obligations in Kenya were not timely."],
  ARPA + ["State Department", "CDC", "Kenya"], to=GAWANDE, frm=MASON)
e("4-936-24-006-U", "ARPA COVID-19 Oxygen Ecosystem Program", "Audit (American Rescue Plan Act funds)",
  "Williams, Adley & Company, under contract to OIG, found that USAID selected countries for COVID-19 oxygen support as notified and monitored the projects properly, but liquid oxygen systems in seven countries were delayed by implementation problems.",
  ["Countries: Eswatini, Ghana, Lesotho, Malawi, Mozambique, Tanzania and Vietnam."],
  ARPA + ["FHI 360", "Ghana", "Vietnam", "Malawi", "Mozambique", "Tanzania"], to=GAWANDE, frm=MASON)
e("9-000-24-003-P", "New Partnerships Initiative", "Audit",
  "USAID gave technical assistance to support its New Partnerships Initiative for new and local partners, but faced problems with data reliability, partner inexperience and mission staff capacity.",
  ["NPI's indicator depended on data USAID did not control; unlike earlier initiatives, no central Agency-wide targets were set.",
   "Earlier localization efforts (OIG 2007, GAO 2014) hit similar workload, capacity and reporting problems."],
  ["Samantha Power"])
e("9-000-24-002-P", "Fixed Amount Awards Risk Assessments", "Audit",
  "USAID conducted risk assessments before issuing the sampled fixed amount awards and made sure milestones were completed under the awards' terms.",
  ["Two missions did not use the required eligibility checklist, though their reviews covered the same risk areas."],
  [])
e("3-000-24-001-U", "Negotiated Indirect Cost Rate Agreements", "Audit",
  "Williams, Adley & Company, under contract to OIG, could not determine how well USAID managed implementers' indirect costs because USAID had no system tracking indirect cost data, but found that improvements were needed.",
  ["Scope limitation: no list of implementers using the de minimis rate or non-USAID rate agreements for FY 2016–2021.",
   "Improvements needed to make sure indirect costs are negotiated and applied per government-wide and USAID rules."],
  ["Toayoa Aldridge"])
e("9-000-24-001-P", "Democratic Backsliding in Latin America and the Caribbean", "Audit",
  "Practical guidance and better internal coordination could strengthen USAID's response to democratic backsliding in Latin America and the Caribbean; missions had not always coordinated with the DRG Center.",
  ["Reviewed missions: El Salvador, Guatemala and Paraguay.",
   "The report notes the 2023 Guatemalan election, whose results Secretary Blinken endorsed."],
  ["Democratic Backsliding & Authoritarianism", "USAID DRG Bureau", "USAID LAC Bureau", "USAID Guatemala", "El Salvador", "Guatemala", "Paraguay", "State Department", "V-Dem", "Shannon Green", "Marcela Escobari"])
e("5-000-24-001-P", "Rohingya Crisis – Humanitarian to Development Transition", "Audit",
  "Ongoing challenges limited USAID's ability to move from humanitarian to development assistance in the Rohingya crisis; USAID had no overall strategy, largely because of the volatile situation in Burma.",
  ["USAID used separate governing documents instead of an overall Rohingya strategy.",
   "Addressed to BHA, the Asia Bureau and the Bangladesh and Burma missions."],
  ["Bangladesh", "Burma", "USAID Bureau for Humanitarian Assistance", "USAID Asia Bureau", "State Department", "Sarah Charles", "Michael Schiffer", "Isobel Coleman"],
  to='Sarah Charles, Assistant to the Administrator, BHA; Michael Schiffer, Assistant Administrator, Bureau for Asia; Reed Aeschliman, Mission Director, USAID/Bangladesh; John Groarke, Mission Director, USAID/Burma', frm='Christine M. Byrne, Deputy Assistant Inspector General for Audit')
e("0-000-24-001-C", "Financial Statements, FY 2023 and 2022", "Audit (financial statements)",
  "GKA, P.C., under contract to OIG, gave an unmodified opinion on USAID's FY 2023 and 2022 financial statements.",
  [], ["U.S. Department of Agriculture", "Toayoa Aldridge"])
e("4-000-24-001-P", "COVID-19 Expedited Procurement Procedures", "Audit",
  "USAID lacked complete and accurate information on how often it used its outbreak expedited procurement procedures for COVID-19, and several award files lacked required justification and approval documents.",
  ["USAID did not consistently report its use of other than full and open competition.",
   "The Office of Acquisition and Assistance did not consistently track reported information."],
  ["USAID Global Health Bureau", "WHO"])
e("8-121-24-001-P", "Ukraine Award Modifications", "Audit",
  "USAID/Ukraine adjusted its processes and strategies to support Ukraine's recovery goals; modifications to selected awards aligned with its framework, but documentation of awardees' past performance was incomplete.",
  ["The mission considered awardees' capacity to absorb more funds and kept modifications within existing sectors.",
   "Initial proposals did not document past performance, and modification files lacked current performance information."],
  ["Ukraine", "USAID Ukraine", "Russia"])

# ---------------------------------------------------------------------------------------------------------------
# Overseas contingency operations: Lead IG quarterly reports to Congress and oversight plans.
# Keyed by file name. The note title is `short` (these reports have no OIG report number).
LIG = "Lead Inspector General quarterly report to Congress"
OIR = ["Iraq", "Syria", "Department of Defense", "State Department", "USAID Bureau for Humanitarian Assistance"]
OFS = ["Afghanistan", "Department of Defense", "State Department"]
EAF = ["Somalia", "Libya", "Mali", "Niger", "Nigeria", "Burkina Faso", "Chad", "Department of Defense", "State Department"]
OPE = ["Philippines", "Department of Defense", "State Department", "USAID Bureau for Humanitarian Assistance"]


def q(fname, title, summary, findings=(), ties=(), rtype=LIG, passing=()):
    e(fname, title, rtype, summary, findings, ties, passing, to="U.S. Congress",
      frm="Lead IG agencies: DoD OIG (Lead IG), State OIG and USAID OIG")


# FY2020
q("OPE-P_Philippines Lead Inspector General Report to the Congress of the United States, July 1, 2020 - September 30, 2020_Q4_Sep2020.pdf",
  "Lead IG Report - Operation Pacific Eagle (Philippines), Jul-Sep 2020",
  "The final Lead IG report on Operation Pacific Eagle–Philippines: Lead IG authority ended because funding for the operation fell below \\$100 million a year. It covers ISIS-East Asia, counterterrorism support and USAID's assistance in Mindanao.",
  ["USAID reported that objectives such as \"countering violent extremism\" were not defined consistently across its offices."],
  OPE + ["USAID Asia Bureau", "Ann Calvaresi Barr"])
q("Operation Inherent Resolve Lead Inspector General Quarterly Report to Congress July 1, 2020 to September 30, 2020.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Jul-Sep 2020",
  "Operation Inherent Resolve moved to Phase IV: the Coalition ended training in Iraq, shifted to advising and enabling partner forces, and conducted fewer partnered operations in Syria.",
  ["A new Military Advisory Group replaced Task Force–Iraq.", "Because of COVID-19, the State and USAID IGs did not contribute to the classified appendix."],
  OIR + ["UNDP", "Ann Calvaresi Barr", "Joey Hood"])
q("Operation Freedom's Sentinel Quarterly Report to Congress, July 1, 2020-September 30, 2020.PDF",
  "Lead IG Report - Operation Freedom's Sentinel (Afghanistan), Jul-Sep 2020",
  "Afghan Peace Negotiations between the Afghan government and the Taliban began in Qatar after months of delay over prisoner releases; the Taliban largely refrained from attacking U.S. and coalition forces.",
  ["U.S. forces struck Taliban fighters only to defend Afghan forces under attack."],
  OFS + ["Pakistan", "Qatar", "NATO", "Ann Calvaresi Barr"])
q("EA-NWA_Q3_June2020.pdf",
  "Lead IG Report - East Africa and North and West Africa Counterterrorism Operations, Apr-Jun 2020",
  "COVID-19 spread across Africa; violent extremist groups in the Sahel exploited it, though U.S. Africa Command saw no change in their tactics. USAFRICOM conducted 7 airstrikes in Somalia, down from 33.",
  [], EAF + ["USAID Bureau for Humanitarian Assistance", "USAID OTI", "Ann Calvaresi Barr"])
q("Operation Inherent Resolve Lead Inspector General Quarterly Report to Congress April 1, 2020 to June 30, 2020.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Apr-Jun 2020",
  "The United States and Iraq launched a Strategic Dialogue on 11 June as the campaign faced COVID-19, Iraq's economic strain and Iranian-backed militias; ISIS did not sustain its surge.",
  [], OIR + ["Iran", "Ann Calvaresi Barr"])
q("LIG_OCO_Q2Mar20_EA-NWA_FINAL_0.pdf",
  "Lead IG Report - East Africa and North and West Africa Counterterrorism Operations, Jan-Mar 2020",
  "Covers U.S. efforts to degrade al-Qaeda, ISIS affiliates and other violent extremist organizations in Africa as COVID-19 arrived; no VEO attacks were launched in Libya, and diplomacy to end its civil war stalled.",
  [], EAF + ["Kenya", "Cameroon", "USAID OTI", "Ann Calvaresi Barr"])
q("LIG_OFS_Q3_Jun20_0.pdf",
  "Lead IG Report - Operation Freedom's Sentinel (Afghanistan), Apr-Jun 2020",
  "An interagency review examined Taliban compliance with the February 2020 U.S.-Taliban agreement, under which the United States would withdraw all forces in two phases if the Taliban met counterterrorism commitments.",
  [], OFS + ["Iran", "Pakistan", "Ann Calvaresi Barr"])
q("OPE-P_Q3_June2020.pdf",
  "Lead IG Report - Operation Pacific Eagle (Philippines), Apr-Jun 2020",
  "ISIS–East Asia kept fighting Philippine forces during the COVID-19 pandemic, including its deadliest attack in 15 months on Jolo, and a cell was disrupted near Manila.",
  [], OPE + ["USAID Asia Bureau", "Ann Calvaresi Barr"])
q("Operation Inherent Resolve Lead Inspector General Quarterly Report to Congress January 1, 2020 to March 31, 2020.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Jan-Mar 2020",
  "Iranian activity and COVID-19 led to pauses in the campaign: the Coalition halted training and support to Iraqi forces for most of January over force protection, and Iraq suspended training in March.",
  [], OIR + ["Iran", "Ann Calvaresi Barr"])
q("OFS_Q2_Mar2020_0.pdf",
  "Lead IG Report - Operation Freedom's Sentinel (Afghanistan), Jan-Mar 2020",
  "The United States and the Taliban signed their agreement on 29 February 2020: U.S. forces would drop from about 13,000 to 8,600 within 135 days and leave entirely if the Taliban met its commitments.",
  [], OFS + ["Iran", "Pakistan", "Ann Calvaresi Barr"])
q("OPEP_Q2_Mar2020.pdf",
  "Lead IG Report - Operation Pacific Eagle (Philippines), Jan-Mar 2020",
  "The Philippine government gave notice that it would withdraw from the Visiting Forces Agreement with the United States, starting a 180-day clock.",
  [], OPE + ["Ann Calvaresi Barr"])
q("Operation Freedom's Sentinel Quarterly Report to Congress, October 1, 2019- December 31, 2019.PDF",
  "Lead IG Report - Operation Freedom's Sentinel (Afghanistan), Oct-Dec 2019",
  "Violence continued as President Trump restarted U.S.-Taliban talks in Doha in December 2019; the Taliban pursued a \"fight and talk\" strategy.",
  [], OFS + ["Qatar", "Ann Calvaresi Barr", "Joey Hood"])
q("Q1 EA-NW Africa LIGReport FINAL.pdf",
  "Lead IG Report - East Africa and North and West Africa Counterterrorism Operations, Oct-Dec 2019",
  "Covers the two U.S. Africa Command counterterrorism operations against al-Qaeda and ISIS affiliates in East Africa and North and West Africa, including Somalia, Libya and the Sahel.",
  [], EAF + ["Kenya", "Ann Calvaresi Barr", "Mark Green"])
q("OPEP_Q1_Dec2019.pdf",
  "Lead IG Report - Operation Pacific Eagle (Philippines), Oct-Dec 2019",
  "ISIS–East Asia showed no change in strength or tactics and stayed confined to the southern Philippines; coordinated bombings hit Mindanao in December 2019.",
  [], OPE + ["Ann Calvaresi Barr"])
q("OIR Quarterly Report - FY20 Q1.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Oct-Dec 2019",
  "U.S. forces paused operations against ISIS to focus on force protection after Iranian-aligned militias attacked Coalition bases and a Kata'ib Hezbollah strike killed a U.S. contractor; U.S. strikes followed.",
  [], OIR + ["Iran", "Turkey", "Ann Calvaresi Barr", "Joey Hood"])

# FY2021
q("Operation Freedom's Sentinel Lead Inspector General Quarterly Report to Congress July 1, 2021- September 30, 2021.pdf",
  "Lead IG Report - Operation Freedom's Sentinel (Afghanistan), Jul-Sep 2021",
  "The 26th and final full report on Operation Freedom's Sentinel covers the U.S. withdrawal from Afghanistan and the collapse of the Afghan government and military, which General Mark Milley called a \"strategic failure\".",
  ["Covers the evacuation, disposition of U.S. property, the status of terrorism in Afghanistan and humanitarian assistance."],
  OFS + ["USAID Bureau for Humanitarian Assistance", "Qatar", "Antony Blinken", "Joe Biden", "Thomas Ullom"])
q("FY2022_LEAD_IG_COP_OCO.pdf",
  "Comprehensive Oversight Plan for Overseas Contingency Operations, FY 2022",
  "The Lead IG agencies' joint oversight plan for FY 2022 covering Afghanistan, Iraq and Syria and other contingency operations, prepared under Section 8L of the Inspector General Act.",
  [], ["Afghanistan", "Iraq", "Syria", "Department of Defense", "State Department", "Thomas Ullom"], rtype="Comprehensive oversight plan")
q("LEAD INSPECTOR GENERAL FOR OPERATION INHERENT RESOLVE QUARTERLY REPORT JULY 1, 2021 - SEPTEMBER 30, 2021.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Jul-Sep 2021",
  "The United States and Iraq announced that U.S. forces would move fully to training, advising and intelligence-sharing by 31 December 2021, with no U.S. combat role in Iraq.",
  [], OIR + ["Iran", "Thomas Ullom"])
q("Operation Freedom's Sentinel Quarterly Report to Congress, April 1, 2021-June 30, 2021.PDF",
  "Lead IG Report - Operation Freedom's Sentinel (Afghanistan), Apr-Jun 2021",
  "The Biden administration announced U.S. and NATO forces would leave Afghanistan by September 2021; the Taliban increasingly challenged the Afghan government as U.S. assets moved out of the country.",
  [], OFS + ["USAID Bureau for Humanitarian Assistance", "USAID OTI", "NATO", "Antony Blinken", "Joe Biden", "Thomas Ullom"])
q("Operation Inherent Resolve Quarterly Report to Congress, April 1, 2021-June 30, 2021.PDF",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Apr-Jun 2021",
  "Incremental progress toward preventing an ISIS resurgence; partner forces still relied on Coalition support and ISIS remained a low-level insurgency.",
  [], OIR + ["Iran", "Joey Hood", "Thomas Ullom"])
q("Operation Freedom's Sentinel Quarterly Report to Congress, January 1, 2021-March 31, 2021.PDF",
  "Lead IG Report - Operation Freedom's Sentinel (Afghanistan), Jan-Mar 2021",
  "The Biden administration reviewed Afghanistan policy, leading to the decision to begin withdrawing all U.S. forces on 1 May and finish by September, past the agreement's May deadline.",
  [], OFS + ["USAID Bureau for Humanitarian Assistance", "Thomas Ullom"])
q("Operation Inherent Resolve Lead Inspector General Quarterly Report to Congress January 1 2021-March 31 2020.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Jan-Mar 2021",
  "Little change in the counter-ISIS campaign; ISIS carried out a twin suicide bombing in Baghdad and exploited ethnic, religious and political tensions in Iraq.",
  [], OIR + ["Iran", "Antony Blinken", "Thomas Ullom"])
q("Operation Freedom's Sentinel Quarterly Report to Congress, October 1, 2020-December 31, 2020.PDF",
  "Lead IG Report - Operation Freedom's Sentinel (Afghanistan), Oct-Dec 2020",
  "The DoD cut U.S. forces in Afghanistan to 2,500 by 15 January 2021 under a November 2020 directive from President Trump; it was unclear whether the Taliban was meeting its commitments.",
  [], OFS + ["USAID Bureau for Humanitarian Assistance", "Thomas Ullom"])
q("Operation Inherent Resolve Lead Inspector General Quarterly Report to Congress October 1, 2020-December 31, 2020.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Oct-Dec 2020",
  "The Coalition, the Iraqi Security Forces and the Syrian Democratic Forces contained ISIS as a low-level insurgency unable to seize territory, though it exploited security gaps.",
  [], OIR + ["Thomas Ullom"])
q("LEAD IG EAST AFRICA AND NORTH AND WEST AFRICA COUNTERTERRORISM OPERATIONS.pdf",
  "Lead IG Report - East Africa and North and West Africa Counterterrorism Operations, Jul-Sep 2020",
  "The final Lead IG report on the East Africa and North and West Africa counterterrorism operations: Lead IG authority sunset after more than two years of oversight.",
  [], EAF + ["USAID Bureau for Humanitarian Assistance", "USAID OTI", "Ann Calvaresi Barr", "Mark Green"])
q("FY 2021 Comprehensive Oversight Plan – Overseas Contingency Operations.PDF",
  "Comprehensive Oversight Plan for Overseas Contingency Operations, FY 2021",
  "The Lead IG agencies' joint oversight plan for FY 2021 covering Afghanistan, Iraq and Syria and other contingency operations.",
  [], ["Afghanistan", "Iraq", "Syria", "Department of Defense", "State Department", "Ann Calvaresi Barr"], rtype="Comprehensive oversight plan")

# FY2022
q("OIR_Q4_Sep22_Gold_0.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Jul-Sep 2022",
  "ISIS attacks in Iraq and Syria stayed low in frequency and lethality, but ISIS remained a threat; U.S. forces killed senior ISIS leader Mahir al-Agal in Syria in July.",
  [], OIR + ["Iran", "Nicole Angarella"])
q("FY2023_COPOCO_Final.pdf",
  "Comprehensive Oversight Plan for Overseas Contingency Operations, FY 2023",
  "The Lead IG agencies' joint oversight plan for FY 2023 covering Afghanistan, Iraq and Syria and other contingency operations.",
  [], ["Afghanistan", "Iraq", "Syria", "Department of Defense", "State Department", "Nicole Angarella"], rtype="Comprehensive oversight plan")
q("Operation Enduring Sentinel Lead Inspector General Quarterly Report to Congress April 1, 2022 to June 30, 2022_0.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Apr-Jun 2022",
  "The DoD monitored terrorist threats in Afghanistan remotely and made no strikes during the quarter; just after it, a U.S. strike killed al-Qaeda leader Ayman al-Zawahiri in Kabul.",
  [], OFS + ["Pakistan", "Nicole Angarella"])
q("Lead Inspector General for Operation Inherent Resolve Quarterly Report to the United States Congress April 1, 2022 June 30, 2022.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Apr-Jun 2022",
  "ISIS attacks kept declining, but violence in Syria's al-Hol displaced persons camp was a particular concern; Coalition forces captured a senior ISIS bomb maker.",
  [], OIR + ["Turkey", "Nicole Angarella"])
q("Operation Enduring Sentinel Lead Inspector General Quarterly Report to Congress January 1 2022 to March 31 2022.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Jan-Mar 2022",
  "After the withdrawal the DoD relied on an \"over-the-horizon\" counterterrorism approach, mainly drones operating from Qatar, without bases in neighboring countries.",
  [], OFS + ["Qatar", "Thomas Ullom"])
q("Lead Inspector General for Operation Inherent Resolve Quarterly Report  January 1, 2022 – March 31, 2022.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Jan-Mar 2022",
  "ISIS attacked a detention facility in Syria in January; the Syrian Democratic Forces repelled it only with significant Coalition support, showing ISIS could still mount complex attacks.",
  [], OIR + ["Thomas Ullom"])
q("Operation Freedom's Sentinel Lead Inspector General Quarterly Report to Congress October 1 2021 to December 31 2021 (003).pdf",
  "Lead IG Report - Operation Freedom's Sentinel and Enduring Sentinel (Afghanistan), Oct-Dec 2021",
  "Operation Freedom's Sentinel ended in September 2021 and Operation Enduring Sentinel began, focused on countering terrorist threats in Afghanistan from over the horizon; the report also tracks disposition of U.S. weapons and materiel.",
  [], OFS + ["USAID Bureau for Humanitarian Assistance", "Antony Blinken", "Joe Biden", "Thomas Ullom"])
q("LEAD INSPECTOR GENERAL FOR OPERATION INHERENT RESOLVE OCTOBER 1, 2021 TO DECEMBER 31, 2021 V2_0.PDF",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Oct-Dec 2021",
  "U.S. forces in Iraq completed their transition to an advise, assist and enable role under the U.S.-Iraq Strategic Dialogue; ISIS remained entrenched in Iraq and Syria.",
  [], OIR + ["USAID OTI", "Thomas Ullom"])

# FY2023
q("OES_Q4_Sep2023_Full_Report_508.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Jul-Sep 2023",
  "A new intelligence assessment put al-Qaeda at a historic low in Afghanistan and Pakistan and unlikely to recover; Tehreek-e Taliban Pakistan posed the gravest threat to regional stability.",
  [], OFS + ["Pakistan", "USAID Bureau for Humanitarian Assistance", "Nicole Angarella"])
q("OIR_Q4_Sep2023_Final_508.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Jul-Sep 2023",
  "ISIS remained degraded and in \"survival mode\" in Iraq and Syria, losing leaders and revenue; its attacks kept declining and became less sophisticated.",
  [], OIR + ["Turkey", "Antony Blinken", "Samantha Power", "Nicole Angarella"])
q("FY2024_COPOCO_Final_508.pdf",
  "Comprehensive Oversight Plan for Overseas Contingency Operations, FY 2024",
  "The Lead IG agencies' joint oversight plan for FY 2024 covering Afghanistan, Iraq and Syria and other contingency operations.",
  [], ["Afghanistan", "Iraq", "Syria", "Department of Defense", "State Department", "Nicole Angarella"], rtype="Comprehensive oversight plan")
q("OES Q3_Jun2023_FINAL_508.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Apr-Jun 2023",
  "ISIS-Khorasan made small attacks on the Taliban while reorganizing; Taliban raids killed several ISIS-K leaders, including the planner of the August 2021 Kabul airport attack.",
  [], OFS + ["Nicole Angarella"])
q("OIR_Q3_JUN2023_Revise.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Apr-Jun 2023",
  "ISIS capabilities stayed degraded in Iraq and Syria; its attacks were fewer, mostly small and opportunistic, and it kept losing leaders to the Coalition.",
  [], OIR + ["Turkey", "Nicole Angarella"])
q("OES Q2_Mar2023_FINAL_508.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Jan-Mar 2023",
  "U.S. Central Command worked to close its intelligence gap over Afghanistan; its commander said the DoD lacked the granularity to see the full picture and planned to test long-endurance surveillance platforms.",
  [], OFS + ["Pakistan", "Nicole Angarella"])
q("OIR_Q2_Mar2023_Final_508_0.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Jan-Mar 2023",
  "ISIS stayed \"degraded\" under Coalition-assisted counterterrorism pressure but remained a threat, including through the detained and displaced populations in northeastern Syria.",
  [], OIR + ["Turkey", "Nicole Angarella"])
q("OES Q1_Dec22_Gold_0.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Oct-Dec 2022",
  "ISIS-Khorasan was the most significant terrorist threat in Afghanistan, attacking a Pakistani diplomat at his embassy and a Kabul hotel used by Chinese nationals; it did not attack U.S. interests.",
  [], OFS + ["Pakistan", "China", "USAID Bureau for Humanitarian Assistance", "Nicole Angarella"])
q("OIR_Q1_Dec22_Gold_508.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Oct-Dec 2022",
  "ISIS was \"significantly degraded\" by the steady removal of its leaders in Iraq and Syria but kept spreading its ideology.",
  [], OIR + ["Turkey", "Nicole Angarella"])
q("OES_OFS_Q4_Sep2022.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Jul-Sep 2022",
  "A U.S. airstrike killed al-Qaeda leader Ayman al-Zawahiri at a house in Kabul owned by a senior Taliban official, raising serious doubts about the Taliban's counterterrorism commitments.",
  [], OFS + ["USAID Bureau for Humanitarian Assistance", "Joe Biden", "Nicole Angarella"])

# FY2024
q("FY2025 JSOP_OAR_FINAL_508_0.pdf",
  "Joint Strategic Oversight Plan for Operation Atlantic Resolve, FY 2025",
  "The Special IG's joint oversight plan for FY 2025 for Operation Atlantic Resolve and the U.S. response to Russia's war against Ukraine, coordinating audits and evaluations across the oversight community.",
  [], ["Ukraine", "Russia", "Department of Defense", "State Department", "USAID Ukraine", "Paul Martin"], rtype="Joint strategic oversight plan")
q("FY2025_COPOCO_FINAL_508_1.pdf",
  "Comprehensive Oversight Plan for Overseas Contingency Operations, FY 2025",
  "The Lead IG agencies' joint oversight plan for FY 2025 covering Afghanistan, Iraq and Syria and other contingency operations.",
  [], ["Afghanistan", "Iraq", "Syria", "Department of Defense", "State Department", "Paul Martin"], rtype="Comprehensive oversight plan")
q("OES_Q3_Final_Report_508.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Apr-Jun 2024",
  "U.S. officials worried that ISIS-Khorasan, recruiting Central Asians, especially Tajikistanis, could mount attacks in Europe or the United States like those in Iran and Russia.",
  [], OFS + ["Pakistan", "Tajikistan", "USAID Bureau for Humanitarian Assistance", "Paul Martin"])
q("OAR_Q3_JUN2024_REVISE.pdf",
  "Special IG Report - Operation Atlantic Resolve (Ukraine), Apr-Jun 2024",
  "Operation Atlantic Resolve deters Russian aggression against NATO and supports Ukraine; Congress had appropriated more than \\$174 billion for the Ukraine response, including the Ukraine Security Supplemental signed on 24 April 2024.",
  ["Covers security, economic and humanitarian assistance to Ukraine, including USAID programs, and oversight of the funds."],
  ["Ukraine", "Russia", "Poland", "NATO", "Department of Defense", "State Department", "USAID Ukraine", "USAID Bureau for Humanitarian Assistance", "Joe Biden", "Paul Martin"],
  rtype="Special Inspector General quarterly report to Congress")
q("OIR_Q3_Jun2024_Final_508.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Apr-Jun 2024",
  "Ten years after taking Mosul, ISIS seemed to be shrinking but kept up small attacks in Iraq and Syria; U.S. Central Command said it was on pace to more than double its attacks from the prior year.",
  [], OIR + ["Israel", "West Bank and Gaza", "Paul Martin"])
q("OES_Q2_Mar2024_Final_508.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Jan-Mar 2024",
  "ISIS-Khorasan showed greater transnational reach with mass-casualty attacks in Kerman, Iran (at least 100 killed) and at a concert hall near Moscow (at least 140 killed).",
  [], OFS + ["Pakistan", "Iran", "Russia", "USAID Bureau for Humanitarian Assistance", "Paul Martin"])
q("OES_Q1_Final_Report_508_0.pdf",
  "Lead IG Report - Operation Enduring Sentinel (Afghanistan), Oct-Dec 2023",
  "Taliban raids removed several ISIS-Khorasan leaders and the group failed to expand, though it stayed a persistent threat; Tehrik-e-Taliban Pakistan remained active.",
  [], OFS + ["Pakistan", "USAID Bureau for Humanitarian Assistance", "Paul Martin"])
q("OIR_FY24_Q1_FINAL_508_0.pdf",
  "Lead IG Report - Operation Inherent Resolve (Iraq and Syria), Oct-Dec 2023",
  "Iran-aligned militias carried out at least 134 attacks on U.S. interests in Iraq and Syria during the quarter, linked to the Israel–Hamas war.",
  [], OIR + ["Iran", "Israel", "West Bank and Gaza", "Paul Martin"])
q("FY2024_JSOP_OAR.pdf",
  "Joint Strategic Oversight Plan for Operation Atlantic Resolve, FY 2024",
  "The Lead IG agencies' joint oversight plan for FY 2024 for Operation Atlantic Resolve and U.S. government activities related to Ukraine, calling Russia's war the largest armed conflict in Europe since World War II.",
  [], ["Ukraine", "Russia", "Department of Defense", "State Department", "USAID Ukraine", "Antony Blinken", "Nicole Angarella"], rtype="Joint strategic oversight plan")

# (FY2022, listed late)
e("4-936-22-002-P", "PEPFAR in Africa – Data Quality Controls", "Audit",
  "USAID could take more steps to ensure the quality of PEPFAR data in Africa: missions in Kenya, Malawi and South Africa did not consistently document quality checks, data quality assessments or implementers' verification against source records.",
  ["Kenya and Malawi did not document data cleaning and logic checks before entering data in PEPFAR's DATIM system.",
   "Malawi and South Africa lacked documentation that required data quality assessments were done.",
   "None of the three missions fully adopted best practices for implementers' internal data quality assessments."],
  ["USAID Global Health Bureau", "State Department", "Kenya", "Malawi", "South Africa", "Health Information"],
  to="Dr. Atul Gawande, Assistant Administrator, USAID Bureau for Global Health", frm="Robert Mason, Audit Director, OIG Africa Regional Office")
