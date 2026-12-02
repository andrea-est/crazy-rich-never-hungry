# Tableau build guide

Workbook on disk: `EDA and Visualizations.twb`.
Recorded version: Tableau Desktop 2026.2.1, build `20262.26.0708.1337`, Windows, workbook `source-build` 2026.2.1, `version` 18.1.
Data the workbook already uses: `data/clean/wdi_singapore_ph_2000_2023.csv` (144 rows, 14 columns).
Every menu path below is **[UNVERIFIED UI]** for this Tableau build. The field names, the wrong axis title, the mark types, and the empty sheets were read from the `.twb`. If a menu name differs, use the command that reaches the same shelf, and do not change the hex values or the sentences in `tableau/dashboard-text.md`.

Save a copy before you edit. The original `.twb` stays as the EDA file.

## What is wrong with the current figures

The sheets are exploratory. They are not yet the 4–6 polished visuals the rubric scores. Titles say “ASEAN” for a six-economy panel. EDA 3’s horizontal axis says `Log GDP Per Capita (Constant 2015 USD)`. The field is the natural log of `GDP_Per_Capita_USD`, and the metadata says current US$. Sheet 3 is circles of log GDP against undernourishment, with no line through the years, so the path the professor asked for is missing. EDA 1 and “Food Import and Export Dependence” are already lines, which is the right mark for a time path, but they do not show net trade and they do not mute the four peers. Nothing in the workbook is a Philippines-only import-versus-undernourishment path, a start-versus-end comparison, an undernourishment line chart, or a correlation table with n. Sheet 8 and Sheet 9 are empty. There is no dashboard.

| Sheet in the workbook | Decision | Why |
|---|---|---|
| EDA 1: Comparative Trajectories… | KEEP as the preliminary EDA line chart, then export `eda-1.png` after the title fix | The line mark already works. Do not rebuild it. Fix the title so it says six economies, then export it for the paper’s EDA section. |
| EDA 2: Distribution of undernourishment… | KEEP as the preliminary box comparison, export `eda-2.png` after the title fix | Boxes answer “how wide is the distribution?” They are not the final path. |
| EDA 3: Bivariate scatter… | MODIFY the axis title only, then export `eda-3.png` | The circles can stay as the preliminary scatter. The Constant 2015 title cannot. The final path is a different sheet. |
| EDA 4: Country-Level Summary Statistics | KEEP, do not put it on the dashboard | It is the summary table. It is not one of the six visuals. |
| Food Import and Export Dependence by Country, 2000–2023 | MODIFY into V3 | Lines of import and export shares already exist, including the line-weight field that thickens Singapore and the Philippines. Add the net-trade pane and mute the peers. |
| Distribution of Undernourishment and Agricultural Economic Weight… | KEEP, do not publish | It repeats the box idea in EDA 2. Leave it off the dashboard. |
| Sheet 3 | MODIFY into V1 | Closest sheet to the income scatter. It has no regression line and its axis does not say Constant 2015. Add Path, year labels, the 2.5 note, and the palette. |
| Sheet 8 | REBUILD as V2 | Empty. Use it so you do not disturb a working sheet. |
| Sheet 9 | Leave unpublished | Empty. Do not put it on a dashboard. |
| No undernourishment line sheet | REBUILD as V5 | Boxes cannot show the 2001-to-2023 order. |
| No dumbbell sheet | REBUILD as V4 | Nothing compares 2000 with 2023 on a shared country axis. |
| No correlation sheet | REBUILD as V6 and V1b | SAS Viya is not used. The n and the r values come from `analysis/outputs/correlations.csv`, not from a trend-line p-value. |

Palette, typed exactly: Singapore `#E8A33D`, Philippines `#1B7A6B`, Malaysia `#7A94B0`, Indonesia `#5C6B7A`, Viet Nam `#9B8CA6`, Thailand `#B5A58A`.
Type: Tableau Book. Titles 14 pt bold, left aligned, color `#333333`. Axis text 9 pt, color `#333333`. No vertical gridlines. Horizontal gridlines `#E0E0E0`. No outer border. Do not use color as the only difference between Singapore and the Philippines: Singapore and the Philippines also keep the thicker line from the existing `Line_Emphasis` field (2.5 versus 0.5).

Formulas must use the stored names `Singapore`, `Philippines`, `Indonesia`, `Malaysia`, `Thailand`, `Viet Nam`. The workbook already aliases `Viet Nam` to Vietnam on some sheets. An alias changes the label. It does not change the value inside a calculation.

