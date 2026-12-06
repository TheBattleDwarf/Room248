---
type: "index"
tags: ["index"]
compiled: "2026-11-27"
---

# README

## Source
- Built from the `usaid-files` release: 242 PDFs, 3 spreadsheets and 3 videos. 211 more PDFs were added on 3 Dec 2026 (see "Batch 2" below), for 459 documents in all.
- PDFs, spreadsheets and the three videos (about 900 MB) are copied into `_Sources/` (`PDFs/`, `Spreadsheets/`, `Videos/`), so each document note can embed or open its original. The video notes play their recording in Obsidian.

## Structure
- `Documents/`: one note per source file, with frontmatter (date, type, people, organizations, countries, topics), a summary, links to entity notes, the embedded original PDF, and the full extracted text. Obsidian search covers the full text.
- `People/`: one note per named person, with role (where the documents state it), a chronological document list, and the people, organizations and topics that appear with them.
- `Organizations/`: companies, USAID offices, US government bodies, NGOs and implementers.
- `Countries/`: every country named anywhere in the collection, grouped by region on [[Home]]. Each note splits its sources into "Subject of" and "Mentioned in" (see Countries group below).
- `Topics/`: thematic notes with chronological document lists.
- `USAID/`: the agency itself: hub note, administrators, and sources on its history (see USAID group below).
- [[Timeline]]: every document in date order.

## Color key
- 🟠 Documents · 🔴 People · 🔵 Organizations · 🟢 Countries · 🟣 Topics · ⚪ Maps · 🎓 Universities · 📑 Reports · 🔍 OIG reports · 💲 Line items · 🏛️ USAID · 📰 Media · 🗽 U.S. states · 🏦 Financial institutions · 📱 Social media
- The `type-colors` CSS snippet (enabled in `.obsidian/appearance.json`) colors headings and file-explorer entries. Graph color groups are set by folder.

## USAID group
- `USAID/` holds 🏛️ notes (amber, `#b45309`) about the agency itself, added on 5 Dec 2026. The group's graph path is `path:USAID`.
    - [[USAID]]: hub note with the agency's status, timeline, mission, structure, money and oversight, and links to every USAID unit note.
    - [[Administrators of USAID]]: all 19 confirmed and 9 acting administrators (1961–2026), the deputies and the inspectors general the sources name.
    - Six source notes: [[USAID - A Meta History (Dec 2026)]] (`_Sources/PDFs/USAID A Meta History.pdf`, compiled 5 Dec 2026) and five saved web pages on Rajiv Shah, Administrator 2010–15, in `_Sources/External Sources/` (Rockefeller Foundation, Federal Reserve Bank of New York, American Academy of Arts and Sciences and National Geographic Society profiles, and a 2015 NIH Fogarty Q&A).
- The Meta History marks facts taken from general knowledge as "(background)"; the hub keeps those marks. Its PDF text layer puts the administrators' tenures one row below their names, so the extracted text on its note re-aligns the table.
- 55 new notes for people, organizations, universities, media and financial institutions the sources name: every administrator and acting administrator without a note, the 2025 deputies, the inspectors general, Rajiv Shah (with a sourced biography table), the USAID Office of Inspector General, the Bureau for Humanitarian Assistance, the U.S. Global Development Lab, GAO, CRS, DOGE, USDA, the Fogarty International Center, the Rockefeller Foundation, the National Geographic Society, the American Academy of Arts and Sciences, the Trilateral Commission, the University of Michigan, Texas A&M, Devex, UPI and Latitude Capital. They have an `added` property.
- Each new note lists the USAID-group notes that tie it ("USAID group") and every document, OIG report, report and mind map whose text names it ("Mentioned in"), with the first mention quoted, under the same presence-of-name rule as Countries. For example, Eric Ueland's note lists the OIG reports addressed to him. Matches were checked by hand; Paul Martin-Rozumiłowicz doesn't count for Paul Martin.
- 28 existing notes that a USAID source ties (State Department, US Congress, Samantha Power, Isobel Coleman, the Federal Reserve Bank of New York, Georgetown and others) have a `usaid_notes` property and a "USAID group" section.
- The source notes count as sources for Countries and Line items: countries they name get "Mentioned in" entries, and their dollar figures are line items.
- `_Sources/Scripts/add_usaid.py` builds all of this from the cleaned text in `_Sources/Scripts/usaid/` and is safe to re-run. Run it after the other `add_*.py` scripts and before add_countries.py and add_line_items.py. `--report` prints every mention of the new entities for checking.

