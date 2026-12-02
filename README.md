# Crazy Rich, Never Hungry

Adapting Singapore's food supply resilience to the Philippine agrarian context within the six ASEAN economies studied (Singapore, the Philippines, Indonesia, Malaysia, Thailand, and Viet Nam), 2000–2023. SDG 2 is the primary goal. SDG 12 is a supporting lens.

## What the repository contains

- `data/raw/` — original World Bank downloads, untouched.
- `data/clean/wdi_singapore_ph_2000_2023.csv` — prepared panel used for every number.
- `data/*.hyper` — Tableau extracts of that panel and of `analysis/outputs/correlations.csv`.
- `analysis/` — `derive_fields.py`, `reconcile_raw_to_clean.py`, `compute_stats.py`, and `analysis/outputs/`.
- `Crazy-Rich-Never-Hungry-final.twb` — final Tableau workbook (Policy and Supply Chain dashboards).
- `EDA and Visualizations.twb` — earlier exploratory workbook.
- `tableau/` — dashboard build guide, text, and QA checklist.
- `sas-viya/NOT_USED.txt` — SAS Viya was not used. Visuals are Tableau.
- `sigconf-revised.tex` — ACM sigconf paper. `sigconf (2).tex` is the untouched original.
- `eda-1.png`, `eda-2.png`, `eda-3.png`, `singapore-hawker.jpeg`, and `presentation/` — figures.
- `report/` — claims ledger, change log, AI-use log, and audience worksheets.
- `presentation/demo-script.md` — 10-minute demo script.

## Data sources and licenses

World Bank World Development Indicators. Indicator metadata in `sg_paradox_raw_meta.csv` states CC BY-4.0. The raw downloads record `Last Updated: 07/13/2026`. Series codes: `TM.VAL.FOOD.ZS.UN`, `TX.VAL.FOOD.ZS.UN`, `AG.LND.AGRI.ZS`, `NV.AGR.TOTL.ZS`, `AG.PRD.FOOD.XD`, `SN.ITK.DEFC.ZS`, `NY.GDP.PCAP.CD`. No income-group file has been added.

## How the data was prepared

Seven raw DataBank files in `data/raw/` (footer rows dropped, `..` read as null). The clean panel is `data/clean/wdi_singapore_ph_2000_2023.csv`: 144 rows, 14 columns, 35 nulls out of 1,008 indicator cells, left unimputed. `Food_Net_Trade_Pct` is exports minus imports. `Log_GDP_Per_Capita` is the natural log of current-US$ GDP per capita. The dashboard connects to that clean CSV.

## How to reproduce the statistics

Python 3.15.2 with `pandas` 3.1.0 and `numpy` 2.5.4 (`requirements.txt`). From the project folder:

```
python analysis/derive_fields.py
python analysis/reconcile_raw_to_clean.py
python analysis/compute_stats.py
```

CSVs land in `analysis/outputs/`.

## How to open the workbooks

Open `Crazy-Rich-Never-Hungry-final.twb` in Tableau Desktop 2026.2.1 (build 20262.26.0708.1337) on Windows. It uses the extracts `data/wdi_singapore_ph_2000_2023.hyper` and `data/correlations.hyper`. The clean CSV those extracts were built from is `data/clean/wdi_singapore_ph_2000_2023.csv`. `EDA and Visualizations.twb` is the earlier exploratory workbook. SAS Viya was not used. If a Tableau Public view does not render, open this `.twb` locally. The dashboards in the file are named Policy and Supply Chain.

## Dashboard link

Tableau Public, Andrea Estrella, published 2 December 2026.

- Policy: https://public.tableau.com/views/Crazy-Rich-Never-Hungry-final/Policy
- Supply chain: https://public.tableau.com/views/Crazy-Rich-Never-Hungry-final/SupplyChain

## Report

The submission source is `sigconf-revised.tex` (ACM sigconf: `\documentclass[sigconf]{acmart}`). `ACM Formatting.docx` is the ACM Word sample template. It is not the paper.

`acmart.cls` is not in this folder. Compile on Overleaf with the ACM acmart template (sigconf), which is what the TeX already is, or with a local TeX install that provides `acmart`. `pdflatex` and `latexmk` are not on this machine, so this copy was not compiled. The submission PDF is **[YOU: paste the compiled PDF name]**.

Overleaf: upload `sigconf-revised.tex`, `singapore-hawker.jpeg`, `eda-1.png`, `eda-2.png`, `eda-3.png`, and the `presentation` folder. References are inline in `thebibliography`. Set the compiler to pdfLaTeX. GitHub stores the source. It does not compile it. The compiled PDF is **[YOU: add the PDF after Overleaf finishes]**.

AI use is disclosed in the report and logged in `report/ai-use-log.md`. The 10–12 page limit includes figures and references.

## Software versions actually observed

- Tableau workbook source build: 2026.2.1 (20262.26.0708.1337), Windows
- Python: 3.15.2
- pandas: 3.1.0
- numpy: 2.5.4

## What is not in this repo and why

Supplier-level and commodity-level trade are not in WDI. They are future work. SAS Viya exports are absent because the visuals are Tableau. The hawker photograph credit is not in the folder. This folder is a local git repository with no GitHub remote. Create an empty repository on GitHub, then from this folder run `git remote add origin <your repository URL>` and `git push -u origin master`.