## 0. Save a copy and confirm the data

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 0.1 | Open the EDA workbook | File > Open | `EDA and Visualizations.twb` | The sheets listed above | Opening the `.twbr` recovery file instead of the `.twb` |
| 0.2 | Save a working copy | File > Save As | `tableau/Crazy-Rich-Never-Hungry-final.twb` | A second file. The original `.twb` is still in the project root | Saving over the original |
| 0.3 | Confirm the extract path | Data pane > `wdi_singapore_ph_2000_2023` > the connection | Directory `data/clean`, file `wdi_singapore_ph_2000_2023.csv` | 14 fields, including `Food Net Trade Pct` and `Log GDP Per Capita` | Connecting `data/wdi_singapore_ph_2000_2023.csv`, which is a second copy outside `clean` |
| 0.4 | Fix the stale axis on the preliminary scatter | Open sheet `EDA 3…` > right-click the horizontal axis > Edit Axis > Axis Titles | Title: `Log GDP per capita (natural log of current US$)` | The words Constant 2015 are gone | Leaving the sheet aggregated so you think the title is cosmetic. The unit is wrong either way |

## 1. Fields to create once

Create these on the `wdi_singapore_ph_2000_2023` data source. Right-click the data pane > Create Calculated Field, or Create Parameter. **[UNVERIFIED UI]**

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 1.1 | Parameter | Create Parameter | Name `Countries shown`. Data type String. List: `All six` and `Singapore and Philippines only`. Current value `All six` | A parameter control you can show later | A list that uses `Vietnam` instead of the parameter values above. The parameter is not a country name |
| 1.2 | Include flag | Create Calculated Field `Include Country`. Drag the parameter into the formula. Do not type `[Parameters].` | `[Countries shown] = "All six" OR [Country Name] = "Singapore" OR [Country Name] = "Philippines"` | A True/False field. Filter it to True | Typing `[Parameters].[Countries shown]`. Tableau rejects that. The parameter must already exist |
| 1.3 | Year labels for undernourishment | Calculated field `Label Year Under` | `IF [Year] = 2001 OR [Year] = 2005 OR [Year] = 2010 OR [Year] = 2015 OR [Year] = 2020 OR [Year] = 2023 THEN STR([Year]) END` | Null on the years you do not want labeled | Labeling every year. The paths cross and the labels collide |
| 1.4 | Year labels for trade | Calculated field `Label Year Trade` | `IF [Year] = 2000 OR [Year] = 2008 OR [Year] = 2015 OR [Year] = 2019 OR [Year] = 2022 OR [Year] = 2023 THEN STR([Year]) END` | 2008, 2019, and 2022 are the context years | Treating those years as causes in the label text |
| 1.5 | Event flag | Calculated field `Event Year` | `IF [Year] = 2008 OR [Year] = 2019 OR [Year] = 2022 THEN "Event year" ELSE "Other year" END` | Two values | Filtering the other years out. The path needs every year |
| 1.6 | Line weight, already present | Do not recreate | Existing `Line_Emphasis`: Singapore or Philippines = 2.5, else 0.5 | Field is already in the workbook | A second copy with a different name |

Start and end fields for V4. One pair per panel. Nulls are correct: a country-year that is not the end year drops out, and the average of the remaining value is that value.

| Field name | Formula |
|---|---|
| `Import Start` | `IF [Year] = 2000 THEN [Food Imports Pct] END` |
| `Import End` | `IF [Year] = 2023 THEN [Food Imports Pct] END` |
| `Export Start` | `IF [Year] = 2000 THEN [Food Exports Pct] END` |
| `Export End` | `IF [Year] = 2023 THEN [Food Exports Pct] END` |
| `Net Start` | `IF [Year] = 2000 THEN [Food Net Trade Pct] END` |
| `Net End` | `IF [Year] = 2023 THEN [Food Net Trade Pct] END` |
| `Land Start` | `IF [Year] = 2000 THEN [Agricultural Land Pct] END` |
| `Land End` | `IF [Year] = 2023 THEN [Agricultural Land Pct] END` |
| `Under Start` | `IF [Year] = 2001 THEN [Undernourishment Pct] END` |
| `Under End` | `IF [Year] = 2023 THEN [Undernourishment Pct] END` |
| `Prod Start` | `IF [Year] = 2000 THEN [Food Production Index] END` |
| `Prod End` | `IF [Year] = 2022 THEN [Food Production Index] END` |
| `Log GDP Start` | `IF [Year] = 2000 THEN [Log GDP Per Capita] END` |
| `Log GDP End` | `IF [Year] = 2023 THEN [Log GDP Per Capita] END` |

The production end year is 2022 because 2023 is null for all six economies. The undernourishment start year is 2001 because 2000 is null.

Number formats, right-click the field > Default Properties > Number Format **[UNVERIFIED UI]**:

- Import, export, land, undernourishment, agriculture value added: Number, custom `0.00"%"`.
- Net trade: Number, custom `0.00`. The unit is percentage points, already a difference of percents. Do not add a second percent sign in the axis title and the format.
- GDP per capita: Currency, US$, 0 decimal places.
- Log GDP: Number, 2 decimal places.
- `Year`: Number, 0 decimals, no thousands separator.

