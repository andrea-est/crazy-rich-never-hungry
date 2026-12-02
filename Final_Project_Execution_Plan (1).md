# Final Project Execution Plan
**Crazy Rich, Never Hungry: Adapting Singapore's Food Supply Resilience to the Philippine Agrarian Context Within ASEAN**
CS ELEC 3C Final Course Project: Rubric A (report, 100 pts) and Rubric B (presentation and dashboard, 50 pts)
Prepared for execution in Kiro. Attach this file when you start.

## LOCKED — user instructions that override convenience, not the course guidelines

These rules sit on top of the plan below. They do not relax any requirement in the CS ELEC 3C Final Course Project guidelines (Rubric A, Rubric B, ACM report, audiences, dashboard, repository, presentation). If this plan and the guidelines conflict, the guidelines win. If this plan and these locked rules conflict on *how to edit the paper* or *how detailed the Tableau guide must be*, these locked rules win.

1. **Writing preservation.** Whatever the tone, wording, and style of the paper, keep it intact. Only summarize, delete, or insert text where it is necessary (a guideline gap, a claims-ledger fix, a page-limit cut, or a required disclosure). Do not restyle, "improve the prose," or rewrite a paragraph when a smaller edit will do. Rule 0.2 is the procedure. Show the change list and wait for approval before any bulk edit. Work on a copy. Never overwrite the original proposal file.
2. **Dashboard guide is a required deliverable, not optional commentary.** Kiro does not build the Tableau workbook for the user. Kiro writes a step-by-step execution the user can follow from top to bottom with no outside knowledge: every button, menu path, shelf, formula, hex color, font size, title, caption, annotation, tooltip, KPI, drill-down, and publish step. No "adjust as needed." If a UI step cannot be verified from the workbook or Tableau documentation, mark it **[UNVERIFIED UI]**. Full spec is Phase D, section D7.
3. **GitHub-ready repository is a required deliverable.** Guideline E asks for a GitHub repository or a ZIP with every script and workbook used for processing and visualization, the prepared dataset(s), and a README with setup instructions. Kiro builds that tree locally (Phase G) so the user can create the GitHub repo and push, or zip and upload to the LMS. Kiro does not invent a remote URL, a license beyond what the metadata states, or README facts. Full spec is Phase G.
4. **No invention.** Every number comes from `data/clean/wdi_singapore_ph_2000_2023` via a saved script. Every cited claim traces to a file in `literature review`. If a file, source, page, or workbook is missing, stop and ask the user to upload that specific item. Do not recall facts from memory or substitute a different source.
5. **Scope of this handoff.** Kiro reviews the course-project folder the user attaches. Do not assume files exist until they are listed.

**How to read this plan**
- **[KIRO]** means Kiro does it: files, scripts, computations, drafting, and guides.
- **[YOU]** means the user does it: provides input or uploads, confirms results, or clicks in Tableau, SAS Viya, Overleaf, or GitHub.
- **[VERIFY]** means confirm it in the source document before it goes in the paper.
- **Done when** marks the checkpoint for each phase.
- This plan contains no new facts about the topic. Wherever a fact is needed, the step tells you where to get it.

---

## 0. Folder map and rules for every phase

### 0.1 Folder map and source of truth

| Item | Location | Role |
|---|---|---|
| Final data | `data/clean/wdi_singapore_ph_2000_2023` | The only dataset behind every number, figure, caption, KPI, and slide. |
| Raw data and metadata | the `data` folder | Raw downloads and indicator metadata. All final data, from raw to clean, comes from here. |
| Sources | the `literature review` folder | Every citation and claim must trace to a file here. If a needed source is missing, do not substitute it or recall it from memory. Ask the user to upload it, precisely (B0). |
| Tableau workbook | the workbook with the EDA and the visualizations | Starting point for all final visuals (D7). |
| The paper | `ESTRELLA_COURSE PROJECT PROPOSAL_Crazy Rich, Never Hungry (2)` | The main source. The user wrote it and the professor graded it (98/100). Improve this document; do not replace it. |
| Guidelines and rubrics | the final course project guidelines (Rubric A and B) | Summarized in Section 3. If the file is not in the folder, ask the user to upload it. |

### 0.2 Writing preservation rule (applies to every edit of the paper)
Whatever the tone, wording, and style of the paper, keep it intact. Only summarize, delete, or insert text where it is necessary.
1. **Fix claims by the smallest possible edit.** When the claims ledger marks a sentence "reword" or "delete," change the smallest span (a verb, a qualifier, a number, a term) instead of rewriting the sentence.
2. **Insert only what the guidelines require and the draft lacks:** Sections V(d), VI, and VII; the AI-use disclosure; the dataset-organization details in III; an explicit "limitations" statement.
3. **Summarize or delete only to fit 10–12 pages.** Prefer cutting redundancy over rewriting prose.
4. **New text must sound like the existing paper:** its sentence rhythm, em-dash use, narrative framing, and recurring terms (for example, "paradox" and "agrarian").
5. **Keep the title,** the heading flavor, and the numbering style unless the professor says otherwise.
6. **Log every change** in `report/change-log.md`: location, before, after, reason (ledger ID or guideline), and type (fix, add, or condense).
7. **Show planned changes first and wait for approval** before any bulk edit. Work on a copy; never overwrite the original file.

