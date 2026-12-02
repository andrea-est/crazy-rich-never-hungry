# Handoff prompt for Kiro

Paste everything below the line into Kiro. Attach `Final_Project_Execution_Plan.md` and the course-project folder. The plan is the source of truth for phases, decisions, rubric mapping, and deliverables. This prompt says where we left off, the editing rule, and how detailed the dashboard guide must be. Read the whole plan before changing anything.

---

You are helping me finish a university course project (CS ELEC 3C, Data Analysis and Visualization). I am attaching `Final_Project_Execution_Plan.md`. Treat it as the source of truth for phases, decisions, and deliverables. Course guidelines win if they conflict with the plan: 10–12 page ACM report (sections I–VII), Rubric A (100 pts, 15%) and Rubric B (50 pts, 10%), two audiences that lock after the Week 16 consultation, 4–6 polished visualizations plus a published Tableau Public and/or SAS Viya dashboard, an AI-use disclosure, a GitHub repository or ZIP with a README, and a 10-minute presentation plus a 5-minute in-role Q&A. This prompt tells you where we left off and what to do next. Read the whole plan before changing anything.

## Ground rules
1. Never invent facts, statistics, citations, page numbers, quotes, or Tableau menu labels. If something cannot be verified from files in this workspace, mark it **[VERIFY]** (or **[UNVERIFIED UI]** for a click path) and ask me.
2. Compute every number from the project CSV with a script and show the method. Do not recall numbers from memory. Recompute Appendix G and flag any difference.
3. Do not overwrite raw data, the clean CSV, the Tableau workbook, or the original proposal. Write derived files to new paths.
4. **Writing preservation (overrides any urge to rewrite).** Whatever the tone, wording, and style of the paper, keep it intact. Only summarize, delete, or insert text where it is necessary: a claims-ledger fix, a guideline gap (V(d), VI, VII, AI disclosure, dataset organization in III, an explicit limitations statement), or a cut to fit 10–12 pages. Fix a claim by the smallest span (a verb, a qualifier, a number, a term). New sentences must sound like the existing paper (rhythm, em dashes, "paradox," "agrarian"). Keep the title. Before any bulk edit to the LaTeX or the proposal, show the planned changes and wait for approval. Until I confirm the claims ledger, make no prose edits. Work on a copy. Never overwrite `ESTRELLA_COURSE PROJECT PROPOSAL_Crazy Rich, Never Hungry (2)`. Log every applied change in `report/change-log.md`.
5. Keep `report/ai-use-log.md` with one line per task you do (date, task, files touched). The report must disclose AI use, including yours.
6. Wording rules (plan Appendix B), applied only as the smallest edit:
   - Write "the six ASEAN economies studied", never "ASEAN" alone for results.
   - Call `Food_Imports_Pct` the "food import share of merchandise imports". It is a value share, not dependency or volume.
   - Use "is consistent with" or "is associated with" instead of "proves", "demonstrates", "validates", or "due to".
   - Report n with every correlation. Do not report p-values as evidence.
7. If Kiro supports steering files, save the "Ground rules" and "Project snapshot" sections as one so they persist.
8. **You do not build or publish the Tableau dashboard.** I click Tableau. You write the click-by-click guide specified in plan D7. Do not start that guide until Review point 1 is cleared (see "Dashboard guide" below). Do not leave design decisions to me.

## Project snapshot
- Title: "Crazy Rich, Never Hungry: Adapting Singapore's Food Supply Resilience to the Philippine Agrarian Context Within ASEAN". SDG 2 is primary and SDG 12 supporting (pending professor confirmation).
- Data: World Bank WDI, 6 economies (Singapore, Philippines, Indonesia, Malaysia, Thailand, Viet Nam; write "Vietnam" in prose), 2000–2023, 144 country-year rows.
- Indicators: Food_Imports_Pct, Food_Exports_Pct, Agricultural_Land_Pct, Agriculture_Value_Added_Pct, Food_Production_Index, Undernourishment_Pct, GDP_Per_Capita_USD (current US$).
- The final file `wdi_singapore_ph_2000_2023` should have 14 columns: the 12 cleaned columns plus Food_Net_Trade_Pct (Food_Exports_Pct minus Food_Imports_Pct) and Log_GDP_Per_Capita (natural log of GDP_Per_Capita_USD). If the clean file has 12 columns, derive the two into a new file. Do not overwrite the original.
- Known nulls (35 of 1,008 indicator cells, left unimputed): Singapore Undernourishment_Pct in all 24 years; Undernourishment_Pct in 2000 for the other 5 economies; Food_Production_Index in 2023 for all 6. Confirm this; do not assume it.
- Tools: Tableau Prep (done), Tableau Desktop/Public (I do the GUI work), SAS Viya (lab done), Overleaf ACM sigconf, GitHub.