## 2. V1 — connected scatter of income and undernourishment

**What.** One line per reporting economy. Horizontal position is log GDP per capita. Vertical position is undernourishment. The line connects the years in order.

**Why this chart.** A connected scatter is how you show a path instead of a cloud. The policy reader needs the path because the professor asked for each country’s path, and because Malaysia’s path does not slope the way the other four do. RQ3. Singapore cannot be a mark: 24 nulls. Audience: policy.

**What is wrong now.** Sheet 3 is circles, title `GDP per Capita vs. Undernourishment, ASEAN 2000–2023.` The axis is `Log(GDP per Capita, USD)`, which is closer, but the mark is not a path and the title says ASEAN. EDA 3 adds country-specific regression lines and the Constant 2015 axis. Those regression lines read as a proof. Do not copy them onto V1.

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 2.1 | Duplicate Sheet 3 | Right-click the sheet tab > Duplicate | Rename the copy `V1 Income path` | A copy. Sheet 3 itself is unchanged | Editing Sheet 3 in place and losing the EDA version |
| 2.2 | Turn aggregation off | Analysis > Aggregate Measures | Unchecked | Marks multiply into one per country-year | A single dot per country |
| 2.3 | Shelves | Drag | Columns: `Log GDP Per Capita`. Rows: `Undernourishment Pct`. Detail: `Country Name`, `Year`. Path: `Year`. Color: `Country Name` | Five lines. No Singapore line | Leaving Measure Names on Color |
| 2.4 | Mark | Marks dropdown | Line | Chronological polylines | Path on a circle mark, which does not connect |
| 2.5 | Year as a dimension on Path | Right-click `Year` on Path | Discrete, sort ascending | The line does not zigzag by sort order | Converting Year to a date. It is an integer in this file |
| 2.6 | Colors | Color legend > Edit Colors > select each item > a color swatch that accepts a hex | Singapore `#E8A33D` (it will not appear), Philippines `#1B7A6B`, Malaysia `#7A94B0`, Indonesia `#5C6B7A`, Viet Nam `#9B8CA6`, Thailand `#B5A58A` | Five distinguishable lines | Assigning the color to the alias and a second color to `Viet Nam` |
| 2.7 | Thicker Philippines line | Size shelf | `Line_Emphasis`, or Size by a copy of that field | Philippines line heavier than Malaysia, Indonesia, Thailand, Viet Nam | Size on a field that is aggregated to the same number for every country |
| 2.8 | Year labels | Duplicate `Undernourishment Pct` onto Rows. Right-click the second pill > Dual Axis. Right-click the right axis > Synchronize Axis. On the second Marks card set Mark to Circle, put `Label Year Under` on Label, and set Color to the same country field | Circles only where the label field is not null: 2001, 2005, 2010, 2015, 2020, 2023 | Labels on every point |
| 2.9 | Hide the extra header | Right-click the right axis > Show Header | Unchecked | One vertical axis | Two axes with different ranges |
| 2.10 | Axis titles | Right-click each axis > Edit Axis | Columns title `Log GDP per capita (natural log of current US$)`. Rows title `Prevalence of undernourishment (% of population)` | No Constant 2015 | A fixed axis range copied from Sheet 3. Sheet 3’s x range starts below 0 (`min` about −0.75). Log GDP in this file is about 6 to 11.4. Set the range to Automatic |
| 2.11 | Gridlines | Format > Lines **[UNVERIFIED UI]** | Grid lines, columns: None. Rows: a solid line, color `#E0E0E0`. Zero lines: None if a zero line appears inside the plot | Horizontal lines only | A vertical gridline per tick |
| 2.12 | Reference line | Analytics pane > drag Reference Line to the undernourishment axis > Value | Value `2.5`. Label `Printed 2.5 may mean below 2.5%. A blank is not a 2.5.` Line color `#333333`, dashed | A horizontal line at 2.5 | Labeling it “Singapore” |
| 2.13 | Annotation | Right-click the plot > Annotate > Area | Text: `Singapore: not reported (24 null years).` | An annotation with no mark behind it | Dropping a fake 2.5 point for Singapore |
| 2.14 | Title | Double-click the title | 14 pt Tableau Book bold, left, `#333333`. Text from `dashboard-text.md` V1 title and subtitle | Title does not say ASEAN alone | Centered 12 pt title |
| 2.15 | Tooltip | Marks > Tooltip | The V1 tooltip in `dashboard-text.md` | Hover shows one year and one economy | A tooltip that says “improved access” |
| 2.16 | Filter | Filters shelf: `Include Country` = `Show`, and `Undernourishment Pct` special values > Non-null values if Tableau offers it | All six still shows five lines, because Singapore is null | The Include filter hiding the Philippines |
| 2.17 | Check | Look at the Philippines line | It should run from high undernourishment at the left toward 3.0 at the right | A line that includes 2000. The Philippines has no undernourishment in 2000 |

