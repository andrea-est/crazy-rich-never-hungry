# Dashboard text

Paste these strings. They match the hedged wording in `sigconf-revised.tex`. GDP is current US$, from `analysis/outputs/`. Country names in formulas use the data value `Viet Nam`. The legend may show the existing alias Vietnam.

## Shared footer

World Bank World Development Indicators, last updated 07/13/2026, CC BY-4.0. Food import and export shares are value shares of merchandise trade (SITC Rev. 3 sections 0, 1, and 4, plus division 22). Six economies, 2000–2023. Undernourishment values are 3-year averages, so adjacent years overlap.

## Policy dashboard

Title: Food security paths across the six ASEAN economies studied

Subtitle: SDG 2 is the question. Singapore’s undernourishment series is not reported.

## Supply-chain dashboard

Title: Philippine food import share of merchandise imports, 2000–2023

Subtitle: A value share, not a volume and not a supplier list. WDI has no supplier-level data.

## V1 — Connected scatter, income and undernourishment

Title: Log GDP per capita and undernourishment, five reporting economies

Subtitle: One path per economy, 2001–2023. Singapore is not on this chart.

Axis, columns: Log GDP per capita (natural log of current US$)

Axis, rows: Prevalence of undernourishment (% of population)

Reference line label: Printed 2.5 may mean below 2.5%. A blank is not a 2.5.

Caption: Pooled Pearson r = −0.848, Spearman rho = −0.848, n = 115. Malaysia does not follow the same slope (r = 0.109, rho = −0.099, n = 23). The association is consistent with an income gradient in four of the five series. It is not a cause.

Annotation, empty Singapore region: Singapore: not reported (24 null years).

Tooltip: Economy: <Country Name>. Year: <Year>. Log GDP per capita: <AVG(Log GDP Per Capita)>. Undernourishment: <AVG(Undernourishment Pct)>%. This is a 3-year average.

## V1b — Small table beside V1

Title: Income association by reporting economy

Column headers: Economy | Pearson r | Spearman rho | n

Rows, from `analysis/outputs/correlations.csv`:

- Philippines | −0.866 | −0.998 | 23
- Indonesia | −0.918 | −0.902 | 23
- Malaysia | 0.109 | −0.099 | 23
- Thailand | −0.958 | −0.950 | 23
- Viet Nam | −0.993 | −1.000 | 23
- Five economies, pooled | −0.848 | −0.848 | 115

Caption: No p-values. Malaysia is the row that a single ASEAN line would hide.

## V2 — Philippines only, import share and undernourishment

Title: Philippines: food import share and undernourishment

Subtitle: One path, 2001–2022. Production is missing in 2023; undernourishment is missing in 2000.

Axis, columns: Food import share of merchandise imports (%)

Axis, rows: Prevalence of undernourishment (% of population)

Caption: The share moved from 7.02% in 2000 to 13.91% in 2023 (high 13.92% in 2022). Undernourishment moved from 18.5% in 2001 to 3.0% in 2023. Pearson r = −0.843, Spearman rho = −0.895, n = 23. Two drifting series can move together. This chart does not show that imports caused the decline.

Event annotation, 2008: 2008: 10.78% import share, up 3.47 points from 2007. Context, not a cause.

Event annotation, 2019: 2019: 12.03% import share.

Event annotation, 2022: 2022: 13.92%, the period high.

Tooltip: Year: <Year>. Food import share: <AVG(Food Imports Pct)>%. Undernourishment: <AVG(Undernourishment Pct)>%. WDI has no supplier-level data.

## V3 — Philippine trade, peers muted

Title: Food trade value shares, six ASEAN economies studied

Subtitle: Philippines and Singapore in full color. Four peers muted. Net trade = export share minus import share.

Axis, columns: Year

Axis, rows: Percent of merchandise trade

Pane titles: Import share | Export share | Net trade

Caption: Philippines import share 7.02% (2000) and 13.91% (2023). Philippines net trade 2023 = 8.42 − 13.91 = −5.49 percentage points. Singapore’s import share stayed between 2.24% and 4.11% (4.03% in 2023). Viet Nam’s export share fell from 25.31% in 2000 to 9.36% in 2023. The fall is in the series. Its cause is not.