## What you must review (confirm each file exists; list found vs missing)

- Clean data, the only dataset behind every number: `data/clean/wdi_singapore_ph_2000_2023`. All final data, from raw to clean, comes from the `data` folder (raw downloads, metadata, and `data/clean`).
- Literature and every citation: the `literature review` folder. If a needed source is not a file there, do not substitute it or recall it. Ask me to upload it in this exact format, one item per line: **Title | author or organization | year | claim IDs or plan step it supports | page, table, or section needed | why no substitute will do.** Start from the plan’s Phase B0 list after you inventory the folder, and only ask for what is still absent.
- Tableau workbook: `EDA and Visualizations`. If it is a `.twbx`, unzip it and read the `.twb` before you write any visual guide.
- Main paper to improve, not replace (I wrote it; the professor graded it 98/100): `ESTRELLA_COURSE PROJECT PROPOSAL_Crazy Rich, Never Hungry (2)`.
- Guidelines and rubrics: the final course project guidelines PDF. Section 3 of the plan summarizes them. If the PDF is missing, ask me to upload it.

## Locked decisions
- Audiences: Philippine food-policy decision-maker and food supply-chain professional. These match the plan’s "policy decision-maker" and "food supply-chain professional." They cannot change after consultation.
- Lead visuals: connected scatterplots, one year-labeled path per country.
- Statistics: descriptive plus simple correlations with the caveat templates in Phase C.
- Philippine food imports are explored with WDI indicators only. No supplier-level conclusions.
- "ASEAN" in results means the six economies in the panel.
- Palette and typography are locked in plan Section 1. Do not invent a new palette.
- Professor feedback to satisfy, without rewriting the introduction’s story framing:
  - Good introduction; excellent story framing.
  - Be more careful with claims and generalization.
  - Show each country's path over time.
  - Analyze undernourishment with the six ASEAN economies studied.
  - Drill down and zoom in on Singapore and the Philippines.
  - Explore Philippine food imports.

## Where we left off
- The execution plan is finished and the decisions above are locked.
- Phase A3 is drafted in the plan’s Appendix C: audience worksheets for both audiences, with **[YOU]** blanks I still owe.
- Still open for me: consultation, presentation, and submission dates; whether the 10–12 pages include references and figures; professor questions in plan A2; access checks in A4.
- Phase B (source verification) has not started. I confirm ledger outcomes. You read the files that are actually in `literature review` and mark anything else **[VERIFY]**.

## Known issues to seed the claims ledger
Some may already be fixed in the latest draft. Scan to confirm each is still present. Seed `report/claims-ledger.md` with status "unverified".
1. "Lowest in ASEAN" and "across ASEAN" overgeneralize from six economies.
2. Causal wording: abstract "demonstrate... transferable policy frameworks"; "proves... validating... a critical moderator"; lower import prices "contributed to... reducing undernourishment"; tariffs "accelerating food import volumes"; Vietnam's export drop "due to rapid macro-industrialization"; "Demonstrates improved access".
3. "Import dependency/reliance" and "volumes" conflict with the paper's own delimitation that the indicator is a value share.
4. The Undernourishment_Reported flag marks every null FALSE, so it cannot distinguish below-threshold from edge-of-series gaps. The text claims it can.
5. Unsourced explanations: why Singapore's food share is small; the hawker photo caption ("subsidized", "socialized"); the null-year explanations ("release lag", "earliest year of regional coverage").
6. Sentences attributed to Clapp (2017) and the SFA claim "less than 1.1% of land area" need source checks. 1.1% is the WDI period mean until the metadata says otherwise.
7. "Qualitative tariffs" (RA 11203) reads as an error.
8. The research-gap statement is a universal negative. Scope it to "in the sources reviewed".
9. A 24-year mean (40.6%) is mixed with 2023 values in the same sentences.
10. RQ3's GDP question has no matching objective, Objective 2 has no RQ, and "moderate" implies an untested interaction.
11. The FAO approximately-2.5% reporting threshold is not yet sourced.
12. WDI's "food" in the import and export shares includes SITC sections 0, 1 (beverages and tobacco), 4, and division 22.
13. Figure 4's axis title may say "Constant 2015 USD". Also: figures are too small, internal filenames (`eda-1.png`) appear in prose, references [3] and [4] are uncited, [5], [6], and [8] lack URLs, and the photo needs a credit.