What you should see: five paths. Philippines, Indonesia, Thailand, and Viet Nam slope down as log GDP rises. Malaysia stays between 2.5 and 3.8 and does not slope down. No regression line. No p-value.

## 3. V1b — the table that stops a false ASEAN reading

**What.** The five country correlations plus the pooled row.

**Why.** The picture can look like one law. The table shows Malaysia’s r = 0.109, n = 23, against the pooled r = −0.848, n = 115. Policy audience. RQ3.

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 3.1 | New data source | Data > New Data Source > Text file | `analysis/outputs/correlations.csv` | Fields `scope`, `x`, `y`, `n`, `pearson_r`, `spearman_rho` | Blending this file to the country-year table. Leave it unblended |
| 3.2 | New sheet | Worksheet > New Worksheet | Name `V1b Income association` | An empty sheet using the correlations source | Building it from the WDI source and letting Tableau compute a different r |
| 3.3 | Filter | Drag `x` and `y` to Filters | `x` = `Log_GDP_Per_Capita`, `y` = `Undernourishment_Pct` | Six rows: five countries and the pooled row | Including the Philippine import-share rows on this sheet |
| 3.4 | Shelves | Rows: `scope`. Columns: Measure Names limited to `pearson_r`, `spearman_rho`, `n`. Text: Measure Values | Marks: Text, or Square if you use a highlight table | The numbers in `dashboard-text.md` | Rounding r to 1 decimal |
| 3.5 | Format | Format pane, default numbers | r and rho: `0.000`. n: `0` | Malaysia reads `0.109` and `23` | Adding a p-value from a table calculation |
| 3.6 | Title | Double-click title | Text from dashboard-text V1b. 14 pt bold, left, `#333333` | Caption names Malaysia | Title “ASEAN correlation” |

## 4. V2 — Philippines only, import share against undernourishment

**What.** One path. Horizontal: food import share. Vertical: undernourishment. Color or shape marks 2008, 2019, and 2022.

**Why.** The supply-chain reader’s question is the Philippine import path, not the six-country average. The policy reader uses the same sheet to see that the hunger series fell while the value share rose. RQ2. A connected scatter keeps the years in order. A scatter cloud does not.

**What is wrong now.** No sheet does this. EDA 1 plots the import share against time, which you are keeping. Sheet 8 is empty, so build V2 there.

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 4.1 | Use the empty sheet | Rename `Sheet 8` to `V2 PH import path` | Data source: the WDI csv, not the correlations csv | Empty shelves | Building on Sheet 3 |
| 4.2 | Filter to the Philippines | Drag `Country Name` to Filters | `Philippines` only | One country | Filtering with the alias list and dropping the row |
| 4.3 | Aggregation | Analysis > Aggregate Measures | Off | 23 marks with both values present (2001–2023). 2000 has no undernourishment, so it does not plot | A single averaged point |
| 4.4 | Shelves | Columns `Food Imports Pct`. Rows `Undernourishment Pct`. Detail `Year`. Path `Year`. Color `Event Year` | Mark: Line | One line from the upper left (about 7.6% import share, 18.5% undernourishment in 2001) toward the lower right (13.91%, 3.0% in 2023) | Sorting Year descending |
| 4.5 | Event color | Edit Colors on `Event Year` | `Other year` = `#1B7A6B`. `Event year` = `#E8A33D` | Three years in gold | Coloring by year continuously, which makes a rainbow |
| 4.6 | Labels | Same dual-axis recipe as V1, using `Label Year Trade` on the circle mark | Labels at 2008, 2015, 2019, 2022, 2023. 2000 will not appear, because undernourishment is null | 2005 is not in this label field. That is intentional |
| 4.7 | Axes | Edit Axis | X: `Food import share of merchandise imports (%)`, Automatic range. Y: `Prevalence of undernourishment (% of population)`, Automatic, include 0 only if 0 is inside the data. It is not. Do not force the axis to start at 0 if that flattens a 3-to-18 series you need to read; do not cut off the 18.5 point either. Use Automatic | Both ends of the path visible | A dual axis of import share and undernourishment on one time chart. This sheet is a scatter, not a dual-axis time chart |
| 4.8 | Annotations | Annotate > Point on the 2008, 2019, and 2022 marks | The three event sentences in `dashboard-text.md` | 2008 is the steep step | Writing “because of the rice crisis” or “because of RA 11203” |
| 4.9 | Title, tooltip, grid | Same rules as V1 | Text from the V2 block | Tooltip includes “WDI has no supplier-level data” | A tooltip that names an exporter |
| 4.10 | Check the ends | Hover 2001 and 2023 | 2001 near 7.65% import share and 18.5% undernourishment. 2023 at 13.91% and 3.0% | A point at 14.2. There is no 14.2 in this series. The high is 13.92 in 2022 |

## 5. V3 — trade paths, peers muted