### 0.3 No-invention and traceability rules
- Every number in the paper, captions, titles, KPI cards, and slides is computed from `data/clean/wdi_singapore_ph_2000_2023` by a saved script. Outputs go to `analysis/outputs/`.
- Every cited claim has a ledger row pointing to a file in `literature review` and a page, table, or section.
- Anything that cannot be verified is marked **[VERIFY]** and raised with the user. It is never filled in.
- Keep `report/ai-use-log.md`, one line per task: date, task, files touched. The report must disclose all AI use, including Kiro's.

### 0.4 Working conventions
- Never overwrite raw data, the clean CSV, the workbook, or the original paper. Write to new paths or new versions.
- After each task, summarize what changed and what is still unverified.
- Stop at the review points marked in this plan.

---

## 1. Decisions

### Locked
| Decision | Choice |
|---|---|
| Audiences | Policy decision-maker and food supply-chain professional |
| Path visuals | Connected scatterplots, one year-labeled path per country |
| Statistics | Descriptive statistics plus simple correlations, with explicit caveats |
| Palette | SG `#E8A33D`, PH `#1B7A6B`, MYS `#7A94B0`, IDN `#5C6B7A`, VNM `#9B8CA6`, THA `#B5A58A` (faded variants only on overlapping lines) |
| Typography and layout | Tableau Book; left-aligned 14pt bold titles; 9pt axis text; no vertical gridlines; light horizontal gridlines (`#E0E0E0`); no outer border |

### Also decided
- Philippine food imports are explored with WDI indicators only (Phase C4, Branch 1).
- "ASEAN" means the six economies in the panel. Use the wording "the six ASEAN economies studied" throughout.

### Defaults (the user can change these)
- Keep the title, and fix the scope wording in the body.
- Make SDG 2 the primary goal and SDG 12 a supporting lens. The rubric asks for alignment to "a specific SDG," so confirm this with the professor.
- Publish the dashboard on Tableau Public, and reuse SAS Viya output as static figures.
- Add the World Bank income-group classification as a secondary dataset, since the rubric mentions income-group disparities.

---

## 2. Professor feedback and where this plan answers it

| Comment | Where it is answered |
|---|---|
| Good introduction; excellent story framing | Section I keeps the narrative. Only the claims inside it change (Phase B and rule 0.2). |
| Be more careful with claims and generalization | Phase B (claims ledger and wording rules) and Appendix B |
| Show the country's path over time | Visuals V1 and V2, and the paths in the SG/PH drill-down (Phase D) |
| Analysis of undernourishment with ASEAN | VI.2 and visuals V1 and V5 |
| Drill down; zoom in on Singapore and the Philippines | Visual V4, the dashboard "Countries shown" control, and VI.1 |
| Explore the food imports of the Philippines | VI.1 and VI.2, visuals V2 and V3 |

---

## 3. Rubric map

**Rubric A (report)**

| Criterion (pts) | Where it is satisfied | What a grader will look for |
|---|---|---|
| Background and SDG rationale (5) | I | SDG 2 explicit with a sourced significance; SDG 12 justified or demoted |
| Statement of the Problem (5) | II | RQs and objectives aligned 1:1; scope; **limitations** (not only delimitations) |
| Literature review (5) | IV | Several sources used critically; gap stated in scoped language |
| Dataset description and preparation (10) | III and V(b) | Source, coverage, organization, secondary datasets, justified cleaning steps |
| EDA (10) | V(c) | Summary statistics, 3–4 preliminary visuals, comments on distributions, patterns, outliers |
| Data visualization (25) | V(d) and dashboard | 4–6 polished visuals plus a working published link; design justified by the two audiences |
| Analysis and insights (25) | VI | Every RQ answered from the visuals; values, periods, and comparisons; correlation vs causation; SDG tie; an original insight |
| Conclusion and recommendations (15) | VII | Synthesis, specific evidence-based recommendations, candid limitations, future work |
| AI disclosure (required) | Own titled section | Present and specific |

**Rubric B (presentation, 50 pts)**: audience analysis and tailoring (10), dashboard demo (15), insights and recommendations per audience (15), delivery (5), Q&A (5).

---

## 4. Phase A: Lock logistics and decisions

**A1 [YOU] Dates.** Write on one page:
- The Week 16 consultation date.
- The presentation slot.
- The submission deadline (no later than the start of Week 18, per the guidelines).
- Whether the 10–12 page limit includes references and figures.

**A2 [YOU] Questions for the professor.** Ask at the consultation, or by email sooner:
1. Does "ASEAN" in the undernourishment comment mean the six economies, or the wider bloc?
2. Is there a preferred format for the AI-use disclosure?
3. Should sections use Roman numerals, or can ACM numbering stay if the titles match I–VII?
4. If the dashboard is on Tableau Public, can SAS Viya figures count toward the 4–6 polished visuals?

**A3 [KIRO and YOU] Audience worksheets.**
- [KIRO] Complete Appendix C for each audience from the persona text (the dataset cleaning document, Section III, if it is in the folder; otherwise ask the user to upload it). A seed draft is already in Appendix C.
- [YOU] Fill in the open cells, and edit anything that does not match what you believe.
- Both audiences are professionals, so make the differences explicit: the decisions they make, their time horizon, their KPIs, and their viewing context.
- Audiences cannot change after the consultation, so settle this first.

**A4 [YOU] Access check.**
- Tableau Desktop can publish to Tableau Public under your account.
- Your SAS Viya report still opens.
- The GitHub repo is reachable.
- The Overleaf project compiles.

