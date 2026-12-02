# Dashboard QA checklist

Check these on `tableau/Crazy-Rich-Never-Hungry-final.twb` before you publish. Menu names are **[UNVERIFIED UI]**. The expected numbers are from `analysis/outputs/`.

## Data

- [ ] The connection is `data/clean/wdi_singapore_ph_2000_2023.csv`, not the copy in `data/`.
- [ ] 144 rows. Six country names. The stored Viet Nam value is `Viet Nam`.
- [ ] No sheet still says Constant 2015.
- [ ] GDP axis text says current US$ or “natural log of current US$.”

## Sheets

- [ ] V1 has five lines, no Singapore mark, no trend line, no p-value.
- [ ] V1b shows Malaysia `0.109`, n `23`, and the pooled row `−0.848`, n `115`.
- [ ] V2 is Philippines only. 2023 reads about 13.91 and 3.0. There is no 14.2 point.
- [ ] V2 annotations call 2008, 2019, and 2022 context.
- [ ] V3 has three panes. Philippine net trade in 2023 is about −5.49.
- [ ] V3 tooltip does not name a supplier.
- [ ] V4 undernourishment shows only the Philippines, 18.5 to 3.0.
- [ ] V4 production end year is 2022, not 2023.
- [ ] V4 log GDP is not a raw-dollar axis.
- [ ] V5 starts at 2001, has a 2.5 reference line, and says Singapore is not reported.
- [ ] V6 has four Philippine rows, n = 22 on the production row, and no p-value.
- [ ] Sheet 9 is not on either dashboard.
- [ ] EDA 1, EDA 2, and EDA 3 still exist for the paper export.

## Words

- [ ] Titles say “six ASEAN economies studied” or “five reporting economies,” not “ASEAN” alone.
- [ ] The import axis says “food import share of merchandise imports.”
- [ ] The supply-chain dashboard shows “WDI has no supplier-level data” without a hover.
- [ ] Footer: World Bank WDI, 07/13/2026, CC BY-4.0.

## Design

- [ ] Colors: Singapore `#E8A33D`, Philippines `#1B7A6B`, Malaysia `#7A94B0`, Indonesia `#5C6B7A`, Viet Nam `#9B8CA6`, Thailand `#B5A58A`.
- [ ] Titles 14 pt Tableau Book bold, left, `#333333`. Axis text 9 pt.
- [ ] No vertical gridlines. Horizontal gridlines `#E0E0E0`.
- [ ] Singapore and the Philippines are thicker than the four peers, not only a different color.
- [ ] Both dashboards are 1366 × 1200.
- [ ] The parameter `Countries shown` changes V1, V3, and V5, and does not add countries to V2.

## Files

- [ ] `eda-1.png`, `eda-2.png`, `eda-3.png` sit next to `sigconf-revised.tex`.
- [ ] Fallback PNGs are in `presentation/`.
- [ ] The Tableau Public URL is pasted into `README.md` by you. It is not guessed.

## Publish

- [ ] Private window: both dashboards open.
- [ ] Second device: the parameter and the navigation button work.
- [ ] First visible sheet is `Policy`, not an empty sheet.