**What.** Three panes over year: import share, export share, net trade. Singapore and the Philippines are thick and in their colors. The four peers are thin and in their palette, at lower opacity if the opacity control is available.

**Why.** The professor asked for paths over time and for Philippine food imports. A line against year is the right chart for a rate over time. Net trade answers whether the merchandise food share is a net import position. Supply-chain audience first, policy second. RQ1.

**What is wrong now.** EDA 1 and “Food Import and Export Dependence” are already lines of import and export shares. They do not show net trade. Their titles say dependence or ASEAN. Keep EDA 1 as the preliminary export. Modify the Food Import sheet into V3.

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 5.1 | Duplicate, then modify the copy | Duplicate `Food Import and Export Dependence by Country, 2000–2023` | Name `V3 Trade paths` | The existing lines | Editing EDA 1, which you still need for `eda-1.png` |
| 5.2 | Aggregation and path | Analysis > Aggregate Measures off. `Year` on Columns, discrete or continuous green, ascending. `Country Name` on Color and Detail. `Line_Emphasis` on Size | One line per country | A dot per year with no connection |
| 5.3 | Three measures | Rows: `Food Imports Pct`, then `Food Exports Pct`, then `Food Net Trade Pct` | Three stacked panes | Measure Values in one pane, which forces one axis across three different stories. Import and export can share a 0–30 axis. Net trade is negative and needs its own pane, which a separate row pill gives you |
| 5.4 | Colors | Edit Colors | The six hex codes | Viet Nam in `#9B8CA6` | Gray peers that cannot be told apart in a grayscale print. The palette is already muted. Do not replace it with one gray |
| 5.5 | Opacity | Color > Opacity, if the control exists, edit by country is not one slider | Leave opacity at 100 for Singapore and the Philippines. If you cannot set opacity per country, rely on `Line_Emphasis` (2.5 vs 0.5) | Thick gold and green lines | Opacity on the whole sheet, which fades the Philippines too |
| 5.6 | Zero line on the net pane | Format the net-trade axis | Include 0. Title `Net trade (export share minus import share), percentage points` | Philippines below 0 in 2023, about −5.49 | A net-trade axis that starts at −20 and hides the sign |
| 5.7 | Labels | `Label Year Trade` on Label, show only the Philippines and Singapore if the label dialog lets you limit by the line-weight field. Otherwise label only 2000 and 2023 | Ends readable | Every peer labeled at six years |
| 5.8 | Titles | Sheet title from dashboard-text V3. Pane headers via right-click > Edit Axis title | Import share of merchandise imports (%). Export share of merchandise exports (%). Net trade | No “dependence” | The word volume |
| 5.9 | Include filter | `Include Country` on Filters, Show = keep | With `All six`, six lines. With `Singapore and Philippines only`, two lines | A filter that also deletes 2000 |
| 5.10 | Check Viet Nam | Hover 2000 and 2023 on the export pane | About 25.31 and 9.36 | A caption that says the drop is due to industrialization |

## 6. V4 — Singapore against the Philippines, start and end

**What.** Seven small dumbbells. Each has its own axis. A line joins the start year to the end year for each country.

**Why.** The drill-down the professor asked for. Putting GDP in dollars on the same axis as a percent would hide the Philippines. Log GDP is its own panel, and the dollar amounts live in the caption. Undernourishment uses 2001 and 2023. Production uses 2000 and 2022. Policy and supply-chain both use this block. RQ1 and RQ3.

**What is wrong now.** Nothing in the workbook compares two years this way. Build new sheets. Do not convert EDA 4’s summary table into this.