## Countries group
- Criterion: presence of the name. On 4 Dec 2026 the text of every Documents, OIG Reports, Reports and Maps note (714 notes: summaries, findings, extracted text and map outlines, not the generated link sections) was searched for every country's name and common aliases (Myanmar for Burma, Czechia for the Czech Republic, Türkiye for Turkey, U.S. for the United States, Britain and UK for the United Kingdom, and so on). 90 countries that were named but had no note got one (they have an `added` property), for 183 in all.
- Each country note has two sections:
    - **Subject of**: notes that are about the country. These are the notes tagged with it when they were compiled (`countries` on documents, OIG reports and reports; `tied_notes` on mind maps) and the notes whose title names it (this catches notes about countries that had no note to tag at the time, such as the OIG audits of West Bank and Gaza). They replace the old Documents, Mind maps, Reports and OIG reports sections on country notes.
    - **Mentioned in**: notes that name the country in their text but aren't tagged with it. Each entry gives the number of mentions and quotes the first one, with the name in bold.
- Country notes have `subject_count`, `mention_count` and `mentioned_in` properties. `document_count` still counts only the documents the country is the subject of. Source notes have a `countries_mentioned` property and a "Countries mentioned" section next to their tags.
- Only the country's name counts, not adjectives ("Finnish", "Irish") or cities. A mention can be incidental (a citation, a list of NATO members, a publication's name such as the South China Morning Post); the quote shows which.
- Ambiguous names: Georgia skips clear U.S.-state contexts (see [[Georgia (U.S. state)]]); "Northern Ireland" doesn't count for Ireland, "New Mexico" for Mexico, "South Sudan" for Sudan or "Niger Delta" for Niger. A bare "Korea" counts as South Korea and a bare "Congo" as the Democratic Republic of the Congo. Matches of names that are also people's names or other places were checked by hand, and false ones are excluded in the script: Rep. Jim Jordan and other people named Jordan, the author Nick Monaco, Antigua (Guatemala), U.S.-state lists that include Georgia. "Lake Chad" counts for Chad.
- West Bank and Gaza (also matched as Palestine, Gaza and West Bank), Kosovo, Taiwan and Vatican City have notes; territories and cities (Hong Kong, Puerto Rico, Greenland) don't.
- The "Passing mentions (not tagged)" lists on OIG report, report and map notes were written before the new country notes existed; the "Countries mentioned" section on those notes supersedes them for countries.
- `_Sources/Scripts/add_countries.py` builds all of this and is safe to re-run. Run it after the other `add_*.py` scripts (add_oig.py and add_reports.py re-add their own sections to country notes) and before add_line_items.py. `--report` prints every match of the ambiguous names for checking.

## Maps group
- `Mind Maps/` holds the original SimpleMind `.smmx` files. They are zip archives of XML (not OPML), and Obsidian cannot open them directly; clicking one opens it in SimpleMind.
- `Maps/` has one ⚪ note per mind map with a summary, its ties to vault notes and documents, and the full node outline including attached node notes. Phone numbers, email addresses and street addresses are redacted in these notes.
- Ties were found by searching every node title and node note at all levels for the names of vault people, organizations, countries and topics. Document text was also searched for distinctive names from the maps. Each match was then reviewed by hand; false matches (e.g., the US state of Georgia) and passing mentions are listed on the map notes but not tagged.
- Each tied note has a `#map/<map-name>` tag, a `mind_maps` property and a "Mind maps" section linking to the map note.
- Regenerating the vault re-applies the map tags automatically.

## Universities group
- `Universities/` has one 🎓 note (dark blue, `#1e3a8a`) per university or college referenced anywhere in the collection: document text, document summaries, and mind map nodes and node notes.
- Matching uses a curated list of names and aliases. Schools and centers are counted under their parent university (e.g., Kennedy School, Belfer Center and Shorenstein Center under Harvard; Hoover Institution under Stanford; Tow Center under Columbia; SAIS and the SNF Agora Institute under Johns Hopkins; the Oxford Internet Institute under Oxford). Citations of a university press are counted and marked 📚.
- Not counted: Cambridge Analytica, "USAID University" (an internal training program), Meta's "University Challenge" programs, Learfield IMG College (a company), and email-address domains (e.g., `@georgetown.edu` in a CC list).
- Document and map notes have a `universities` property and a "Universities" section. Country notes list the universities located there.
- `University of Washington` was previously an organization note; it now lives in `Universities/`, so existing links to it still resolve.

## Reports group
- `Reports/` holds 9 PDFs added on 28 Nov 2026 and one 📑 note (teal, `#14b8a6`) for each. They are not part of the USAID release:
    - six threat reports from Dec 2020 to Jan 2021, marked FOUO//LIMDIS, whose issuing station is redacted
    - a China Entrepreneur Club member brochure (c. 2015)
    - a 2019 *Security Journal* article on botnets and cyber espionage
    - a PDF export of the Solar Winds mind map
