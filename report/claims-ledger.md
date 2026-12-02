# Claims ledger

Status values stay **unverified** until you confirm the source page. Wording edits, where made, are on `sigconf-revised.tex` only. `sigconf (2).tex` is unchanged.

| ID | Where in paper | Exact wording | Source | Page or table | Status | New wording |
|---|---|---|---|---|---|---|
| 1 | Intro, `sigconf (2).tex` line 66 | "the lowest in ASEAN"; "across ASEAN" | The panel is six economies | — | unverified | Revised copy says "among the six ASEAN economies studied" |
| 2a | Abstract | "demonstrate... transferable policy frameworks" | — | — | unverified | "are consistent with"; "candidates"; SDG 2 primary |
| 2b | EDA scatter, line 276 | "proves... validating... a critical moderator" | Correlation is from the CSV, not from Clapp | `analysis/outputs/correlations.csv` | unverified | r and n reported; Malaysia exception stated; Clapp removed from that sentence |
| 2c | Literature, line 159 | lower import prices "contributed to... reducing undernourishment" | IRDF file is in the folder; page not extracted | **[VERIFY]** | unverified | Coincidence, not a cause. Needs the PIDS file if the price claim returns |
| 2d | Literature, line 159 | "qualitative tariffs" / "accelerating food import volumes" | RA 11203 is not in the folder | **[VERIFY]** | unverified | "quantitative import restrictions gave way to tariffs"; volumes not claimed from WDI |
| 2e | EDA, line 248 | Vietnam export drop "due to rapid macro-industrialization" | No file in `Literature Review` | — | unverified | The 25.3 to 9.4 fall stays. The cause does not |
| 2f | EDA, line 262 | "Demonstrates improved access" | WDI defines prevalence, not access | metadata in `sg_paradox_raw_meta.csv` | unverified | "lower prevalence of undernourishment, as WDI defines it" |
| 3 | Problem and RQ1 | "import dependency/reliance" and volumes | Paper's own delimitation; WDI metadata SITC list | `sg_paradox_raw_meta.csv` series `TM.VAL.FOOD.ZS.UN` | unverified | "food import share of merchandise imports" |
| 4 | Methodology, flag formula | Flag "distinguishes" below-threshold from edge gaps | Formula is `IF ISNULL THEN FALSE ELSE TRUE` | clean CSV | unverified | Flag is false for every null. Singapore is 24 nulls; the other five are null in 2000 |
| 5 | Intro and caption | Why Singapore's share is small; hawker "subsidized"/"socialized"; nulls as "release lag" / "earliest year" | Not established from a page in the folder | — | unverified | Subsidized/socialized removed. Re-export and industrialization kept as topics, not as causes. Photo credit still missing |
| 6 | Literature | "less than 1.1% of land area" cited to SFA | 1.1% is the WDI mean (1.097) | `analysis/outputs/previously_computed_check.md` | unverified | Cited to WDI as the 2000–2023 mean |
| 7 | Literature | "Qualitative tariffs" | Reads as an error for tariffication | RA 11203 text not in folder | unverified | Replaced with quantitative restrictions to tariffs. Statute still needs to be added before that sentence is confirmed |
| 8 | Research gap | Universal "what is missing" | — | — | unverified | "In the sources reviewed" |
| 9 | Abstract and intro | 40.6% beside 2023 figures | 40.6 is the period mean | recomputed 40.592 | unverified | Labeled "2000–2023 mean" |
| 10 | RQs and objectives | RQ3 GDP question had no objective; "moderate" | — | — | unverified | "relate to"; a fourth objective asks for the correlation with n |
| 11 | Methodology | FAO approximately-2.5% threshold | Local SOFI PDF text did not search. UN SDG metadata page says FAO does not report PoU below 2.5%. That page is not in `Literature Review` yet | **[VERIFY]** | unverified | Blank is "not reported", not a plotted 2.5 |
| 12 | Dataset | WDI "food" includes SITC 0, 1, 4, and 22 | `sg_paradox_raw_meta.csv` | definitions for `TM.VAL.FOOD.ZS.UN` and `TX.VAL.FOOD.ZS.UN` | unverified | Sentence added on the copy from that metadata file |
| 13 | Workbook EDA 3 axis; prose filenames; bib | Axis "Constant 2015 USD"; `eda-1.png` in prose; `fao2025asia` and `fao2026sofi` never cited; IRDF, PDP, SFA 2026 lack URLs in the TeX; photo credit | Workbook line for the axis title; `report/claim-scan.md` | `EDA and Visualizations.twb` | unverified | Filenames removed from headings. Axis fix is in the Tableau guide. Bibliography entries were not deleted |

Previously stated figures were recomputed. No material difference. There is no 14.2% Philippine import peak. The only `14.2` in the original TeX is the peer standard deviation for food export share, and it matches the recomputed 14.2 within rounding. Table 2 matched within rounding. Singapore's GDP-per-capita mean is 50000.49, which prints as 50,000.
