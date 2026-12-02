# Crazy Rich, Never Hungry

Adapting Singapore's food supply resilience to the Philippine agrarian context within the six ASEAN economies studied (Singapore, the Philippines, Indonesia, Malaysia, Thailand, and Viet Nam), 2000–2023. SDG 2 is the primary goal. SDG 12 is a supporting lens.

This repository has the files the course asks to submit with the code and data: the scripts, the Tableau workbooks, the prepared dataset, and the setup notes. The written report is submitted as the compiled PDF. The source of that PDF is `sigconf-revised.tex`.

## What is here

- `data/raw/` — the seven World Bank downloads the reconciliation script reads.
- `data/clean/wdi_singapore_ph_2000_2023.csv` — the prepared panel. Every number in the paper comes from this file.
- `data/wdi_singapore_ph_2000_2023.hyper` and `data/correlations.hyper` — the extracts the final workbook opens.
- `sg_paradox_raw.csv`, `sg_paradox_raw_meta.csv`, `wdi_singapore_ph_2000_2023_flow.tfl`, and `sg_paradox_cleaning_flow.tflx` — the Tableau Prep inputs and flows.
- `analysis/derive_fields.py`, `analysis/reconcile_raw_to_clean.py`, `analysis/compute_stats.py`, and `analysis/outputs/`.
- `Crazy-Rich-Never-Hungry-final.twb` — Policy and Supply Chain dashboards.
- `EDA and Visualizations.twb` — the exploratory workbook.
- `sas-viya/NOT_USED.txt` — SAS Viya was not used. The visuals are Tableau.
- `sigconf-revised.tex` — ACM sigconf source, with the figures it includes.
- `presentation/demo-script.md` — the 10-minute script. It matches the paper.
- `report/ai-use-log.md` — the disclosure behind the note in the paper.
- `report/audience-worksheets.md` — the two audiences used in the dashboards and the talk.

## Data

World Bank World Development Indicators. `sg_paradox_raw_meta.csv` states CC BY-4.0. The raw downloads record `Last Updated: 07/13/2026`. Series codes: `TM.VAL.FOOD.ZS.UN`, `TX.VAL.FOOD.ZS.UN`, `AG.LND.AGRI.ZS`, `NV.AGR.TOTL.ZS`, `AG.PRD.FOOD.XD`, `SN.ITK.DEFC.ZS`, `NY.GDP.PCAP.CD`. No income-group file is included.

The clean panel has 144 rows and 14 columns. Thirty-five of 1,008 indicator cells are null and were left unimputed. `Food_Net_Trade_Pct` is exports minus imports. `Log_GDP_Per_Capita` is the natural log of current-US$ GDP per capita.

## Reproduce the statistics

Python 3.15.2, pandas 3.1.0, numpy 2.5.4 (`requirements.txt`). From this folder:

```
python analysis/derive_fields.py
python analysis/reconcile_raw_to_clean.py
python analysis/compute_stats.py
```

## Open the workbook

Tableau Desktop 2026.2.1 (build 20262.26.0708.1337), Windows. Open `Crazy-Rich-Never-Hungry-final.twb`. The extracts sit in `data/`. If Tableau asks for a path, point it at those two `.hyper` files. The dashboards are named Policy and Supply Chain.

Published views, 2 December 2026:

- Policy: https://public.tableau.com/views/Crazy-Rich-Never-Hungry-final/Policy
- Supply chain: https://public.tableau.com/views/Crazy-Rich-Never-Hungry-final/SupplyChain

If a public view does not render, open the `.twb` locally. The sheets are the same.

## Report

Compile `sigconf-revised.tex` with pdfLaTeX on the ACM acmart sigconf template. `acmart.cls` is not in this folder. Upload the `.tex` file together with `singapore-hawker.jpeg`, `eda-1.png`, `eda-2.png`, `eda-3.png`, and the `presentation/` figures the source includes. The course limit is 10–12 pages including figures and references. The copy compiled before these source edits was 9 pages, so recompile and check the count before you submit the PDF.

AI use is disclosed in the paper and recorded in `report/ai-use-log.md`.