- Each note has a summary, the report's key claims, the people and organizations it names, its cited sources, ties to vault notes, the embedded PDF and the full extracted text.
- The threat reports make claims that their own sources do not support. Where public records clearly contradict a claim, the note says so under "Notes on the claims". That section is added by the compiler and is not part of the report.
- Reports 001-301220 and 291220 attach a screenshot of a 2011 email that OCR could not read. It was transcribed by hand and is marked "transcribed from image".
- Ties work like the map ties. Each tied person, organization, country, topic and map note has a `reports` property, a `#reports/<slug>` tag and a "Reports" section ("Related reports" on map notes). University notes have a `reports` property, a `report_count` and a "Reports" section that quotes the passage.
- 17 universities named only in the reports got new notes, and their countries' "Universities located here" lists include them.
- Phone numbers in the SILVER LAKE outline's text are redacted, as on the map notes.
- `_Sources/Scripts/add_reports.py` builds all of this and is safe to re-run. Regenerating the vault overwrites the report ties on entity notes, Home and this README; run the script again afterwards (`python -I _Sources/Scripts/add_reports.py .` from the vault folder), then restore the Reports sections of Home and README.

## OIG reports group
- `_Sources/OIG Reports/` holds 47 files from or about the USAID Office of Inspector General (40 PDFs and 7 saved web pages), added on 29–30 Nov 2026. `OIG Reports/` holds their 46 🔍 notes (lime, `#84cc16`). The documents are not part of the USAID release:
    - 18 audits, evaluations, management advisories, information briefs and memos from 2026, addressed to the official performing the duties of Administrator
    - 6 quarterly reports to Congress from the Lead IG agencies (DoW, State and USAID OIGs): Operation Enduring Sentinel (Afghanistan), Operation Inherent Resolve (Iraq and Syria) and Operation Atlantic Resolve (Ukraine), each for Jan–Mar and Apr–Jun 2026
    - 4 fraud alerts and referral memos from 2023. The Ukraine conflict-of-interest alert and its Ukrainian translation share one note.
    - 5 OIG investigative summaries from 2023–2024
    - 8 Justice Department press releases (2022–2024) on cases USAID OIG investigated or supported
    - 5 quarterly Iraq–Syria investigations dashboards, June 2018 to June 2019
- Each note has a summary, the key findings or case facts, who the document is addressed to and from, the people it names, ties to vault notes, the original document and its full extracted text. PDFs are embedded. Saved web pages (.mhtml) can't be displayed in Obsidian, so their notes give the source URL and the article text. The summaries were written by Claude from the documents and can contain mistakes; check the original before quoting.
- Dates: the quarterly reports' files state no release date, so their `date` is the last day of the period. Documents dated only by month use the first of the month, or the PDF's creation date where that falls in the month. The two numbered investigative summaries are undated and use the PDF's creation date. One web page is undated. A `date_note` property explains each case.
- Press releases about people charged with crimes describe charges, not convictions, and say so.
- Ties are curated per document from the text, and only where a vault note already exists. 192 notes are tied, including U.S. state, social media and financial institution notes. The State Department is tied wherever a document discusses it. Countries and organizations without a vault note (Syria, Lebanon, Yemen, Israel, West Bank and Gaza, Liberia, Mozambique, South Africa, World Learning, Project Concern International and others) are listed under "Passing mentions", as are incidental matches.
- No people notes were created. None of the people named had a vault note, so each note lists them under "People named".
- Each tied note has an `oig_reports` property, an `#oig/<slug>` tag and an "OIG reports" section.
- `_Sources/Scripts/add_oig.py` builds all of this and is safe to re-run. It also updates Home, this section, the color key, the CSS snippet and the graph color group. Run it after the other `add_*.py` scripts, because some of them rewrite the notes it adds sections to.