**A5 [KIRO] Dataset version check.** Open `data/clean/wdi_singapore_ph_2000_2023`. Confirm the paper's §6.2 schema: 14 columns, 144 rows, 6 countries x 24 years, and no duplicate (Country Code, Year) keys. If the file has 12 columns (no `Food_Net_Trade_Pct` or `Log_GDP_Per_Capita`), write the derived columns into a new file with the formulas in §6.2 and report the difference. Do not overwrite the original.

**A6 [KIRO] Raw-to-clean reconciliation.** Write `analysis/reconcile_raw_to_clean.py`. For each indicator, read the raw file from the `data` folder (drop footer rows, unpivot the year columns, map ".." to null) and compare every country-year-indicator value with the clean file. Report every mismatch. Reproduce the null count (35 of 1,008 cells) and its breakdown: 24 Singapore undernourishment, 5 undernourishment in 2000 for the other economies, and 6 Food_Production_Index in 2023.

**Done when:** dates are written down, the audience worksheets are drafted, the clean file is confirmed against the paper's schema, and the reconciliation reports zero unexplained mismatches.

---

## 5. Phase B: Verify sources and build the claims ledger (before rewriting anything)

**B0 [KIRO] Source inventory and upload requests.**
1. List every file in `literature review`.
2. Match every entry in the paper's reference list ([1]–[9]) and every item in the table below to a file there.
3. For each source that is missing, write an upload request in this exact format: **Title | author or organization | year | claim IDs it supports | page, table, or section needed | why no substitute will do.**
4. Stop and wait for the uploads before verifying or rewording any claim that depends on them.

| Source | Why it is needed | Where it matters |
|---|---|---|
| Clapp (2017), *Food Policy* 66, 88–96 | A page for every sentence attributed to Clapp | §1, §5.1 |
| FAO, IFAD, UNICEF, WFP, WHO (2023), SOFI 2023, including the undernourishment annex table | How low prevalence is reported; the definition | §3.2, §6.2–6.3, §7.3 |
| FAO et al. (2025), Asia and the Pacific regional overview | Currently uncited; use or drop | Reference [3] |
| FAO et al. (2026), SOFI 2026 | Currently uncited; check whether it updates undernourishment | Reference [4] |
| Integrated Rural Development Foundation (2025), press statement | Vulnerability and RA 11203 claims | §2.1, §5.3 |
| NEDA (2023), Philippine Development Plan 2023–2028 | Policy-framework claims, with page references | §3.2(5), §5.3 |
| Singapore Food Agency (2022), "A Sustainable Food System for Singapore and Beyond" | "Over 90%," "180 countries and regions," stockpiling, ACT Fund, "30 by 30" | §1, §5.1–5.2 |
| Singapore Food Agency (2026), media factsheet | Same claims; the URL is missing from the reference | §5.2 |
| WDI indicator metadata (in the `data` folder) | Definitions, reference periods, license, last-updated date | §4, §6.3 |

Needed but not yet in the paper (ask the user to upload if absent):
- The text or an official summary of RA 11203, and one empirical evaluation of rice import volumes and prices after 2019 (PIDS, IRRI, or peer-reviewed).
- The UN SDG 2 and SDG 12 official target pages, and the indicator-framework entry for undernourishment.
- A source for Singapore's re-export or entrepôt trade, and a source for Vietnam's export composition. Needed only if those explanations stay in the paper. Otherwise, remove the explanations.
- FAO food-insecurity (FIES-based) figures for the Philippines, for the limitations. A 44.7% figure for the Philippines surfaced earlier through a secondary site and is **unverified**. Do not use it until it is confirmed in the FAO report.
- The World Bank income-group classification (current release), only if added as a secondary dataset.
- The credit and license for the hawker photo.
- Sources found earlier and not yet in the paper: the IRRI "Fastforward" piece, the Springer *Food Security* paper on IRRI rice breeding in the Philippines and Indonesia, and PIDS publications. Add them to the literature review only if the user uploads them and each claim is checked.

**B1 [KIRO] Create the claims ledger** (Appendix A) at `report/claims-ledger.md`, seeded with Appendix F. Add a row for every sentence that cites a source or states a number.

**B2 [KIRO] Verify in priority order, reading the files in `literature review`; [YOU] confirm the outcomes.**

| Priority | Item | What to extract |
|---|---|---|
| P1 | How FAO and WDI handle low undernourishment prevalence | One citable sentence plus page or table. Also what the 3-year average and its year label mean, and why 2000 is empty. Read the WDI metadata for `SN.ITK.DEFC.ZS` and the SOFI annex tables. |
| P1 | Clapp (2017), full text | The page for every sentence attributed to Clapp |
| P1 | SFA documents (2022, 2026) | Page or section for each claim listed above |
| P2 | RA 11203 and one empirical evaluation | What the law replaced, and what the evidence says about rice import volumes and prices after 2019 |
| P2 | UN SDG pages | Exact SDG 2 and SDG 12 target wording, and the indicator number for undernourishment |
| P2 | WDI metadata for `AG.PRD.FOOD.XD` | The reference period, to cite for the 2023 gap |
| P3 | Singapore re-export trade; Vietnam export composition | Only if the explanations stay |
| P4 | FIES-based figures; income-group classification | Only if added |

**B3 Outcome rule for each ledger row**
- Confirmed: keep it, and cite the page.
- Partly supported: reword to what the source says, using the smallest edit (rule 0.2).
- Not found: delete it, or label it explicitly as the author's interpretation.

**B4 [KIRO] Wording rules.** Apply Appendix B throughout the paper, the abstract, captions, and dashboard text, within rule 0.2.

