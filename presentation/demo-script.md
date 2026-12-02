# Demo script

10 minutes of presentation, about 3.5 minutes of live dashboard. If the link fails, use the PNGs in `presentation/` and say the live workbook is the same sheets.

Reset before you walk in: parameter `Countries shown` = `All six`. Dashboard = `Policy`. No marks selected.

## Timing

| Segment | Minutes |
|---|---|
| Two audience profiles | 1.5 |
| Problem and the three questions | 1.0 |
| Live demo, Policy then Supply chain | 3.5 |
| Three findings | 1.5 |
| Recommendations, one per audience | 1.5 |
| One sentence each audience can use tomorrow | 0.5 |

## Policy audience — three clicks

1. Leave `Countries shown` on `All six`. Point at V5. Say: “Among the five economies that report undernourishment, the Philippines moved from 18.5% in 2001 to 3.0% in 2023. Singapore is not a line. The series is not reported. Malaysia stays between 2.5% and 3.8%.”
2. Point at V1, then at the Malaysia row in V1b. Say: “Four paths slope down with log GDP per capita. Malaysia does not. Pooled r is −0.848, n = 115. Malaysia’s r is 0.109, n = 23. That is an association. It is not a cause, and it is not ASEAN as a whole.”
3. Switch the parameter to `Singapore and Philippines only`, then point at the V4 land and log-GDP dumbbells. Say: “The mean land share is about 40.6% against about 1.1%. The 2023 GDP per capita gap is 22.71 times, current US$. Singapore’s measures are candidates, not a template. The 4.03% merchandise import share is not the same fact as importing most of the physical food supply.”

Switch the parameter back to `All six` before the next audience.

## Supply-chain audience — three clicks

1. Open `Supply chain`. Point at the first KPI and at V3’s import pane. Say: “The Philippine food import share of merchandise imports was 7.02% in 2000 and 13.91% in 2023. The high was 13.92% in 2022. This is a value share. WDI has no supplier-level data.”
2. Point at the 2008 annotation on V2. Say: “The share rose 3.47 points into 2008. That year is context on the path. The chart does not identify a cause, and the undernourishment decline from 18.5% to 3.0% is not identified as the effect of imports. r = −0.843, n = 23.”
3. Point at the net-trade KPI. Say: “In 2023 the export share minus the import share is −5.49 percentage points. Viet Nam’s export share fell from 25.31% to 9.36%. The fall is in the series. The cause is not in this file.”

## Sentences if you are asked

- Why is Singapore missing from the hunger chart? The cells are blank for all 24 years. A printed 2.5 may mean below 2.5%. A blank is not a printed 2.5%.
- Did imports reduce hunger? The two Philippine series move in opposite directions. That is consistent with a shared trend. It is not a cause.
- Who supplies the Philippines? This workbook cannot say. WDI has no supplier field.
- Why six countries? The panel is Singapore, the Philippines, Indonesia, Malaysia, Thailand, and Viet Nam. The results are not a claim about every ASEAN member.
- Why a connected scatter? The question was the path over the years. A line through the years keeps the order. A cloud does not.
- Why a log scale? 2023 GDP per capita is about $86,383 against $3,804. On a raw dollar axis the Philippines compresses. The log is the natural log of current US$, not 2015 dollars.
- What would change the conclusion? A supplier or commodity series, or a page that shows Singapore’s blank is in fact a measured rate.

## Fallback

If Tableau Public does not load, open, in order: `v5-undernourishment-lines.png`, `v1-income-path.png`, `v3-trade-paths.png`, `v2-ph-import-path.png`. Use the same three sentences per audience. Do not invent a URL.

## Reset

Parameter `All six`. Dashboard `Policy`. Clear selections. Then stop sharing.
