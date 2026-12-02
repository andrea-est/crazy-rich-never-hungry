"""Compare each raw WDI download with the clean panel.

Raw files are wide DataBank exports. Footer rows are dropped.
The placeholder '..' is treated as null. Nothing is overwritten.
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "clean" / "wdi_singapore_ph_2000_2023.csv"
OUT_DIR = ROOT / "analysis" / "outputs"

SERIES = {
    "TM.VAL.FOOD.ZS.UN": "Food_Imports_Pct",
    "TX.VAL.FOOD.ZS.UN": "Food_Exports_Pct",
    "AG.LND.AGRI.ZS": "Agricultural_Land_Pct",
    "AG.PRD.FOOD.XD": "Food_Production_Index",
    "NV.AGR.TOTL.ZS": "Agriculture_Value_Added_Pct",
    "SN.ITK.DEFC.ZS": "Undernourishment_Pct",
    "NY.GDP.PCAP.CD": "GDP_Per_Capita_USD",
}

YEARS = list(range(2000, 2024))
# Clean values are rounded. Allow a small absolute gap.
ATOL = 1e-4


def read_raw(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df[df["Country Code"].notna() & (df["Country Code"].astype(str).str.strip() != "")]
    df = df[df["Country Code"].astype(str).str.len().between(2, 3)]
    df = df[df["Series Code"].isin(SERIES)]
    frames = []
    for year in YEARS:
        col = f"{year} [YR{year}]"
        if col not in df.columns:
            raise SystemExit(f"{path.name} is missing {col}")
        part = df[["Country Name", "Country Code", "Series Code", col]].copy()
        part["Year"] = year
        part = part.rename(columns={col: "raw_value"})
        frames.append(part)
    long = pd.concat(frames, ignore_index=True)
    raw = long["raw_value"].replace("..", np.nan)
    long["raw_value"] = pd.to_numeric(raw, errors="coerce")
    long["indicator"] = long["Series Code"].map(SERIES)
    return long


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    clean = pd.read_csv(CLEAN)
    raw_frames = [read_raw(path) for path in sorted(RAW_DIR.glob("raw_*.csv*"))]
    raw = pd.concat(raw_frames, ignore_index=True)

    mismatches = []
    for _, row in raw.iterrows():
        hit = clean[
            (clean["Country Code"] == row["Country Code"]) & (clean["Year"] == row["Year"])
        ]
        if hit.empty:
            mismatches.append(
                {
                    "Country Code": row["Country Code"],
                    "Year": int(row["Year"]),
                    "indicator": row["indicator"],
                    "raw": row["raw_value"],
                    "clean": np.nan,
                    "issue": "country-year missing from clean",
                }
            )
            continue
        clean_val = hit.iloc[0][row["indicator"]]
        raw_val = row["raw_value"]
        both_null = pd.isna(raw_val) and pd.isna(clean_val)
        if both_null:
            continue
        if pd.isna(raw_val) != pd.isna(clean_val) or (
            pd.notna(raw_val) and abs(float(raw_val) - float(clean_val)) > ATOL
        ):
            mismatches.append(
                {
                    "Country Code": row["Country Code"],
                    "Year": int(row["Year"]),
                    "indicator": row["indicator"],
                    "raw": raw_val,
                    "clean": clean_val,
                    "abs_diff": None if pd.isna(raw_val) or pd.isna(clean_val) else abs(float(raw_val) - float(clean_val)),
                    "issue": "value mismatch",
                }
            )

    mismatch_df = pd.DataFrame(mismatches)
    mismatch_path = OUT_DIR / "raw_clean_mismatches.csv"
    mismatch_df.to_csv(mismatch_path, index=False)

    indicators = list(SERIES.values())
    cells = clean[indicators]
    null_mask = cells.isna()
    lines = [
        f"Clean file: `{CLEAN.relative_to(ROOT).as_posix()}`",
        f"Raw files: {len(list(RAW_DIR.glob('raw_*.csv*')))}",
        f"Raw country-year-indicator cells compared: {len(raw)}",
        f"Mismatches (absolute tolerance {ATOL}): {len(mismatch_df)}",
        f"Null indicator cells: {int(null_mask.sum().sum())} of {cells.size}",
        "",
        "Nulls by indicator:",
    ]
    for name in indicators:
        lines.append(f"- {name}: {int(null_mask[name].sum())}")

    sg = clean["Country Code"] == "SGP"
    y2000 = clean["Year"] == 2000
    y2023 = clean["Year"] == 2023
    lines.extend(
        [
            "",
            "Null breakdown:",
            f"- Singapore Undernourishment_Pct: {int(clean.loc[sg, 'Undernourishment_Pct'].isna().sum())}",
            f"- Undernourishment_Pct in 2000, not Singapore: {int(clean.loc[y2000 & ~sg, 'Undernourishment_Pct'].isna().sum())}",
            f"- Food_Production_Index in 2023: {int(clean.loc[y2023, 'Food_Production_Index'].isna().sum())}",
        ]
    )
    if len(mismatch_df):
        lines.append("")
        lines.append("First mismatches:")
        lines.append(mismatch_df.head(30).to_string(index=False))
    else:
        lines.append("")
        lines.append("No mismatches.")

    report = OUT_DIR / "reconciliation.md"
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