### USAID OIG reports, FY2020–2027 (added 6 Dec 2026)
- 184 more notes, from 211 PDFs that `_Sources/Scripts/harvest_oig.py` downloaded from oig.usaid.gov on 6 Dec 2026: every file the site lists for USAID (organization filter) with fiscal years 2020–2027 in its "Audits and memos" (121 reports) and "Overseas contingency operations" (63 reports) listings. Only PDF and Excel files were collected; there were no Excel files. The PDFs are in `_Sources/OIG Reports/FY2020/` … `FY2027/`, and `_Sources/OIG Reports/oig_inventory.csv` lists every file with its date, report number, title, source page, size and SHA-256.
- One note per report page. "Report in brief" PDFs are companion files on the same note. Pages that posted the same report twice (`_0`, `_1` …) keep one copy as the original and list the other under "Other versions". A combined page of twelve COVID-19 cost audits was skipped, because each audit also has its own page; a page holding six separate ARPA audits gives six notes.
- Dates are the dates on oig.usaid.gov. Fiscal years are the site's tags, so a few reports fall just outside the October–September year of their date. Notes carry `fiscal_year` and an `#oig-fy20xx` tag.
- To and From come from each report's cover memo; Lead IG reports are addressed to Congress. Summaries and findings were written by Claude from each report's memo, summary and key passages, not from a full reading; check the original before quoting.
- Ties are curated per report: the organizations, people and topics a report is about, and the countries it covers (other countries it names are picked up by `add_countries.py` under "Mentioned in"). 172 vault notes are tied, including people who sent, received or are named in the reports (administrators, assistant administrators and the inspectors general). Implementers without a vault note (World Vision, Catholic Relief Services, Save the Children, Abt Associates and others) are listed under "Passing mentions".
- Each report links to the previous and next report in its series (the annual FISMA, financial statement, charge card and improper payment audits, and each Lead IG operation), through `related_oig_reports`.
- FY2025–2027 (39 notes) was a second pass, run with `harvest_oig.py list --fy 2025,2026,2027`. Fiscal years 2025–2027 cover October 2024 to the date of the harvest. Reports already in the group above (the 2026 audits and Lead IG reports added on 29–30 Nov 2026) were not downloaded again: 9 matched by report number and 6 were identical files. Two Lead IG report pages (Atlantic Resolve and Inherent Resolve, Apr–Jun 2025) had no PDF on the site, so those quarters have no note. These notes also link to related notes in the 2026 group, such as the FY 2026 financial statements and the other asset-disposition audits.
- The details are in `_Sources/Scripts/oig_fy2020_2024.py` and `oig_fy2025_2027.py`; `add_oig.py` reads them with the inventory.

## Line items group
- `Line Items/` holds 327 💲 line item notes (pink, `#ec4899`) and the [[Line Items Index]], added on 4 Dec 2026. A line item flags a passage that discusses money and says what that money is. It is a research aid for moving through the collection, not a financial record: amounts are copied as written, never converted or added up.
- Each note's title gives the subject, the amount (with the currency written as a code, e.g. `USD 15 million`, because Obsidian reads `$...$` as math) and the place. The note gives the amount as written, its **status** (planned, requested, allocated, awarded, obligated, spent, estimated, reported, questioned, claimed and so on), its **kind**, who and where it concerns, the period, a short description, the source passage quoted, and "Also mentioned in" quotes from the other notes that give the same item.
- Kinds:
    - USAID program or award (70): USAID activities, awards and initiatives, with their award or estimated value.
    - USAID budget, request or allocation (36): Money USAID planned, requested, allocated or had available, including internal funding asks.
    - USAID communications campaign (13): Spending on USAID's own reputation and strategic communications campaigns (mostly Information Resilience Council work).
    - Tech platform or private-sector funding (13): Money from or through tech platforms and other companies: ad credits, grants, co-funding.
    - U.S. government appropriation (53): Appropriations, budgets and program values of the U.S. Government as a whole, or of agencies other than USAID.
    - Other government or donor funding (9): Money from foreign governments, the EU, multilateral funds and other donors.
    - Oversight finding (38): Amounts in OIG audit, evaluation and advisory findings: assets, questioned costs, unsupported balances, payments.
    - Fraud, settlement or recovery (19): Fraud losses, diversions, settlements, recoveries, suspensions and rewards.
    - Table of figures (12): A table of figures in one source, catalogued as a whole. Text extraction often lost the table's labels; check the original.
    - Cost or price reference (7): Prices, fees and regulatory dollar thresholds.
    - Context figure (38): Figures that are not spending by USAID or the U.S. Government: economic data, research estimates, foreign-government spending.
    - Claim in mind map or report (19): Figures in the mind maps and threat reports. These are the authors' claims or copied material; check them independently.
- Scope: every currency amount (\$, €, £, ¥, ₹, ₽, ₩, ₣/CHF, ₿, and USD/EUR/GBP written out) in the text of Documents, OIG Reports, Maps, Reports and the USAID group sources was read in context and catalogued. Amounts that the Media, Social Media, States and Financial Institutions notes quote from those sources are covered by the source's line item. Two OCR artifacts that only look like amounts ("\$38 AM", "US£ 6l") are left out.
- One line item per item, not per mention: where several documents give the same program or budget, they are listed under "Also mentioned in". Repeated amounts that are different items (two separate \$6 million programs, say) get separate line items. Where sources disagree on a figure (a program given as \$6.5 million in one memo and \$7.5 million in another), both are quoted.
- Large tables (financial statements, asset inventories, award lists by country) are catalogued as one "Table of figures" line item each, because text extraction lost most of their row and column labels. Use the original PDF for those.
- Statuses and descriptions were written by Claude from the source passages and can contain mistakes; check the quoted passage and the original before relying on one.
- 142 source notes and 221 people, organization, country, topic, media, platform and institution notes have a `line_items` property and a "Line items" section. On source notes the section sits above the original document.
- `_Sources/Scripts/add_line_items.py` builds all of this from the catalogue in `_Sources/Scripts/line_items/*.txt` and is safe to re-run. It checks that every quoted passage is still in its source. Run it after the other `add_*.py` scripts, which rewrite notes it adds sections to.