Build one sheet fully. Then duplicate it and swap the two measure fields.

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 6.1 | New sheet | Worksheet > New Worksheet | `V4 Import share` | Empty | |
| 6.2 | Filter | `Country Name` | Singapore and Philippines | Two rows | Adding the peers “for context” on a dumbbell that then needs a third encoding |
| 6.3 | Aggregation | Analysis > Aggregate Measures | On, for this sheet only | Each start field collapses to the one non-null year | Off, which draws every null year |
| 6.4 | Combined axis | Drag `Import Start` to Columns. Drag `Import End` onto the same axis until the double-ruler cue appears | Two measures, one axis. `Measure Names` appears | Two separate axes | 
| 6.5 | Line | Marks: Line. Drag `Measure Names` to Path. Drag `Country Name` to Color and to Rows | Two short lines | A line that connects Singapore to the Philippines. If that happens, `Country Name` is on Path. Take it off Path |
| 6.6 | End dots | Duplicate the combined axis, Dual Axis, Synchronize. Second mark: Circle. Label: `Measure Names` or the value | A dot at each end with the value | Unsynchronized axes |
| 6.7 | Color and text | Philippines `#1B7A6B`, Singapore `#E8A33D`. Labels `#333333`, 9 pt | You can read 7.02 and 13.91 on the Philippines | Swapped colors |
| 6.8 | Axis | Edit Axis, title `Food import share of merchandise imports (%)`. Range Automatic. Include both 3 and 14 | Singapore’s 3.24-to-4.03 move is short and still visible | Starting the axis at 0 is acceptable here because both countries share the axis and the comparison is the gap. Do not start it at 6, which would erase Singapore’s level |
| 6.9 | Title | `Food import share of merchandise imports, 2000 and 2023` | 14 pt bold left | |
| 6.10 | Repeat | Duplicate the sheet | Swap in Export, Net, Land, Under, Prod, Log GDP using the field pairs in section 1 | Six more sheets, names `V4 Export share`, `V4 Net trade`, `V4 Land`, `V4 Undernourishment`, `V4 Production`, `V4 Log GDP` | Using 2023 for production. The end field is `Prod End`, year 2022. The title must say 2022 |
| 6.11 | Undernourishment check | Open `V4 Undernourishment` | Only the Philippines has a dumbbell, 18.5 to 3.0 | A Singapore mark. If you see one, the start formula is wrong |
| 6.12 | Log GDP check | Open `V4 Log GDP` | Two dumbbells, both moving right | A raw-dollar dumbbell. Do not put `GDP Per Capita USD` on this axis |
| 6.13 | Grid | Format > Lines | No vertical gridlines. Horizontal `#E0E0E0` | | |

## 7. V5 — undernourishment lines

**What.** A line per reporting economy from 2001 to 2023, plus a note that Singapore is absent, plus a line at 2.5.

**Why.** The professor asked for undernourishment with the six economies, and for the path over time. Boxes in EDA 2 stay in the paper as EDA. They cannot show that the Philippines crossed from near the top of the five to near the floor. Policy audience. RQ2.

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 7.1 | New sheet | `V5 Undernourishment lines` | WDI source | | Replacing EDA 2 |
| 7.2 | Filter | `Country Name` kept to the five reporting names, or filter `Undernourishment Pct` to non-null | Five countries. Singapore has no line | A filter that removes Malaysia because 2.5 looks like a floor |
| 7.3 | Shelves | Columns `Year`. Rows `Undernourishment Pct`. Color `Country Name`. Detail `Country Name`. Path `Year`. Size `Line_Emphasis` | Mark: Line. Aggregate Measures off | Five lines from 2001 to 2023 | Year 2000 included as a gap that breaks the line. Exclude 2000 with a filter `Year` >= 2001 |
| 7.4 | Colors | Same hex list | Philippines thick green. Malaysia steel blue, flat | | |
| 7.5 | Reference line | Value 2.5 on rows | Label from dashboard-text | Malaysia lies on or just above it (2.5 to 3.8) | Calling the line “Singapore’s value” |
| 7.6 | Annotation | Area annotation | `Singapore: not reported.` | | |
| 7.7 | Labels | `Label Year Under` on Label, most labels limited to the Philippines if the dialog allows “min/max” or selected marks. Otherwise label 2001 and 2023 only | Philippines 18.5 and 3.0 readable | 23 labels per country |
| 7.8 | Axis | Y title `Prevalence of undernourishment (% of population)`. Range automatic from 0 to 21 so 19.5 fits. X title `Year` | Indonesia’s 2023 point is the highest of the five, at 6.3 | A truncated axis that starts at 5 and exaggerates Malaysia |
| 7.9 | Title and tooltip | dashboard-text V5 | The title says five reporting economies | “Lowest in ASEAN” |

## 8. V6 — Philippine correlations

**What.** Four rows: r, rho, and n. No p-values.

**Why.** The rubric wants correlation separated from causation, and n with every r. A heatmap from a different software would not match `correlations.csv`. The supply-chain and policy readers both need the n = 22 on the production row. RQ2.

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 8.1 | New sheet on the correlations source | Name `V6 PH correlations` | | | Using Show Trend Line on V2 and reading R-squared off the tooltip |
| 8.2 | Filter | `scope` = `Philippines` | Four data rows. The log-GDP row and the three undernourishment rows | Six rows if the filter is missed. The country rows are a different sheet (V1b) |
| 8.3 | Layout | Rows: `y`. Text: `pearson_r`, `spearman_rho`, `n` | Headers renamed in the alias or axis title to the phrases in dashboard-text | `Food_Production_Index` left as a code in the title. Alias that header to `Food production index` |
| 8.4 | Format | r `0.000`, n integer | Production row n = 22, r = −0.793 | A fifth column |
| 8.5 | Color | Do not color by the sign alone | Add a text note in the caption | A red-green diverging map as the only encoding |
| 8.6 | Title | dashboard-text V6 | 14 pt | “Proves” |

## 9. KPI cards