**B5 [KIRO] Definition fixes from the WDI metadata**
- WDI's "food" in the import and export shares covers SITC sections 0, 1 (beverages and tobacco), 4, and division 22 (oil seeds), not only food. Say so in the dataset section.
- Call these shares "value shares of merchandise trade." Table 1's "expenditure" wording is looser than the definition.
- Cite the license (CC BY-4.0) and the "last updated" date shown in the metadata file.

**Done when:** every ledger row has a status, no P1 item is unresolved, and every upload request has been answered or consciously dropped.

---

## 6. Phase C: Analysis design

**C1 [KIRO] Align RQs and objectives 1:1** (Appendix E). Known issues in the current draft:
- RQ3's GDP question has no matching objective.
- Objective 2 (import share vs productivity) has no RQ.
- RQ1 says "evolution... evolved."
- "Moderate" in RQ3 implies an interaction effect that is not being tested. Say "relate to."

Default Section VI structure (keeps the professor's three additions inside the RQs):
- **VI.1 RQ1, trade paths.** All six economies, then a zoom on Singapore and the Philippines, then a zoom on Philippine food imports.
- **VI.2 RQ2, agrarian weight and undernourishment across the five reporting ASEAN economies.** Includes Philippine import share vs undernourishment.
- **VI.3 RQ3, income coupling and transferability.**

**C2 Statistics to compute [KIRO, from the clean CSV, with scripts; YOU cross-check at least two in Tableau]**
1. Endpoints and changes for each indicator and country (2000 to 2023; undernourishment 2001 to 2023), in percentage points and as ratios where meaningful.
2. ASEAN undernourishment, five reporting economies: 2001 and 2023 levels, change in points, rank order then and now, and how close each series sits to the reporting floor. Singapore is stated as "not reported."
3. Correlations (Pearson r, with Spearman as a robustness check) and **n**:
   - Five-economy pooled `Log_GDP_Per_Capita` vs `Undernourishment_Pct`, and the same for each country separately.
   - Philippines only: undernourishment vs `Food_Imports_Pct`, `Food_Production_Index`, `Agricultural_Land_Pct`, and `Log_GDP_Per_Capita`.
   - The Philippine undernourishment/production-index overlap should be 22 years (2001–2022), based on the null pattern. Confirm it.
4. Philippine import volatility: year-over-year change, and values around 2008, 2019, and 2022 (descriptive only).
5. Singapore/Philippines ratios (for example, the GDP gap in 2023).

Use sample standard deviation (ddof=1), with "ASEAN peers" pooled over the 4 peer economies (96 rows). Do not report p-values as evidence. Undernourishment values are 3-year averages, so adjacent years overlap. Recompute the paper's Table 2 and list every mismatch.

Optional, only if time allows: correlations of year-over-year changes for the Philippines.

**C3 Caveat templates** (reuse in captions and VI)
- Two series that both drift over time can correlate without one explaining the other.
- The sample is small, so always report n.
- Undernourishment values are 3-year averages, so adjacent years overlap. Treat p-values as indicative at best, or omit them.
- Country-level correlations do not describe individuals.
- Undernourishment measures one dimension of food security.
- The panel covers six economies, not the whole bloc.
- Event years (2008, 2019, 2022) are context, not demonstrated causes. Name your source for each event.

**C4 Secondary dataset for Philippine imports (decided: Branch 1, WDI only)**
- Use import share, export share, net trade, production index, land, and undernourishment.
- The limit: WDI gives one aggregate share, so no conclusions about specific commodities or suppliers. State this limit on the supply-chain view itself, and prepare for supplier-level questions in the Q&A (H3).
- Supplier-level or commodity-level data (for example, from UN Comtrade or FAOSTAT) is listed as future work.

**Review point 1:** the crosswalk, statistics table, and audience worksheets agree with each other. Pause for the user's review before the final visuals are built.

---

## 7. Phase D: Final visuals and dashboard

**D1 Proposed visual set** (6; confirm or change at review point 1)

| ID | Visual | Fields | Audience | RQ and comment |
|---|---|---|---|---|
| V1 | Connected scatter: log GDP vs undernourishment, one path per reporting economy, year-labeled | `Log_GDP_Per_Capita`, `Undernourishment_Pct`, `Year` (Path), `Country Name` | Policy | RQ3; path; ASEAN |
| V2 | Connected scatter, Philippines only: import share vs undernourishment, color by year, event years marked | `Food_Imports_Pct`, `Undernourishment_Pct`, `Year` | Supply chain and policy | RQ2; PH imports; path |
| V3 | Philippine trade panel: import share, export share, net trade, peers muted | `Food_Imports_Pct`, `Food_Exports_Pct`, `Food_Net_Trade_Pct` | Supply chain | RQ1; PH imports |
| V4 | Singapore vs Philippines zoom: 2000 to 2023 dumbbells per indicator, small multiples, with the peer range as context | Core indicators (own axes per panel) | Both | RQ1 and RQ3; drill-down |
| V5 | ASEAN undernourishment lines, 2001 to 2023, floor line, Singapore annotation | `Undernourishment_Pct` | Policy | RQ2; ASEAN |
| V6 | Correlation matrix, Philippines only, n stated (SAS Viya, filtered to the Philippines) | Selected indicators | Policy | RQ2; simple correlations |

Notes:
- Singapore has no undernourishment values, so it cannot appear in V1, V2, or V5 as data. Annotate it. Singapore enters through V3 (trade) and V4 (structure).
- The existing workbook may already contain some of these. D7 decides what to keep, modify, or rebuild.

**D2 Design rules** (already set; apply to every visual)
- Palette and typography as in Section 1.
- Do not rely on color alone: use direct labels and line weight to separate SG and PH. Use dark-gray text (`#333333`) for labels.
- Run a color-blindness simulator on the final dashboard.
- Every visual has a clear title, labeled axes with units, legends where needed, and a source line.
- Use accurate scales. Avoid truncated axes and misleading dual axes.

**D3 Mechanics to expect for V1.** The full click-by-click version is part of D7.
- Columns: log GDP. Rows: undernourishment. Mark type: line. Year on Path, set as exact date so the order is chronological.
- Color: country.
- A duplicated measure on a dual axis for circle marks that carry year labels.
- Label only selected years (for example, the first and last reporting years plus every fifth year). Test a calculated field for this in the workbook's version.
- Tableau lines have no native arrowheads, so show direction with year labels and a larger end marker.
- A reference line at the 2.5% floor, annotated.

**D4 Dashboard specification**
- **Structure:** one dashboard per audience (Policy view and Supply-chain view) with a "Countries shown" control (All six / Singapore and Philippines only) that provides the drill-down. Use a parameter or filter action.
- **Policy view (candidate content):** V5 and V1 first, then V4. KPI candidates: Philippine undernourishment change since 2001; GDP per capita gap; Singapore's "not reported" status.
- **Supply-chain view (candidate content):** V3 and V2 first, then V4. KPI candidates: Philippine import share and net trade position in 2023, and volatility.
- **Both views:**
  - The most important takeaway sits top-left.
  - Tooltips carry exact indicator definitions.
  - A source footer reads "World Bank WDI" with its last-updated date and license.
  - Filters are limited to those each audience needs.
- Decide the layout (desktop vs also phone) from the viewing contexts in the audience worksheets.

**D5 Publish and test**
- Save to Tableau Public (menu wording varies by version).
- Open the link in a private window and on a second device.
- Test every filter, action, and tooltip.
- Record the URL in the README, the report, and the slides.

**D6 SAS Viya figures.** Export V6 (and any other reused output) as static images, with the same palette and fonts.

**D7 [KIRO] Final dashboard build guide.** This is a required deliverable, and it is the only place the click path lives. Kiro writes the guide; Kiro does not click Tableau for the user. The guide must be detailed and precise enough that the user can execute it from top to bottom with no outside knowledge and finish with a submission-ready and presentation-ready dashboard: specific buttons and menu paths, shelves, calculated-field formulas, design details (palette hex, fonts, sizes, gridlines, borders, padding), exact titles, subtitles, captions, annotations, tooltips, KPI labels, footers, drill-downs (the "Countries shown" control and any sheet zoom), publish steps, export sizes for the report, and a demo click path for each audience. Do not leave any design decision to "adjust as needed." Do not summarize a section as "build V1 as a connected scatter." Every visual gets the full step format below.

*Before writing the guide*
1. Inspect the Tableau workbook. If it is a `.twbx`, unzip it and read the `.twb`. List every worksheet and dashboard, the fields in use, every calculated field with its formula, parameters, actions, color assignments, fonts, sizes, and axis titles. Record the workbook version.
2. Search the workbook for stale labels (for example, "Constant 2015," which would contradict the paper's current-US$ GDP).
3. Map each existing sheet to V1–V6 and mark it KEEP, MODIFY, or REBUILD, with the reason. Do not rebuild what already works.
4. Take every number, label year, and event year from `analysis/outputs/`, not from memory.

*Output files*
- `tableau/dashboard-build-guide.md` (the click-by-click guide).
- `tableau/dashboard-text.md` (every title, subtitle, caption, annotation, tooltip, KPI label, footer, and limitation note, in one place, so the same text feeds the report captions and the slides).
- `tableau/dashboard-qa-checklist.md`.
- `presentation/demo-script.md`.

*Format of every step:* number | action | exact UI path (menu names, for example Format > Font...) | exact value to enter (text, formula, hex code, pixel size, or setting) | what you should see afterward | the common pitfall. When menu wording differs between Tableau versions, give both and say which one the workbook uses. If a UI step cannot be verified from the workbook or documentation, mark it **[UNVERIFIED UI]** instead of guessing.

*Required sections*
1. **Setup.** Connect to the final CSV, create the extract, and fix data types. Set display names, default number formats, and hidden fields. Create the sets and parameters.
2. **Calculated fields and parameters.** Exact names and formulas: the "Countries shown" parameter and its include flag, the label-year field, the KPI fields, and the event flags.
3. **One section per visual (V1–V6).**
   - Sheet name and size.
   - Shelves: Columns, Rows, and Marks (Color, Size, Detail, Label, Tooltip, Path, Shape).
   - Dual-axis steps, including synchronizing axes and hiding headers.
   - Axis ranges, titles, tick formats, and gridlines.
   - Reference lines and bands (value, label text, style).
   - Annotations (exact text and anchor).
   - Legend placement.
   - Title, subtitle, and caption text.
   - Tooltip text (exact, with field tags).
   - Filters and sort order.
   - Colors (hex), fonts, and sizes.
   - An accessibility note and a "what you should see" check.
4. **KPI cards.** The exact calculations and the text layout.
5. **Policy dashboard and Supply-chain dashboard** (each):
   - Size in pixels.
   - Container structure, padding, borders, and background.
   - Object order and visual hierarchy.
   - Title and subtitle text.
   - Filters (which sheets they apply to).
   - Actions (filter, highlight, or parameter).
   - Navigation between the two dashboards.
   - Source footer.
   - Device layouts, if the audience worksheets call for them.
6. **Drill-down.** The "Countries shown" control end to end, plus any sheet-level zoom, with a test script (click, then expected result).
7. **Text.** All dashboard text in the user's voice (rule 0.2), hedged per Appendix B. Include the limitation notes: "WDI has no supplier-level data" on the supply-chain view, and the Singapore "not reported" note.
8. **Accessibility and quality checks.** Color-blindness simulation, contrast, minimum font sizes, label overlap, and scales. Use consistent axis ranges across small multiples wherever comparison is intended.
9. **Publishing.** Exact steps to publish to Tableau Public: extract settings, the tab setting, workbook name, description, and tags. Verify the link in a private window and on a second device, and record the URL.
10. **Report and slide assets.** Exact export steps and sizes for each visual, file names, and alt text.
11. **Presentation-ready.** A demo click path for each audience (three tasks each), timing, a fallback screenshot set, and a "reset to default state" checklist.
12. **Submission checklist.**

**Review point 2:** the guide is complete and the user has built and published the dashboard from it. Pause for the user's review of the live link.

---

## 8. Phase E: Write

**E0 Editing procedure (applies to everything below).** Follow rule 0.2 exactly:
1. Work on a copy of the paper.
2. Produce a change list and wait for the user's approval.
3. Apply the changes, and log every one in `report/change-log.md`.

**E1 Order:** V(d) and VI, then VII, then revise I–V using the ledger, then the AI disclosure, then the abstract last.

**E2 VI template (per RQ)**
1. The question.
2. The evidence, with a figure reference and specific values, periods, and comparisons.
3. A correlation-vs-causation statement (C3).
4. The tie to the SDG.
5. Any unexpected finding.
6. The limits.

Candidate unexpected findings, already visible in the data (recompute before using):
- Vietnam's food export share fell from 25.3% (2000) to 9.4% (2023).
- Malaysia's reported undernourishment values sit between 2.5% and 3.8%, near the reporting floor.

**E3 VII template:** 3–4 key insights, an SDG synthesis, 2–3 recommendations (each: evidence, then recommendation, then hedge), candid limitations, and concrete future work. The guidelines keep the report format common to all teams. Audience-specific framing belongs in the dashboard and the presentation.

**E4 V(d) audience paragraph.** Keep it short: who the two audiences are, how they differ, and 2–3 design choices each audience drove.

**E5 AI-use disclosure.** See Appendix D. It must cover every AI tool used, including Kiro. [KIRO] can list its own contributions from `report/ai-use-log.md`. [YOU] add the other tools and tasks, and what you verified yourself. Do not draft the disclosure from assumptions.

**E6 Literature review upgrade**
- Add 3–5 verified sources, only from files in `literature review`. Verify each before citing.
- Use page-level citations.
- Rewrite the gap statement in scoped language ("in the sources reviewed"), changing only what is needed (rule 0.2).

**E7 Background upgrade.** SDG 2 as primary, with its target and indicator named. Add sourced global significance. Keep the story framing. Keep the hawker photo only if its credit and license are resolved and the caption's claims are supported.

**Review point 3:** a full draft with the change log. Pause for a claims pass (Appendix B) and a rubric pass.

---

## 9. Phase F: Fit and format

**F1 Headings.** Map the current sections to I–VII.

**F2 Page budget (targets; adjust once figures are placed)**

| Part | Pages |
|---|---|
| Title and abstract | 0.5 |
| I Background | 0.6 |
| II Problem | 0.9 |
| III Dataset | 0.6 |
| IV Literature | 1.2 |
| V(a) Indicators | 0.3 |
| V(b) Preparation | 0.8 |
| V(c) EDA | 0.9 |
| V(d) Visualizations and audiences | 2.2 |
| VI Analysis | 1.7 |
| VII Conclusion | 0.9 |
| AI disclosure | 0.2 |
| References | 0.7 |
| **Total** | **11.5** |

The current draft's page budget favors the 35-point sections. This one shifts space toward the 65-point sections. Condense Methodology (b) from its current length by summarizing, not rewriting (rule 0.2).

**F3 Figures**
- A single column is about 3.3 in wide and the full text width is about 7 in. Confirm both in the compiled PDF.
- Export images at high resolution. Zoom to 100% in the PDF to check that axis text is readable.
- Use `figure*` for wide figures.

**F4 Compile checks**
- No leftover conference placeholders.
- No internal filenames in prose.
- Every `\bibitem` is cited.
- All reference URLs are present.
- No overfull boxes in tables.

**F5 Wording pass.** Read the full text against Appendix B.

---

## 10. Phase G: Repository and QA

Guideline E: submit a GitHub repository or a ZIP with all scripts and workbooks used for data processing and visualization, the prepared dataset(s), and a README with setup instructions. Kiro builds this tree. The user creates the empty GitHub repository and pushes, or uploads the ZIP. Kiro never invents a remote URL.

**G1 Structure.** Use the folders that already exist. Add only what is missing. The uploadable root is the course-project folder itself (or a copy named `github-upload/` if the working folder contains files that must not be published). Required contents:

| Path | What belongs there | Guideline E role |
|---|---|---|
| `README.md` | Setup and reproduction, filled only from verified files | README with setup instructions |
| `data/raw/` | Original World Bank downloads, untouched | Traceability back to source |
| `data/clean/` | The prepared dataset actually used (14-column file once derived). Do not overwrite the 12-column original if both exist | Prepared dataset(s) |
| `analysis/` | `derive_fields.py`, `reconcile_raw_to_clean.py`, `compute_stats.py`, and `outputs/` | Scripts for processing |
| `tableau/` | Workbook (`.twb` or `.twbx`), Prep flow if present, `dashboard-build-guide.md`, `dashboard-text.md`, `dashboard-qa-checklist.md` | Workbook used for visualization |
| `sas-viya/` | Exported figure(s) and a one-line note of how they were produced | Workbook or export used for visualization |
| `report/` | LaTeX or the proposal copy, figures, PDF when compiled, `claims-ledger.md`, `change-log.md`, `ai-use-log.md` | The paper the README points to |
| `presentation/` | `demo-script.md` and, when they exist, the slide file | Not required by E; include so the submission is complete |
| `literature review/` | Only files the user already placed there. Do not download substitutes | Sources behind citations |
| `.gitignore` | See G4 | Keeps the push clean |

Do not add a second parallel data pipeline. Every number in the README traces to `analysis/outputs/`.

**G2 README.** Write it only after the statistics and the claims pass exist, so it does not invent content. Required sections, each filled or marked **[VERIFY]** if the fact is not in a file yet:

1. Project title and one-sentence scope (six economies, 2000–2023, SDG 2 primary).
2. What the repository contains (the folder map).
3. Data sources and licenses: World Bank WDI, the indicator codes, CC BY-4.0, and the last-updated date from the metadata file. Secondary datasets only if one was actually added.
4. How the data was prepared: raw file names, what the scripts drop or derive, the null rule (left unimputed), and the path of the file the dashboard uses.
5. How to reproduce the statistics: Python version, `pip` requirements if any, the exact command for each script, and where the CSVs land.
6. How to open the workbooks: Tableau Desktop version recorded from the `.twb`, which CSV to connect, and SAS Viya only if an export is in `sas-viya/`.
7. Dashboard link: leave a blank line labeled **[YOU: paste Tableau Public URL]**. Do not invent it.
8. Report: which PDF is the submission, and that AI use is disclosed in the report and logged in `report/ai-use-log.md`.
9. Software versions actually observed. Do not guess.
10. What is not in this repo and why (for example supplier-level trade, which is future work).

**G3 Final QA.** Walk Rubric A and Rubric B line by line against the finished materials, with a file or page reference for each row. Then walk Guideline E: a reviewer who clones the repo can find the scripts, the workbook, the prepared CSV, and can follow the README without asking where a file lives.

**G4 Git and what not to commit.**
- Initialize git in the upload root if it is not already a repo. Do not change git config (no new `user.name` or `user.email`). Do not push. Do not create the GitHub remote.
- `.gitignore` must exclude: OS junk (`.DS_Store`), editor junk, `__pycache__/`, `*.pyc`, Python virtualenvs, `node_modules/`, Tableau temporary files (`*.tmp`, `*.tbm`), Windows shortcut files (`*.lnk`), and any file that contains a token or password. Do not ignore the prepared CSV, the scripts, the `.twb`/`.twbx`, or the PDF.
- If a `.hyper` or `.twbx` is large, still include it when it is the prepared dataset or the workbook the guidelines ask for. Note its size in the README. Do not delete the user's original to save space.
- First commit message, only if the user asks for a commit: `Add course project data, scripts, and report materials`. Until then, leave the tree uncommitted and say it is ready to commit.
- Also write `submission/course-project.zip` containing the same tree with `.git` excluded, so the LMS ZIP option in Guideline E is ready even if GitHub is not.

**G5 Done when.** The README's reproduce commands have been run once from a clean outputs folder and match `analysis/outputs/`. The ZIP exists. A short `report/repo-checklist.md` lists every Guideline E item as present or **[YOU]** (the only expected **[YOU]** is the Tableau Public URL and the GitHub push itself).

**Review point 4:** stop. The user reviews the tree, commits if they want, creates the GitHub repository, and pushes or uploads the ZIP.

---

## 11. Phase H: Presentation (10 minutes plus 5-minute Q&A)

**H1 Outline and timing (adjust to rehearsal)**

| Segment | Time |
|---|---|
| Two audience-profile slides | 1.5 min |
| Problem and RQs | 1 min |
| Live dashboard demo (Policy view, then Supply-chain view) | 3.5 min |
| Key insights | 1.5 min |
| Conclusion and recommendations, framed per audience | 1.5 min |
| Call to action for each audience | 0.5 min |

**H2 Demo script.** Three tasks per audience, taken from `presentation/demo-script.md` (D7). Practice them until they run without hunting for filters.

**H3 Q&A bank.** Prepare answers in the voice of each audience for questions like:
- What would I do with this tomorrow?
- Why can't Singapore be plotted on undernourishment?
- Does rising import share cause the decline in undernourishment?
- Who supplies the Philippines' food imports? (Answer from the stated WDI limit and the future-work item in C4.)
- Why six economies?
- Why connected scatterplots? Why a log scale?
- What data would change your conclusion?

**H4 Rehearsal.** Time it twice, once with the live dashboard and once with a backup screenshot deck in case the link fails.

---

## Appendices

**A. Claims ledger columns:** ID | Where in paper | Exact wording | Source | Page or table | Status (confirmed, reword, delete) | New wording

**B. Wording glossary**

| Instead of | Use |
|---|---|
| proves, demonstrates, validates | is consistent with, suggests |
| due to, because of | coincides with; "[source] attributes this to..." |
| across ASEAN | across the six ASEAN economies studied |
| the lowest or highest in ASEAN | lowest or highest among the six economies studied (year) |
| import dependency or reliance | food import share of merchandise imports |
| strongly correlates | r = ..., n = ... |
| improved access | lower prevalence of undernourishment (as WDI defines it) |
| the first, only, or missing analysis | in the sources reviewed |

**C. Audience worksheet.** For each audience, answer the guidelines' six questions, plus one extra row. Seed draft, from the persona text; the **[YOU]** cells are open.

| Question | Policy decision-maker | Food supply-chain professional |
|---|---|---|
| Who are they? | Policymakers, planners, or analysts in agriculture, trade, and food security | Professionals in food importing, distribution, retail, or supply-chain management |
| Data familiarity | Greater familiarity with economic and agricultural data. **[YOU]:** comfort with correlations and log scales? | Practical grasp of sourcing and disruption risk. **[YOU]:** comfort with charts and statistics? |
| Decision or question | Which Singapore strategies may be applicable to the Philippines, without implying the model can simply be replicated | How import share and trade patterns relate to food-system resilience, and what that means for sourcing and resilience decisions |
| KPIs (candidates) | Philippine undernourishment change since 2001; level vs the other reporting economies in 2023; GDP per capita gap; Singapore's "not reported" status | Philippine import share (2023 vs 2000); net trade position; year-over-year volatility; production index trend |
| Where, how, how long | **[YOU]** | **[YOU]** |
| Know, feel, do | Know: the model isn't directly replicable. Do: consider context-appropriate policy. Feel: **[YOU]** | Know: how Philippine trade and production trends compare with Singapore and peers. Do/feel: **[YOU]** |
| How they differ | Policy design; longer horizon **[YOU]**; analytical detail | Sourcing and risk decisions; operational horizon **[YOU]**; trend and volatility detail |

**D. AI-disclosure information checklist.** Gather:
- The tool names and versions (Kiro, Gemini, Claude, and any others).
- The tasks each was used for (drafting, editing, code, statistics, Tableau guidance, LaTeX debugging, source summarization).
- What you verified yourself.
- What you changed.
- Which outputs were used verbatim vs adapted.
- A statement of your responsibility for the final content.

Then write 3–5 sentences in a clearly titled section.

**E. Crosswalk columns:** RQ | Objective | Indicators | Visual(s) | Statistic | Allowed claim | Not allowed

**F. Known issues (seed rows for the claims ledger; scan the paper to confirm each is still present)**
1. "Lowest in ASEAN" and "across ASEAN" overgeneralize from six economies.
2. Causal wording:
   - Abstract: "demonstrate... transferable policy frameworks."
   - "proves... validating... a critical moderator."
   - Lower import prices "contributed to... reducing undernourishment."
   - Tariffs "accelerating food import volumes."
   - Vietnam's export drop "due to rapid macro-industrialization."
   - "Demonstrates improved access."
3. "Import dependency/reliance" and "volumes" conflict with the paper's own delimitation that the indicator is a value share.
4. The `Undernourishment_Reported` flag marks every null FALSE, so it cannot distinguish below-threshold from edge-of-series gaps. The text claims it can.
5. Unsourced explanations: why Singapore's food share is small; the hawker photo caption ("subsidized," "socialized"); the null-year explanations ("release lag," "earliest year of regional coverage").
6. Sentences attributed to Clapp (2017), and the SFA attribution of "less than 1.1% of land area," need source checks. 1.1% is the WDI period mean.
7. "Qualitative tariffs" (RA 11203) reads as an error.
8. The research-gap statement is a universal negative. Scope it to "in the sources reviewed."
9. A 24-year mean (40.6%) is mixed with 2023 values in the same sentences.
10. RQ3's GDP question has no matching objective, Objective 2 has no RQ, and "moderate" implies an untested interaction.
11. The FAO approximately-2.5% reporting threshold is not yet sourced.
12. WDI's "food" in the import and export shares includes SITC sections 0, 1 (beverages and tobacco), 4, and division 22.
13. Figure 4's axis title may say "Constant 2015 USD." Also: figures are too small to read, internal filenames (`eda-1.png`) appear in prose, references [3] and [4] are uncited, [5], [6], and [8] lack URLs, and the photo needs a credit.

**G. Previously computed facts (recompute each from the clean CSV, and flag any difference)**
- Philippines `Food_Imports_Pct`: 7.0% in 2000, a low of about 6.5% in 2003, 13.79% in 2020, a high of about 13.92% in 2022, 13.91% in 2023. There is no 14.2% peak in 2020, so search the paper for "14.2".
- Singapore `Food_Imports_Pct`: about 2.2% to 4.1% over the period; 4.0% in 2023.
- GDP per capita in 2023: Singapore about $86,383, Philippines about $3,804, ratio about 22.7.
- Philippines `Undernourishment_Pct`: 18.5% in 2001, 3.0% in 2023, median 14.3%.
- Vietnam `Food_Exports_Pct`: 25.3% in 2000, 9.4% in 2023.
- Malaysia reported undernourishment: between 2.5% and 3.8%.
- Philippines `Agricultural_Land_Pct`: mean 40.6%, range about 37.3% to 42.7%. Singapore mean about 1.1%, range about 0.9% to 1.8%.
