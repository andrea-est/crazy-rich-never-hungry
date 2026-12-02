"""Descriptive statistics for the six-economy WDI panel.

Sample standard deviation uses ddof=1.
ASEAN peers are Indonesia, Malaysia, Thailand, and Viet Nam pooled.
Correlations are Pearson r and Spearman rho with n. No p-values.
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "data" / "clean" / "wdi_singapore_ph_2000_2023.csv"
OUT = ROOT / "analysis" / "outputs"

PEERS = ["IDN", "MYS", "THA", "VNM"]
CORE = [
    "Food_Imports_Pct",
    "Food_Exports_Pct",
    "Agricultural_Land_Pct",
    "Agriculture_Value_Added_Pct",
    "Food_Production_Index",
    "Undernourishment_Pct",
    "GDP_Per_Capita_USD",
]
NAMES = {
    "SGP": "Singapore",
    "PHL": "Philippines",
    "IDN": "Indonesia",
    "MYS": "Malaysia",
    "THA": "Thailand",
    "VNM": "Viet Nam",
}

# Paper Table 2, as printed. Percents are already in percentage points.
PAPER_TABLE = [
    ("Food_Imports_Pct", "PHL", "mean", 10.2),
    ("Food_Imports_Pct", "PHL", "std", 2.5),
    ("Food_Imports_Pct", "SGP", "mean", 3.4),
    ("Food_Imports_Pct", "SGP", "std", 0.5),
    ("Food_Imports_Pct", "PEERS", "mean", 7.5),
    ("Food_Imports_Pct", "PEERS", "std", 2.1),
    ("Food_Imports_Pct", "PHL", "min", 6.5),
    ("Food_Imports_Pct", "PHL", "max", 13.9),
    ("Food_Exports_Pct", "PHL", "mean", 7.7),
    ("Food_Exports_Pct", "PHL", "std", 1.8),
    ("Food_Exports_Pct", "SGP", "mean", 2.4),
    ("Food_Exports_Pct", "SGP", "std", 0.6),
    ("Food_Exports_Pct", "PEERS", "mean", 14.2),
    ("Food_Exports_Pct", "PEERS", "std", 4.8),
    ("Food_Exports_Pct", "PHL", "min", 4.8),
    ("Food_Exports_Pct", "PHL", "max", 10.4),
    ("Agricultural_Land_Pct", "PHL", "mean", 40.6),
    ("Agricultural_Land_Pct", "PHL", "std", 1.9),
    ("Agricultural_Land_Pct", "SGP", "mean", 1.1),
    ("Agricultural_Land_Pct", "SGP", "std", 0.3),
    ("Agricultural_Land_Pct", "PEERS", "mean", 32.5),
    ("Agricultural_Land_Pct", "PEERS", "std", 8.4),
    ("Agricultural_Land_Pct", "PHL", "min", 37.3),
    ("Agricultural_Land_Pct", "PHL", "max", 42.7),
    ("Agriculture_Value_Added_Pct", "PHL", "mean", 12.2),
    ("Agriculture_Value_Added_Pct", "PHL", "std", 1.9),
    ("Agriculture_Value_Added_Pct", "SGP", "mean", 0.04),
    ("Agriculture_Value_Added_Pct", "SGP", "std", 0.02),
    ("Agriculture_Value_Added_Pct", "PEERS", "mean", 12.2),
    ("Agriculture_Value_Added_Pct", "PEERS", "std", 4.0),
    ("Agriculture_Value_Added_Pct", "PHL", "min", 8.8),
    ("Agriculture_Value_Added_Pct", "PHL", "max", 14.5),
    ("Food_Production_Index", "PHL", "mean", 91.5),
    ("Food_Production_Index", "PHL", "std", 10.6),
    ("Food_Production_Index", "SGP", "mean", 93.5),
    ("Food_Production_Index", "SGP", "std", 23.2),
    ("Food_Production_Index", "PEERS", "mean", 90.1),
    ("Food_Production_Index", "PEERS", "std", 15.2),
    ("Food_Production_Index", "PHL", "min", 70.0),
    ("Food_Production_Index", "PHL", "max", 102.0),
    ("Undernourishment_Pct", "PHL", "mean", 12.4),
    ("Undernourishment_Pct", "PHL", "std", 5.4),
    ("Undernourishment_Pct", "PEERS", "mean", 8.7),
    ("Undernourishment_Pct", "PEERS", "std", 5.0),
    ("Undernourishment_Pct", "PHL", "min", 3.0),
    ("Undernourishment_Pct", "PHL", "max", 18.5),
    ("GDP_Per_Capita_USD", "PHL", "mean", 2322),
    ("GDP_Per_Capita_USD", "PHL", "std", 949),
    ("GDP_Per_Capita_USD", "SGP", "mean", 50000),
    ("GDP_Per_Capita_USD", "SGP", "std", 20311),
    ("GDP_Per_Capita_USD", "PEERS", "mean", 4544),
    ("GDP_Per_Capita_USD", "PEERS", "std", 3115),
    ("GDP_Per_Capita_USD", "PHL", "min", 970),
    ("GDP_Per_Capita_USD", "PHL", "max", 3804),
]


def sample_std(series: pd.Series) -> float:
    return float(series.std(ddof=1))


def corr_row(frame: pd.DataFrame, x: str, y: str, scope: str) -> dict:
    pair = frame[[x, y]].dropna()
    n = len(pair)
    if n < 3:
        return {"scope": scope, "x": x, "y": y, "n": n, "pearson_r": np.nan, "spearman_rho": np.nan}
    return {
        "scope": scope,
        "x": x,
        "y": y,
        "n": n,
        "pearson_r": float(pair[x].corr(pair[y], method="pearson")),
        "spearman_rho": float(pair[x].corr(pair[y], method="spearman")),
    }


def group_stats(series: pd.Series) -> dict:
    values = series.dropna()
    return {
        "n": int(values.shape[0]),
        "mean": float(values.mean()) if len(values) else np.nan,
        "std": sample_std(values) if len(values) > 1 else np.nan,
        "min": float(values.min()) if len(values) else np.nan,
        "max": float(values.max()) if len(values) else np.nan,
        "median": float(values.median()) if len(values) else np.nan,
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(CLEAN)
    df["Country"] = df["Country Code"].map(NAMES)

    # 1. Endpoints
    endpoint_rows = []
    for code, name in NAMES.items():
        sub = df[df["Country Code"] == code].set_index("Year")
        for indicator in CORE:
            start_year = 2001 if indicator == "Undernourishment_Pct" else 2000
            end_year = 2022 if indicator == "Food_Production_Index" else 2023
            start = sub.at[start_year, indicator] if start_year in sub.index else np.nan
            end = sub.at[end_year, indicator] if end_year in sub.index else np.nan
            change = end - start if pd.notna(start) and pd.notna(end) else np.nan
            ratio = end / start if pd.notna(start) and pd.notna(end) and start != 0 else np.nan
            endpoint_rows.append(
                {
                    "country": name,
                    "country_code": code,
                    "indicator": indicator,
                    "start_year": start_year,
                    "start": start,
                    "end_year": end_year,
                    "end": end,
                    "change": change,
                    "ratio_end_over_start": ratio,
                }
            )
    endpoints = pd.DataFrame(endpoint_rows)
    endpoints.to_csv(OUT / "endpoints.csv", index=False)

    # 2. Undernourishment ranks, five reporting economies
    under = df[df["Country Code"] != "SGP"][
        ["Country", "Country Code", "Year", "Undernourishment_Pct"]
    ].dropna()
    rank_rows = []
    for year in (2001, 2023):
        year_df = under[under["Year"] == year].copy()
        year_df["rank_high_is_1"] = year_df["Undernourishment_Pct"].rank(ascending=False, method="min")
        for _, row in year_df.iterrows():
            rank_rows.append(
                {
                    "year": year,
                    "country": row["Country"],
                    "Undernourishment_Pct": row["Undernourishment_Pct"],
                    "rank_highest_prevalence_1": int(row["rank_high_is_1"]),
                    "points_above_2_5": row["Undernourishment_Pct"] - 2.5,
                }
            )
    ranks = pd.DataFrame(rank_rows)
    wide = under.pivot(index="Country Code", columns="Year", values="Undernourishment_Pct")
    change = (wide[2023] - wide[2001]).rename("change_2001_to_2023")
    ranks = ranks.merge(
        change.reset_index().assign(country=lambda x: x["Country Code"].map(NAMES)),
        on="country",
        how="left",
    )
    ranks.to_csv(OUT / "undernourishment_ranks.csv", index=False)

    floor = (
        under.groupby("Country")["Undernourishment_Pct"]
        .agg(n="count", min="min", max="max", median="median")
        .reset_index()
    )
    floor.to_csv(OUT / "undernourishment_range.csv", index=False)

    # 3. Correlations
    corr_rows = []
    reporters = df[df["Country Code"] != "SGP"]
    corr_rows.append(
        corr_row(reporters, "Log_GDP_Per_Capita", "Undernourishment_Pct", "five reporting economies, pooled")
    )
    for code, name in NAMES.items():
        if code == "SGP":
            continue
        corr_rows.append(
            corr_row(df[df["Country Code"] == code], "Log_GDP_Per_Capita", "Undernourishment_Pct", name)
        )
    ph = df[df["Country Code"] == "PHL"]
    for other in [
        "Food_Imports_Pct",
        "Food_Production_Index",
        "Agricultural_Land_Pct",
        "Log_GDP_Per_Capita",
    ]:
        corr_rows.append(corr_row(ph, "Undernourishment_Pct", other, "Philippines"))
    corrs = pd.DataFrame(corr_rows)
    corrs.to_csv(OUT / "correlations.csv", index=False)

    # 4. Philippine import volatility
    ph_imp = ph.sort_values("Year")[["Year", "Food_Imports_Pct"]].copy()
    ph_imp["yoy_change_pp"] = ph_imp["Food_Imports_Pct"].diff()
    ph_imp.to_csv(OUT / "ph_import_yoy.csv", index=False)
    windows = ph_imp[ph_imp["Year"].isin([2007, 2008, 2009, 2018, 2019, 2020, 2021, 2022, 2023])]
    windows.to_csv(OUT / "ph_import_event_windows.csv", index=False)

    # 5. Singapore / Philippines ratios in 2023
    s2023 = df[(df["Country Code"] == "SGP") & (df["Year"] == 2023)].iloc[0]
    p2023 = df[(df["Country Code"] == "PHL") & (df["Year"] == 2023)].iloc[0]
    ratio_rows = []
    for indicator in CORE:
        s_val = s2023[indicator]
        p_val = p2023[indicator]
        ratio_rows.append(
            {
                "indicator": indicator,
                "year": 2023,
                "singapore": s_val,
                "philippines": p_val,
                "sg_over_ph": (s_val / p_val) if pd.notna(s_val) and pd.notna(p_val) and p_val != 0 else np.nan,
            }
        )
    ratios = pd.DataFrame(ratio_rows)
    ratios.to_csv(OUT / "sg_ph_2023_ratios.csv", index=False)

    # Summary statistics for Table 2
    summary_rows = []
    slices = {
        "PHL": df[df["Country Code"] == "PHL"],
        "SGP": df[df["Country Code"] == "SGP"],
        "PEERS": df[df["Country Code"].isin(PEERS)],
    }
    for indicator in CORE:
        for label, frame in slices.items():
            stats = group_stats(frame[indicator])
            summary_rows.append({"indicator": indicator, "group": label, **stats})
    summary = pd.DataFrame(summary_rows)
    summary.to_csv(OUT / "table2_recomputed.csv", index=False)

    lookup = {(r.indicator, r.group): r for r in summary.itertuples(index=False)}
    mismatch_lines = [
        "Paper Table 2 compared with recomputed values.",
        "A row is a mismatch when the printed number and the recomputed number differ by more than half of the last printed digit.",
        "Singapore undernourishment is not in this table comparison: the clean series is entirely null (n = 0). The paper prints `< 2.5% (n.r.)`.",
        "",
    ]
    any_mismatch = False
    for indicator, group, stat, printed in PAPER_TABLE:
        row = lookup[(indicator, group)]
        computed = getattr(row, stat)
        if indicator == "GDP_Per_Capita_USD":
            tolerance = 0.5
        elif indicator == "Agriculture_Value_Added_Pct" and group == "SGP":
            tolerance = 0.005
        else:
            tolerance = 0.05
        gap = abs(computed - printed)
        flag = "MISMATCH" if gap > tolerance else "match"
        if flag == "MISMATCH":
            any_mismatch = True
        mismatch_lines.append(
            f"- {flag}: {indicator} {group} {stat}: paper {printed}, recomputed {computed:.6f}, n={row.n}, gap {gap:.6f}"
        )
    if not any_mismatch:
        mismatch_lines.insert(4, "No mismatches beyond rounding tolerance.")
    (OUT / "table2_mismatches.md").write_text("\n".join(mismatch_lines) + "\n", encoding="utf-8")

    # Previously stated facts
    ph_imp_s = ph.set_index("Year")["Food_Imports_Pct"]
    sg_imp = df[df["Country Code"] == "SGP"].set_index("Year")["Food_Imports_Pct"]
    ph_under = ph.set_index("Year")["Undernourishment_Pct"]
    vn_exp = df[df["Country Code"] == "VNM"].set_index("Year")["Food_Exports_Pct"]
    my_under = df[df["Country Code"] == "MYS"]["Undernourishment_Pct"].dropna()
    ph_land = ph["Agricultural_Land_Pct"]
    sg_land = df[df["Country Code"] == "SGP"]["Agricultural_Land_Pct"]
    facts = [
        "# Recomputed checks against previously stated figures",
        "",
        f"- Philippines Food_Imports_Pct 2000: {ph_imp_s.loc[2000]:.6f} (stated 7.0)",
        f"- Philippines Food_Imports_Pct minimum: {ph_imp_s.min():.6f} in {int(ph_imp_s.idxmin())} (stated about 6.5 in 2003)",
        f"- Philippines Food_Imports_Pct 2020: {ph_imp_s.loc[2020]:.6f} (stated 13.79; no 14.2 peak)",
        f"- Philippines Food_Imports_Pct maximum: {ph_imp_s.max():.6f} in {int(ph_imp_s.idxmax())} (stated about 13.92 in 2022)",
        f"- Philippines Food_Imports_Pct 2023: {ph_imp_s.loc[2023]:.6f} (stated 13.91)",
        f"- Singapore Food_Imports_Pct min/max: {sg_imp.min():.6f} to {sg_imp.max():.6f} (stated about 2.2 to 4.1)",
        f"- Singapore Food_Imports_Pct 2023: {sg_imp.loc[2023]:.6f} (stated 4.0)",
        f"- GDP per capita 2023 Singapore: {s2023['GDP_Per_Capita_USD']:.6f} (stated about 86383)",
        f"- GDP per capita 2023 Philippines: {p2023['GDP_Per_Capita_USD']:.6f} (stated about 3804)",
        f"- GDP ratio 2023 SG/PH: {s2023['GDP_Per_Capita_USD'] / p2023['GDP_Per_Capita_USD']:.6f} (stated about 22.7)",
        f"- Philippines Undernourishment_Pct 2001: {ph_under.loc[2001]:.6f} (stated 18.5)",
        f"- Philippines Undernourishment_Pct 2023: {ph_under.loc[2023]:.6f} (stated 3.0)",
        f"- Philippines Undernourishment_Pct median: {ph_under.dropna().median():.6f} (stated 14.3)",
        f"- Viet Nam Food_Exports_Pct 2000: {vn_exp.loc[2000]:.6f} (stated 25.3)",
        f"- Viet Nam Food_Exports_Pct 2023: {vn_exp.loc[2023]:.6f} (stated 9.4)",
        f"- Malaysia Undernourishment_Pct min/max: {my_under.min():.6f} to {my_under.max():.6f} (stated 2.5 to 3.8)",
        f"- Philippines Agricultural_Land_Pct mean: {ph_land.mean():.6f} (stated 40.6)",
        f"- Philippines Agricultural_Land_Pct min/max: {ph_land.min():.6f} to {ph_land.max():.6f} (stated about 37.3 to 42.7)",
        f"- Singapore Agricultural_Land_Pct mean: {sg_land.mean():.6f} (stated about 1.1)",
        f"- Singapore Agricultural_Land_Pct min/max: {sg_land.min():.6f} to {sg_land.max():.6f} (stated about 0.9 to 1.8)",
        "",
        "Undernourishment values are 3-year averages, so adjacent years overlap. These correlations are descriptive.",
        "The panel is six economies. It is not ASEAN as a whole.",
    ]
    (OUT / "previously_computed_check.md").write_text("\n".join(facts) + "\n", encoding="utf-8")

    # Human summary
    ph_yoy = ph_imp.dropna(subset=["yoy_change_pp"])
    summary_md = [
        "# Statistics summary",
        "",
        "Computed by `analysis/compute_stats.py` from `data/clean/wdi_singapore_ph_2000_2023.csv`.",
        "Standard deviation is the sample standard deviation (ddof=1).",
        "Peers are Indonesia, Malaysia, Thailand, and Viet Nam, pooled.",
        "No p-values are reported.",
        "",
        "## Panel",
        f"- Rows: {len(df)}",
        f"- Countries: {sorted(df['Country Code'].unique())}",
        f"- Years: {int(df['Year'].min())}–{int(df['Year'].max())}",
        "",
        "## Philippines food import share of merchandise imports",
        f"- 2000: {ph_imp_s.loc[2000]:.2f}%",
        f"- Low: {ph_imp_s.min():.2f}% in {int(ph_imp_s.idxmin())}",
        f"- 2020: {ph_imp_s.loc[2020]:.2f}%",
        f"- High: {ph_imp_s.max():.2f}% in {int(ph_imp_s.idxmax())}",
        f"- 2023: {ph_imp_s.loc[2023]:.2f}%",
        f"- Largest year-over-year rise: {ph_yoy['yoy_change_pp'].max():.2f} percentage points into {int(ph_yoy.loc[ph_yoy['yoy_change_pp'].idxmax(), 'Year'])}",
        "",
        "## 2023 GDP per capita, current US$",
        f"- Singapore: {s2023['GDP_Per_Capita_USD']:.2f}",
        f"- Philippines: {p2023['GDP_Per_Capita_USD']:.2f}",
        f"- Ratio: {s2023['GDP_Per_Capita_USD'] / p2023['GDP_Per_Capita_USD']:.2f}",
        "",
        "## Correlations (see correlations.csv for the full set)",
    ]
    for _, row in corrs.iterrows():
        summary_md.append(
            f"- {row['scope']}: {row['x']} vs {row['y']}: r = {row['pearson_r']:.3f}, rho = {row['spearman_rho']:.3f}, n = {int(row['n'])}"
        )
    summary_md.extend(
        [
            "",
            "Singapore undernourishment is not reported in this file (24 nulls). It is not entered as 2.5.",
            "Event years 2008, 2019, and 2022 are context windows in ph_import_event_windows.csv. They are not causes.",
        ]
    )
    (OUT / "summary.md").write_text("\n".join(summary_md) + "\n", encoding="utf-8")
    print((OUT / "summary.md").read_text(encoding="utf-8"))
    print("--- table mismatches ---")
    print("\n".join(line for line in mismatch_lines if line.startswith("- MISMATCH") or line.startswith("No mismatches")))


if __name__ == "__main__":
    main()