These are sheets, not text boxes, so the number is a real aggregation you can see.

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 9.1 | Policy KPI 1 | New sheet. Filter Country = Philippines, Year = 2001 and 2023. Rows: Year. Text: `Undernourishment Pct`. Title from dashboard-text | 18.5 and 3.0 | A bar chart |
| 9.2 | Policy KPI 2 | Text object, not a calculation of a ratio inside Tableau, if a ratio LOD is more than you want tonight | Type `22.71×` and the two dollar amounts from dashboard-text | The typed number matches `sg_ph_2023_ratios.csv` | Typing 22.7 from memory as 20 |
| 9.3 | Policy KPI 3 | Text object | `Singapore undernourishment: not reported` | | A calculated 2.5 |
| 9.4 | Supply KPI 1 | Sheet. Philippines. Year 2000 and 2023. Text `Food Imports Pct` | 7.02 and 13.91 | 14.2 |
| 9.5 | Supply KPI 2 | Sheet. Philippines. Year 2023. Text `Food Net Trade Pct` | −5.49 | A positive number. Exports are smaller than imports |
| 9.6 | Supply KPI 3 | Text object | `+3.47 points into 2008` | | Calling 2008 a demonstrated cause |

Hide each KPI sheet’s axis and title chrome if the sheet title is the sentence. Format > Borders > none. **[UNVERIFIED UI]**

## 10. Two dashboards

Fixed size. Dashboard pane > Size > Fixed size > Custom. **[UNVERIFIED UI]**

Both: width `1366` px, height `1200` px. Background white. Outer border none. Padding inside containers `8` px. Phone layout: do not add one. The audience note says laptop and projector.

Object order is the reading order. Most important takeaway at the top left.

### Policy dashboard

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 10.1 | New dashboard | Dashboard > New Dashboard | Name `Policy` | | |
| 10.2 | Title | Drag a Text object to the top | Policy title and subtitle from dashboard-text. 14 pt bold | | |
| 10.3 | Top row | Horizontal container | Policy KPI 1, KPI 2, KPI 3, left to right | The −15.5 point story first | KPI 2 in a font smaller than 14 |
| 10.4 | Middle | Vertical container, left: `V5 Undernourishment lines`. Right of it, or under it if the width clips labels: `V1 Income path` with `V1b` beside V1 | V5 and V1 are the first charts | V6 above V5 |
| 10.5 | Bottom | Horizontal container of the seven V4 sheets, equal widths | Start-end comparisons | A scrollbar inside a sheet. If labels clip, shorten the sheet title to the indicator name and keep the years in the axis title |
| 10.6 | Footer | Text object | The shared footer | Last updated 07/13/2026 and CC BY-4.0 | A footer with no license |
| 10.7 | Parameter | Analysis or the parameter menu > Show Parameter | `Countries shown`, floating or in the top right | One control | A country filter that lists all six and also the parameter, which is two controls for one idea |
| 10.8 | Apply the parameter | On V1, V3, V5: the `Include Country` filter is already on the sheet. Set it to apply to this dashboard only if you used a dashboard filter instead. Prefer the sheet filter so V2 and V6, which are Philippines-only, are not cleared | Switching to Singapore and Philippines removes Indonesia, Malaysia, Thailand, and Viet Nam from V1, V3, and V5 | The parameter doing nothing because `Include Country` is not on Filters |
| 10.9 | Navigation | Dashboard > Actions > Add Action > Go to Sheet, or a navigation button **[UNVERIFIED UI]** | Button text `Supply-chain view`. Target dashboard `Supply chain` | A button | A filter action that filters the other dashboard to one accidental mark |

### Supply-chain dashboard

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 10.10 | New dashboard | Name `Supply chain` | 1366 × 1200 | | |
| 10.11 | Title | Text | Supply-chain title, including the sentence `WDI has no supplier-level data` | That sentence is visible without a hover | Hiding it in a tooltip only |
| 10.12 | Top | Supply KPI 1, 2, 3 | 13.91, −5.49, +3.47 | | |
| 10.13 | Middle | `V3 Trade paths` full width, then `V2 PH import path` | Import path is the second chart, not buried | V1 on this dashboard. Income is the policy story |
| 10.14 | Bottom | The V4 import, export, and net sheets only, plus V6 | The trade comparison and the n table | All seven dumbbells, which pushes the supplier warning below the fold |
| 10.15 | Footer | Same World Bank footer | | |
| 10.16 | Button | `Policy view` back to `Policy` | | |
| 10.17 | Same parameter | `Countries shown` | On this dashboard, V3 responds. V2 stays Philippines-only | The parameter adding Indonesia to V2 |

## 11. Drill-down test

| # | Action | UI path | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 11.1 | Set the parameter | `Countries shown` = `All six` | V5 shows five lines. V3 shows six. V1 shows five | Singapore appearing on V1 |
| 11.2 | Switch | `Singapore and Philippines only` | V3 shows two lines. V5 shows one line (Philippines). V1 shows one line (Philippines). V4 unchanged, it was already those two | Viet Nam remaining because the formula used `Vietnam` |
| 11.3 | Switch back | `All six` | The four peers return | A filter action that stayed on one country |

