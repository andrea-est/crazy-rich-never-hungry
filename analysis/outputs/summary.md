# Statistics summary

Computed by `analysis/compute_stats.py` from `data/clean/wdi_singapore_ph_2000_2023.csv`.
Standard deviation is the sample standard deviation (ddof=1).
Peers are Indonesia, Malaysia, Thailand, and Viet Nam, pooled.
No p-values are reported.

## Panel
- Rows: 144
- Countries: ['IDN', 'MYS', 'PHL', 'SGP', 'THA', 'VNM']
- Years: 2000–2023

## Philippines food import share of merchandise imports
- 2000: 7.02%
- Low: 6.47% in 2003
- 2020: 13.79%
- High: 13.92% in 2022
- 2023: 13.91%
- Largest year-over-year rise: 3.47 percentage points into 2008

## 2023 GDP per capita, current US$
- Singapore: 86382.59
- Philippines: 3804.08
- Ratio: 22.71

## Correlations (see correlations.csv for the full set)
- five reporting economies, pooled: Log_GDP_Per_Capita vs Undernourishment_Pct: r = -0.848, rho = -0.848, n = 115
- Philippines: Log_GDP_Per_Capita vs Undernourishment_Pct: r = -0.866, rho = -0.998, n = 23
- Indonesia: Log_GDP_Per_Capita vs Undernourishment_Pct: r = -0.918, rho = -0.902, n = 23
- Malaysia: Log_GDP_Per_Capita vs Undernourishment_Pct: r = 0.109, rho = -0.099, n = 23
- Thailand: Log_GDP_Per_Capita vs Undernourishment_Pct: r = -0.958, rho = -0.950, n = 23
- Viet Nam: Log_GDP_Per_Capita vs Undernourishment_Pct: r = -0.993, rho = -1.000, n = 23
- Philippines: Undernourishment_Pct vs Food_Imports_Pct: r = -0.843, rho = -0.895, n = 23
- Philippines: Undernourishment_Pct vs Food_Production_Index: r = -0.793, rho = -0.913, n = 22
- Philippines: Undernourishment_Pct vs Agricultural_Land_Pct: r = -0.842, rho = -0.995, n = 23
- Philippines: Undernourishment_Pct vs Log_GDP_Per_Capita: r = -0.866, rho = -0.998, n = 23

Singapore undernourishment is not reported in this file (24 nulls). It is not entered as 2.5.
Event years 2008, 2019, and 2022 are context windows in ph_import_event_windows.csv. They are not causes.