Tooltip: Economy: <Country Name>. Year: <Year>. Import share: <AVG(Food Imports Pct)>%. Export share: <AVG(Food Exports Pct)>%. Net trade: <AVG(Food Net Trade Pct)> percentage points.

## V4 — Singapore and Philippines, start versus end

Sheet titles, one each:

- Food import share of merchandise imports, 2000 and 2023
- Food export share of merchandise exports, 2000 and 2023
- Net trade, export share minus import share, 2000 and 2023
- Agricultural land, percent of land area, 2000 and 2023
- Undernourishment, percent of population, 2001 and 2023
- Food production index, 2000 and 2022 (2023 is null)
- Log GDP per capita, 2000 and 2023

Shared caption under the set: 2023 GDP per capita, current US$: Singapore $86,382.59, Philippines $3,804.08, ratio 22.71. The log panel is there so the Philippines remains visible. Singapore’s undernourishment dumbbell has no marks.

End labels to check after you build:

- Import share: Philippines 7.02 → 13.91. Singapore 3.24 → 4.03.
- Export share: Philippines 4.77 → 8.42. Singapore 2.24 → 2.87.
- Land: Philippines 37.68 → 42.67. Singapore 1.79 → 0.92.
- Undernourishment: Philippines 18.5 → 3.0. Singapore: not reported.
- Production index: Philippines 70.04 → 100.51. Singapore 57.18 → 131.01. End year is 2022.
- Undernourishment change for the Philippines: −15.5 percentage points.

## V5 — Undernourishment lines

Title: Undernourishment in the five reporting economies, 2001–2023

Subtitle: Singapore is annotated, not plotted.

Axis, columns: Year

Axis, rows: Prevalence of undernourishment (% of population)

Reference line label: 2.5. A printed 2.5 may mean below 2.5%. Malaysia’s series sits on that floor (2.5% to 3.8%).

Annotation: Singapore: not reported.

Caption: Philippines 18.5% (2001, second-highest of the five) to 3.0% (2023). Indonesia is the highest of the five in 2023, at 6.3%. Viet Nam 19.5% to 5.3%. Thailand 17.3% to 4.6%. This is one dimension of food security, for six economies, not the whole of ASEAN.

Tooltip: Economy: <Country Name>. Year: <Year>. Undernourishment: <AVG(Undernourishment Pct)>%.

## V6 — Philippines correlations

Title: Philippines: simple correlations with undernourishment

Subtitle: Pairwise n. No p-values. Adjacent undernourishment years overlap.

Column headers: Other series | Pearson r | Spearman rho | n

Rows:

- Food import share of merchandise imports | −0.843 | −0.895 | 23
- Food production index | −0.793 | −0.913 | 22
- Agricultural land, percent of land area | −0.842 | −0.995 | 23
- Log GDP per capita | −0.866 | −0.998 | 23

Caption: n = 22 on the production row because undernourishment starts in 2001 and the production index is null in 2023. A negative r means the two series moved in opposite directions in this sample. It does not name a cause.

## KPI cards

Policy, card 1: Philippine undernourishment, 18.5% in 2001 to 3.0% in 2023 (−15.5 points)

Policy, card 2: 2023 GDP per capita gap, 22.71× (Singapore $86,383 / Philippines $3,804, current US$)

Policy, card 3: Singapore undernourishment: not reported

Supply chain, card 1: Philippine food import share, 7.02% (2000) to 13.91% (2023)

Supply chain, card 2: Philippine net trade, 2023: −5.49 percentage points

Supply chain, card 3: Largest year-over-year rise: +3.47 points into 2008

## Limitation notes

Policy view, under V1: WDI leaves Singapore blank. Do not read the blank as a measured 2.5%.

Supply-chain view, under V3: WDI has no supplier-level data.

## Publish (you fill the URL)

Workbook name: Crazy Rich, Never Hungry — six ASEAN economies, 2000–2023

Description: Food import shares, undernourishment, and log GDP per capita for Singapore, the Philippines, Indonesia, Malaysia, Thailand, and Viet Nam. SDG 2. Value shares, not suppliers. Singapore’s undernourishment series is not reported.

Tags: food security, SDG 2, Philippines, Singapore, WDI, ASEAN

Do not invent the public URL. After you publish, paste it into `README.md`.