## 12. Accessibility

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 12.1 | Color blindness | Format or a color-blindness simulator if Tableau exposes one. If the menu is absent, export a PNG and check that thick versus thin still separates Singapore and the Philippines when the gold and green are hard to tell apart | Line weight plus direct labels | You can name the Philippines with the color removed | Color as the only encoding |
| 12.2 | Font floor | Format > Font | Titles 14. Axis and labels at least 9. Nothing at 7 | | |
| 12.3 | Contrast | Label color `#333333` on white | | Gray `#B5A58A` Thailand text on white is for the line, not for a sentence. Sentences stay `#333333` |
| 12.4 | Overlap | Resize V1 labels | At most the six label years | 23 year labels |

## 13. Publish

You publish. This guide does not open Tableau Public.

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 13.1 | Sign in | Server > Tableau Public > Save to Tableau Public | Your account | A publish dialog | Publishing the original EDA file with Sheet 8 still empty and named Sheet 8 |
| 13.2 | Sheets to include | The publish dialog’s sheet list, if it offers one | Include `Policy` and `Supply chain` and the V sheets. Exclude Sheet 3, Sheet 9, EDA 4, and the duplicate Distribution sheet if the dialog lets you hide them. If it publishes every sheet, hide the unused sheets first: right-click tab > Hide | The public workbook opens on `Policy` | A public workbook whose first tab is Sheet 9 |
| 13.3 | Name and text | Workbook name and description | The block at the bottom of `dashboard-text.md` | | Inventing a URL in the README |
| 13.4 | Tabs | Show sheets as tabs | On, so the two dashboards are reachable | | |
| 13.5 | Check | A private browser window, then a second device | Filters, the parameter, and both buttons work | | Testing only on the machine that is already signed in |
| 13.6 | Record the URL | Paste into `README.md` where it says `[YOU: paste Tableau Public URL]` | | | |

## 14. Export the paper’s figures

The TeX file asks for `eda-1.png`, `eda-2.png`, and `eda-3.png` beside `sigconf-revised.tex`. Those three file names are not in the project folder. The long PNG names that are in the folder are an earlier export. After the title and axis fixes, export again under the names the TeX uses.

| # | Action | UI path **[UNVERIFIED UI]** | Value | What you should see | Pitfall |
|---|---|---|---|---|---|
| 14.1 | EDA 1 | Open the KEEP sheet `EDA 1…`. Fix the title to `Food import and export shares, six ASEAN economies studied, 2000–2023`. Then Worksheet > Export > Image | Save as `eda-1.png` in the project folder, next to `sigconf-revised.tex` | A wide line chart, axis text readable at 100% zoom | Exporting the old long-named PNG |
| 14.2 | EDA 2 | Title `Undernourishment and agricultural value added, six ASEAN economies studied`. Export | `eda-2.png` | Singapore has no undernourishment box | A title that still says the box is a measured 2.5 |
| 14.3 | EDA 3 | Axis already fixed in step 0.4. Title `Log GDP per capita (current US$) and undernourishment, five reporting economies`. Remove trend lines if they are still on: Analysis > Trend Lines > Show Trend Lines, unchecked | `eda-3.png` | No Constant 2015. No trend line required for the preliminary figure. If you leave the trend lines, the caption in the TeX no longer says they prove anything | Re-exporting before the axis edit |
| 14.4 | Final visuals for the slides | Dashboard > Export Image, or Worksheet > Export > Image, for V1, V2, V3, V5 | `v1-income-path.png`, `v2-ph-import-path.png`, `v3-trade-paths.png`, `v5-undernourishment-lines.png` in `presentation/` | Fallback images if the live link fails | A screenshot that includes the Tableau toolbar |

Alt text, stored with the figure when the export dialog asks, otherwise in the slide notes:

- eda-1: Line chart of food import and export value shares for six economies, 2000 to 2023.
- eda-2: Distributions of undernourishment and agricultural value added. Singapore has no undernourishment distribution.
- eda-3: Scatter of log current-US$ GDP per capita against undernourishment for five reporting economies.
- V1: Five paths of log GDP and undernourishment. Malaysia does not slope down. Singapore is not plotted.
- V2: One Philippine path from high undernourishment and a lower import share toward 3.0% and a 13.91% import share.
- V3: Import share, export share, and net trade over year, Philippines and Singapore emphasized.
- V5: Five undernourishment lines, 2001 to 2023, with a 2.5 reference line.

## 15. Order of work tonight

1. Steps 0 and 1.
2. Fix and export the three EDA pngs (section 14) so the paper compiles.
3. V1, V5, V3, V2, then V4, then the two small tables.
4. The two dashboards.
5. The drill-down test.
6. Publish, then paste the URL yourself.