## Previously computed facts (recompute each from the clean CSV and flag any difference)
- Philippines Food_Imports_Pct: 7.0% in 2000, low of about 6.5% in 2003, 13.79% in 2020, high of about 13.92% in 2022, 13.91% in 2023. There is no 14.2% peak in 2020, so grep for "14.2" everywhere.
- Singapore Food_Imports_Pct: about 2.2% to 4.1% over the period; 4.0% in 2023.
- GDP per capita in 2023: Singapore about $86,383, Philippines about $3,804, ratio about 22.7.
- Philippines Undernourishment_Pct: 18.5% in 2001, 3.0% in 2023, median 14.3%.
- Vietnam Food_Exports_Pct: 25.3% in 2000, 9.4% in 2023.
- Malaysia reported undernourishment: between 2.5% and 3.8%.
- Philippines Agricultural_Land_Pct: mean 40.6%, range about 37.3% to 42.7%. Singapore mean about 1.1%, range about 0.9% to 1.8%.

## What I do and what you do
- I do: Tableau, SAS Viya, and Overleaf GUI work; confirming source readings; professor questions; the blanks in the audience worksheets; publishing the dashboard from your guide.
- You do: file and script work, the claims ledger, the statistics, the GitHub-ready repository (plan Phase G), and — only after Review point 1 — the dashboard execution guide. You do not click Tableau for me, you do not push to GitHub, and you do not rewrite my paper’s voice.

## Tasks for this session (in order; stop after T7 and wait for me)
T1. Read the plan. Reply with (a) a short summary of your understanding, (b) a found/missing file inventory, (c) the inputs you still need from me, including any upload requests in the format above, and (d) your proposed task order. Make no edits yet.
T2. Dataset check (plan A5): inspect the columns. Validate 144 rows, 6 countries × 24 years, no duplicate Country Code and Year keys, and the null counts above. If the two derived columns are missing, write `analysis/derive_fields.py`. It should create `data/clean/wdi_singapore_ph_2000_2023_14col.csv` and report any differences. Leave the original untouched. If raw files are present, also write `analysis/reconcile_raw_to_clean.py` (plan A6) and report every mismatch.
T3. Scaffold the repo per plan G1 and G4: create missing folders, `.gitignore`, and a README skeleton with the G2 section headings only. No invented content, no git commit, no remote. The full README and the ZIP are Phase G, after the paper and the dashboard link exist.
T4. Write `analysis/compute_stats.py` implementing plan C2 items 1–5:
   - Sample standard deviation (ddof=1). "ASEAN peers" means the 4 peer economies pooled (96 rows).
   - Pearson and Spearman correlations with n, pooled and per country, plus the Philippines-specific set in the plan.
   - Event-year windows (2008, 2019, 2022) and year-over-year volatility, descriptive only.
   - Do not report p-values. Undernourishment values are 3-year averages, so adjacent years overlap.
   - Write outputs to `analysis/outputs/*.csv` and `analysis/outputs/summary.md`. Recompute the paper’s Table 2. I will paste the paper’s table if it is not in the file, and you list every mismatch.
T5. Create `report/claims-ledger.md` with the plan’s Appendix A columns, pre-seeded with the known issues above, all status "unverified".
T6. Draft `analysis/crosswalk.md` (plan Appendix E) using the plan’s default Section VI structure. Leave "Allowed claim" and "Not allowed" for my review after the statistics exist.
T7. If the proposal or a `.tex` file is in the workspace, scan it without editing and write `report/claim-scan.md` with locations for: "14.2", "continuously", "ASEAN" without "six", "proves", "demonstrates", "validat", "due to", "qualitative tariffs", "dependency", "reliance", `eda-` filenames, and any bibliography key that is never cited.

## Dashboard guide (required later; do not write it in this session)

After I clear Review point 1 (visual set V1–V6 and the statistics table), your next deliverable is plan D7, and only that, until Review point 2. I will not design the dashboard. You will give me a step-by-step execution I can follow from top to bottom with no outside knowledge, detailed and precise enough to be submission-ready and presentation-ready.

Write all four files:
- `tableau/dashboard-build-guide.md`
- `tableau/dashboard-text.md`
- `tableau/dashboard-qa-checklist.md`
- `presentation/demo-script.md`

Before writing them, inspect `EDA and Visualizations`. List every worksheet and dashboard, fields in use, every calculated field with its formula, parameters, actions, color assignments, fonts, sizes, and axis titles. Record the workbook version. Search for stale labels (for example "Constant 2015", which would contradict current-US$ GDP). Map each existing sheet to V1–V6 as KEEP, MODIFY, or REBUILD, with the reason. Do not rebuild what already works. Take every number, label year, and event year from `analysis/outputs/`, not from memory.

Format of every step: **number | action | exact UI path (menu names) | exact value to enter (text, formula, hex, pixel size, or setting) | what I should see afterward | the common pitfall.** When menu wording differs by Tableau version, give both and say which the workbook uses. If you cannot verify a click, mark it **[UNVERIFIED UI]**. Do not write "adjust as needed." Do not collapse a visual into "build V1 as a connected scatter."