## Media group
- `Media/` has one 📰 note (rose, `#fda4af`) for each news or media organization, journalist and media personality referenced in the documents, mind maps or reports: 241 in all. The group's graph path is `path:Media`.
- Kinds (the `media_kind` property and a `#media/<kind>` tag): news outlet, broadcaster, magazine, news agency, state-affiliated media, partisan or fringe site, fact-checker, journalism organization, media company, journalist, and commentator or media personality.
- Matching uses a curated list of names, aliases and web domains. A link to an outlet's website (as in footnotes and map node notes) counts as a reference; email addresses do not. Each media note quotes the first matching passage in each document, map and report.
- People are included only when the collection itself presents them as journalists, editors, hosts, bloggers or commentators, and their role is taken from that text. Peter Pomerantsev and Claire Wardle appear only as an author and a researcher, so they stay in `People/`. Authors bylined in footnotes are not added.
- Not counted:
    - tech platforms (Facebook, YouTube, Google News, Medium, Parler)
    - academic journals and university presses
    - think tanks and research centers (Reuters Institute, Duke Reporters' Lab, Tow Center)
    - media-development implementers that don't produce news (Internews, IREX, BBC Media Action)
    - press-release services (PR Newswire)
    - the transcription company Mendip Media Group
- 18 organization notes (Zerkalo, Nasha Niva, Belsat, Euroradio, Meduza, TV Rain, RT, OCCRP, Vera Files, StopFake, VoxCheck, Detector Media, Texty.org, Press Club Belarus, Institute of Mass Information, Media Institute of the Caribbean, European Journalism Centre, International Fact-Checking Network) and 2 people notes (Volodymyr Yermolenko, Kiran Maharaj) moved into `Media/`. They keep their original content plus a `moved_from` property, and links to them still resolve.
- Document, map and report notes have a `media` property and a "Media" section. Country notes have a "Media based here" list.
- `_Sources/Scripts/add_media.py` builds all of this and is safe to re-run. Its `--dry` option lists every entity's matches without writing anything. Regenerating the vault would recreate the moved notes in `Organizations/` and `People/` and drop the media sections, so run the script again afterwards and restore the Media section of Home. Run `add_reports.py` before `add_media.py`, because the reports script rewrites report notes.

## U.S. states group
- `States/` has one 🗽 note (mint, `#6ee7b7`) for each U.S. state referenced in the documents, mind maps or reports, 45 in all, plus Washington, D.C. The group's graph path is `path:States`. Each note gives the census region and postal code, links the universities located there, and quotes the first matching passage in each document, map and report.
- What counts:
    - the state's name, including state offices ("Georgia secretary of state") and court cases (*Missouri v. Biden*)
    - postal codes in addresses ("Arlington, VA", "CA 94115")
    - party-state tags ("R-FL")
    - AP abbreviations ("Greensburg, Pa.", "N.D. Ga.")
    - In the VA Elections and Georgia election maps, a bare "VA" or "GA" also counts.
- Georgia and Washington count only where the text clearly means the U.S. state, such as "U.S. state of Georgia", "Georgia (US)", "Seattle, Washington" or a list of U.S. states. Their notes are named `Georgia (U.S. state)` and `Washington (state)` so they don't clash with the country note `Georgia`, which now links to the state note.
- `Washington, D.C.` is a federal district, not a state, but it has a note in this group because it is the seat of the federal government. It counts:
    - "Washington, D.C.", "Washington DC", "District of Columbia" and "DC 20523"-style addresses
    - office names such as "USAID/Washington"
    - a bare "Washington" when it means the capital ("our colleagues in Washington")
    - Not counted: George Washington, the *Washington Post* and *Washington Times*, Washington and Lee University, University of Washington, and every "Washington" that the state rules claim.
    - Georgetown University and National Defense University have D.C. as their `state`.
- Not counted:
    - state names that are part of another name: universities (University of Texas, Ohio State University), companies (Texas Instruments), publications (*Texas National Security Review*), media (Utah Public Radio, Virginia Scope), the Federal Reserve Bank of New York and similar bodies
    - publisher places in citations ("New York: Oxford University Press")
    - calendar time-zone labels ("Eastern Time - New York")
    - USAID's "1300 Pennsylvania Ave" address
    - Veterans Affairs ("Secretary of VA")
    - Baja California
- "New York" usually means New York City. City mentions count toward the state because the name is the same; other cities named without their state (Boston, Chicago) don't count.
- Three states (Kansas, New Hampshire, Oklahoma) are not named in the text and are listed only for their universities.
- Document, map and report notes have a `states` property and a "U.S. states" section. U.S. university notes have a `state` property and a State row. The United States note lists the states by region, with D.C. on its own line. The Concordia College in the CEC brochure can't be identified, so it has no state.
- `_Sources/Scripts/add_states.py` builds all of this and is safe to re-run. Its `--dry` option lists every state's matches without writing anything. Regenerating the vault drops these sections from documents, countries and Home, so run the script again afterwards. The script also rewrites the U.S. states section and color-key line of Home.

## Financial institutions group
- `Financial Institutions/` has one 🏦 note (gold, `#facc15`) for each bank or other financial institution named in the documents, mind maps or reports: 153 in all. The group's graph path is `path:"Financial Institutions"`.
- Kinds (the `finance_kind` property and a `#finance/<kind>` tag): central bank; multilateral or development finance institution; commercial bank; investment bank or securities firm; broker or trading firm; stock exchange; asset manager; hedge fund; insurer; sovereign or public fund; payments company; leasing company; financial or investment holding company; private equity firm; venture capital firm. Private-equity and venture-capital firms are included and tagged so they can be filtered out.
- Matching uses a curated list of names and aliases (e.g., "JP Morgan", "J.P. Morgan" and "JPMorgan" under JPMorgan Chase; "HKEx" and "Hong Kong Stock Exchange" under Hong Kong Exchanges and Clearing; "ADB" under Asian Development Bank). Links to worldbank.org, imf.org and afdb.org count. Each note gives the kind, country and headquarters and quotes the first matching passage in each document, map and report.
- Not counted:
    - a bare "bank" or "banking" ("investment banking", "a Swiss bank", "the bank's"), and generic phrases such as "a Chinese Investment Bank"
    - places and people: West Bank, W.BANKGAZA, Theresa Banks, Eubanks
    - "IMF" meaning Internews' Initiative for Media Freedom, and "CAF" meaning Central America Forward
    - a bare "Sequoia" in the Dominion maps, which means Sequoia Voting Systems
    - Vanguard Field Strategies (a political firm, not the asset manager)
    - conglomerates whose finance arms the collection doesn't describe (Fosun, Legend Holdings, Tsinghua Holdings, Yintai, Delong), industry associations (Beijing Private Equity Association, China Venture Capital Association), regulators (CSRC, U.S. Treasury) and rating agencies
- Subsidiaries are counted under their parent where the text treats them as one (China Construction Bank Investment under China Construction Bank; UBS Group AG, UBS AG, UBS Asset Management and Union Bank of Switzerland under UBS; Morgan Stanley Capital Partners under Morgan Stanley). UBS Securities has its own note. The maps use that name for both UBS's U.S. broker-dealer and its Beijing joint venture, and the note says so.
- World Bank and Asian Development Bank moved here from `Organizations/`. They keep their original content plus a `moved_from` property, and links to them still resolve.
- Document, map and report notes have a `financial_institutions` property and a "Financial institutions" section. Country notes have a "Financial institutions based here" list. Multilateral institutions are listed as "International".
- `_Sources/Scripts/add_financial.py` builds all of this and is safe to re-run. Its `--dry` option lists every institution's matches without writing anything. Regenerating the vault would recreate World Bank and Asian Development Bank in `Organizations/` and drop these sections, so delete those two recreated notes and run the script again afterwards.

## Social media group
- `Social Media/` has 63 📱 notes (cyan, `#22d3ee`). The group's graph path is `path:"Social Media"`. The `social_kind` property and `#social-media/<family>` and `#social-media/<kind>` tags sort them into six families:
    - **Platforms (27):** social networks, video platforms, messaging apps, microblogging, professional, forum, livestreaming and blogging platforms, and CrowdTangle (an analytics tool).
    - **Influencers (1):** Anatoly Shariy, the only influencer the collection names. Other passages mention influencers and creators without naming them, such as the 1,121 influencers OTI trained in Ethiopia and the two creators YouTube's CEO introduced at Davos.
    - **Named accounts and channels (4):** the "Bitter Truth" (Ачуу чындык) Telegram channel, the Mutya Bautista sock-puppet account, China Daily's Media Unlocked TikTok account, and the BlueSky_Report Twitter account that the Dominion maps cite.
    - **Named programs and campaigns (27), counted only where the text itself ties them to social media:**
        - platform programs: Meta's Trusted Partner, Third-Party Fact-Checking and Cross Check programs; ThreatExchange; We Think Digital and its University Challenge; Boost Your Cause; MetaDay; YouTube Creator Cohorts, Trusted Flagger and Partner programs; Twitter Birdwatch
        - USAID and partner programs: the Second Summit for Democracy influencer campaign, El Kul, Fruits of Heroism, United Against Coronavirus, Anti-Viral Media Squad, Media-Gorod, MIPS, MPU, Unscammed, AML, the Flower Speech campaign, and Administrator Power's Twitter Spaces event
    - **Influence operations (3):** Internet Research Agency, Dragonbridge and the Myanmar Military Network.
    - **Index:** the "Social Media Use Index" note collects every passage that explicitly refers to using social media: posting, boosting, ad buys, paid promotion, campaigns, pages, accounts and channels, and hashtags. It covers unnamed activities too, such as the 2022 ad-buy campaign in Kenya. It is broader than the named-program notes and is meant as a starting point for review.
- Matching uses names and aliases ("FB", "YT", "tweet", "TPP", "WTD", "GIIP"). Email addresses such as `@fb.com` don't count, and neither does a bare "LINE", "imo" or "Medium" (only the messaging-app chart labels and medium.com links).
- Not counted as named programs, because their text doesn't tie them to social media: PitchUA, "Disinformation Dishonors Our Heroes", Learn to Discern, the Voices Initiative, the Redirect Method (described only as online advertising) and #KeepItOn (cited only for its shutdown data). The Weeknd appears only as a possible guest at a Tigray event, so he isn't counted as an influencer.
- Nine platform notes moved here from `Organizations/` (Facebook, Instagram, WhatsApp, Twitter, TikTok, YouTube, Telegram, Signal and CrowdTangle), and Anatoly Shariy moved from `Media/`. They keep their original content plus a `moved_from` property, and links to them still resolve. Meta, Google, Alphabet and Jigsaw are companies, so they stay in `Organizations/`.
- Document, map and report notes have a `social_media` property and a "Social media" section, which lists platforms first and then programs, accounts and uses. Country notes have a "Social media" list of platforms based there and of the programs, accounts and influencers active there.
- `_Sources/Scripts/add_social.py` builds all of this and is safe to re-run. Its `--dry` option lists every entity's matches without writing anything. `add_media.py` now skips any entity that has moved to `Social Media/`. Run `add_social.py` after `add_media.py` and `add_financial.py`. Regenerating the vault would recreate the moved notes in `Organizations/`, so delete those and run the scripts again afterwards.

## Batch 2 (added 3 Dec 2026)
- 211 more PDFs were added to `_Sources/PDFs`, alongside the 242 from the `usaid-files` release. They are not part of that release. Most are records of USAID's Information Resilience Council (IRC), which was planned in mid-2022, launched in October 2022 and moved toward a Policy Advisory Council sub-committee in December 2024. The PDFs include:
    - charters, terms of reference, action and information memos, briefers and talking points for the Administrator and Deputy Administrator
    - IRC working-group notes and meeting transcripts, workplans, OKRs and the Mission consultation findings
    - drafts of the Agency's information integrity and resilience (IIR) guidance and IIR Primer sections
    - the Kenya, Nepal, Serbia and Solomon Islands strategic communications campaigns
    - interagency material (NSC, State/GEC, the Quad, the House Judiciary briefing)
    - email threads and eight Google Chat logs, mostly involving Vera Zakem
- Dates run from June 2021 to January 2025: 64 documents from 2022, 79 from 2023, 65 from 2024, 2 from 2021 and 1 from 2025. Document types: 92 email threads, 25 policy drafts, 20 presentations, 16 briefers, 12 meeting notes, 10 reports, 9 memos, 8 talking points, 8 chat logs, 5 spreadsheets, 3 concept notes, 2 notices and 1 fact sheet.
- The PDFs were renamed to the vault's `<slug>-<first 12 characters of the SHA-256>.pdf` convention. Each note keeps the name the file arrived with in `original_filename` and in its "File name as received" row. Two of the received names contained `#`, which breaks Obsidian links.
- None of the 211 files repeats a document from the first release; the text overlap with every existing note is below 50%. Within the batch, 27 pairs share most of their text: drafts and finals, PDF and Word or Google exports of the same file, and memos with their attachments. Each such note has a "Related versions" section that links the other file and gives the overlap in both directions. They are kept as separate notes, as the first release kept its drafts.
- Text: `pdftotext` for every page. The 41 pages without a text layer went through the same Windows OCR as before, and 8 documents contain OCR text. Most of those pages were blank or held only a page number.
- Metadata: Claude read each document, wrote its title, date, type and summary, and chose its people, organizations, countries and topics. It used existing vault notes where they fit. 154 people, 13 organizations and 24 countries got new notes. Roles and affiliations on the new people notes come from the documents (signature blocks, participant lists). Where a role isn't stated, a person is marked USAID only if their usaid.gov address appears with their name. The summaries can contain mistakes; check the original before quoting.
- Every batch-2 note has `batch: 2`, a `#batch-2` tag and `compiled: 2026-12-03`, so the batch can be filtered in search, Bases or Dataview (e.g. `tag:#batch-2`).
- Existing notes were updated, not replaced. Document lists, counts, date ranges and co-occurrence lists on people, organization, country and topic notes were rebuilt from every document's frontmatter. The rebuild was first checked against the 248-document vault: it reproduced every note, except that four links to University of Washington now carry its 🎓 marker. [[Timeline]] and the Home sections (topics, organizations, key people, countries, document types, universities) were regenerated the same way.
- University mentions in the batch were matched the way the first build did: each university note's name plus the units and centers it lists, such as "NORC at the University of Chicago" and "Oxford Internet Institute". Mind-map ties were reviewed by hand in the first build and were not redone for this batch.
- The media, U.S. state, financial institution, social media, report and OIG sections come from re-running the `add_*.py` scripts over all 459 documents. Their curated name lists were not extended, so an outlet or bank that appears only in batch 2 and isn't on those lists has no note.
- `add_reports.py` had stopped with "Missing notes: Twitter, Facebook" since `add_social.py` moved those notes to `Social Media/`. It now looks in `Media/` and `Social Media/` too.
- `_Sources/Scripts/add_batch2.py` builds all of this from `_Sources/Scripts/batch2_data.json` (metadata, cached OCR text and new-note details) and is safe to re-run. Run it before the `add_*.py` scripts, in this order: `add_batch2`, `add_reports`, `add_states`, `add_media`, `add_financial`, `add_social`, `add_oig`.

## Bill Gates (added 6 Dec 2026)
- [[Bill Gates]] has a person note. No source in the collection describes him, so its Background section is general knowledge and is marked that way. Verify it before quoting.
- His note links every note that names him (2 documents cite a podcast on disinformation about him). It also links every note that names the foundation ("Gates Foundation", "Bill & Melinda Gates Foundation", "Bill and Melinda Gates Foundation") or tags it in a property: 3 documents, 5 USAID-group sources and the Rajiv Shah biography.
- [[Gates Foundation]] now has `founders` and `aliases` properties, a Founders row and section, and an "Also named in" section. That section lists notes that name the foundation without tagging it: the FMI talking points, the DRI Tuesday Group run of show and Rajiv Shah. Thanks to the aliases, Obsidian's unlinked-mentions pane also finds the foundation's full names.
- `_Sources/Scripts/add_bill_gates.py` builds all of this and is safe to re-run. Run it last, after `add_line_items.py`.
- `add_usaid.py` now also removes the list items under `usaid_notes` when Obsidian has rewritten that property as a block list. Before this fix, a re-run left those items behind.

## How the text was extracted
- Text-layer PDFs: `pdftotext` (Poppler).
- Scanned and image-only pages: the Windows 11 built-in OCR engine (`Windows.Media.Ocr`) on pages rendered with `Windows.Data.Pdf`. 120 documents contain some OCR text, and each one has an `OCR` note and per-page `· OCR` markers.
- OCR misreads characters, particularly in names, email addresses, headers and tables. Check the embedded original before quoting.
- The `text_extraction` property on each document records which method was used.

## How the metadata was produced
- Claude (an AI model) read each document to write its title, date, type, summary, and lists of people, organizations, countries and topics.
- Summaries are short descriptions, not substitutes for the originals. They can contain mistakes.
- Dates are the document's own date (email sent, memo date) where shown. Where only a month or year could be determined, the `date` property is partial (e.g., `2022-08`). Unknown dates are blank.
- Facebook and Meta are separate notes because the documents use both names (the company renamed itself in October 2021). The same applies to Google, YouTube and Alphabet. Each of those notes links to the others.
- Roles on people notes come only from what the documents state, such as signature blocks and introductions. People without a stated role have none recorded.
- Email addresses and phone numbers that appear in the source documents are kept in the extracted text, exactly as released.

## Conventions
- Each generated note has `compiled: 2026-11-27`.
- Frontmatter properties hold links, so Obsidian Bases or Dataview can query them (e.g., all documents where `organizations` contains `[[Meta]]`).
- Regenerating the vault overwrites `Documents`, `People`, `Organizations`, `Countries`, `Topics`, `Home.md`, `Timeline.md` and this README. Put your own notes in other folders.