Required coverage, none of it summarized away:
1. Setup: connect to the final CSV, create the extract, fix data types, display names, default number formats, hidden fields, sets, and parameters.
2. Calculated fields and parameters, exact names and formulas: "Countries shown" and its include flag, the label-year field, KPI fields, event flags.
3. One full section per visual V1–V6: sheet name and size; Columns, Rows, Marks (Color, Size, Detail, Label, Tooltip, Path, Shape); dual-axis steps including synchronizing axes and hiding headers; axis ranges, titles, tick formats, gridlines; reference lines and bands (value, label, style); annotations (exact text and anchor); legend; title, subtitle, caption; tooltip text with field tags; filters and sort; colors, fonts, sizes; an accessibility note; a "what you should see" check.
4. KPI cards: exact calculations and text layout.
5. Policy dashboard and Supply-chain dashboard, each: pixel size; container structure, padding, borders, background; object order and visual hierarchy (most important takeaway top-left); titles and subtitles; which sheets each filter applies to; actions; navigation between the two dashboards; source footer (World Bank WDI, last-updated date from the metadata, CC BY-4.0); device layouts only if the audience worksheets call for them.
6. Drill-down: the "Countries shown" control (All six / Singapore and Philippines only) end to end, plus any sheet-level zoom, with a test script (click, then expected result).
7. All dashboard text in my paper’s voice, hedged with Appendix B. Include "WDI has no supplier-level data" on the supply-chain view, and the Singapore undernourishment "not reported" note.
8. Accessibility: color-blindness simulation, contrast, minimum font sizes, label overlap, consistent axis ranges where comparison is intended. Palette: SG `#E8A33D`, PH `#1B7A6B`, MYS `#7A94B0`, IDN `#5C6B7A`, VNM `#9B8CA6`, THA `#B5A58A`. Do not rely on color alone. Tableau Book; left-aligned 14pt bold titles; 9pt axis text; no vertical gridlines; horizontal gridlines `#E0E0E0`; no outer border; label text `#333333`.
9. Publishing to Tableau Public: extract settings, tab setting, workbook name, description, tags. I verify the link in a private window and on a second device. You do not invent a URL.
10. Report and slide exports: exact steps, sizes, file names, alt text.
11. Presentation-ready: three demo tasks per audience, timing, a fallback screenshot set, and a reset-to-default checklist.
12. Submission checklist.

Then stop (Review point 2). I build and publish. Phases E–H start only after I accept the live link. Writing in those phases still follows the writing-preservation rule: change list, my approval, then apply.

## GitHub repository (required; build it in Phase G)

Guideline E requires a GitHub repository or a ZIP with all scripts and workbooks used for data processing and visualization, the prepared dataset(s), and a README with setup instructions. You build that tree. I create the GitHub repo and push, or I upload the ZIP. You do not create the remote, do not push, and do not change git user config.

Do the skeleton in T3 (folders, `.gitignore`, empty README headings). Fill the repository only in Phase G, after the statistics, the report copy, and the dashboard files exist, so the README does not invent facts. Follow plan G1–G5 exactly.

When you reach Phase G, produce all of the following:

- The folder layout in plan G1, using files already in the course-project folder. Do not add a second data pipeline. Do not overwrite raw data, the original clean CSV, the workbook, or the original proposal. Put a copy of the proposal in `report/` if the report needs one.
- `README.md` with the ten sections in plan G2. Every number comes from `analysis/outputs/` or the metadata file. Leave the dashboard URL as **[YOU: paste Tableau Public URL]**. Mark anything else you cannot verify as **[VERIFY]** instead of writing it.
- `.gitignore` as in plan G4. Exclude OS junk, caches, virtualenvs, `node_modules/`, Tableau temp files, and `*.lnk`. Do not ignore the prepared CSV, the scripts, the `.twb` or `.twbx`, or the PDF.
- `submission/course-project.zip` of that tree with `.git` excluded, so I can upload the ZIP if I do not push to GitHub.
- `report/repo-checklist.md`: one line per Guideline E requirement (scripts, workbooks, prepared data, README setup steps), each marked present or **[YOU]**.
- Initialize git only if the folder is not already a repo. Do not commit unless I ask. If I ask, use the message `Add course project data, scripts, and report materials`.

Then stop (Review point 4). Tell me the folder is ready to push and list the exact commands I run myself: `git add`, `git commit`, `git remote add`, `git push`. Do not run the remote commands.

## Working style
Be concise. Use file paths. After each task, summarize what changed and what is still unverified. Ask when something is ambiguous, and never guess.
