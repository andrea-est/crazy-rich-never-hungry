"""Check derived columns on the clean WDI panel.

Does not overwrite data/clean/wdi_singapore_ph_2000_2023.csv.
If Food_Net_Trade_Pct or Log_GDP_Per_Capita is missing, or either
formula disagrees with the stored values, write
data/clean/wdi_singapore_ph_2000_2023_14col.csv.
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "clean" / "wdi_singapore_ph_2000_2023.csv"
OUT = ROOT / "data" / "clean" / "wdi_singapore_ph_2000_2023_14col.csv"
REPORT = ROOT / "analysis" / "outputs" / "derive_fields.md"

ATOL = 1e-6


def main() -> None:
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(SRC)
    lines = [f"Source: `{SRC.relative_to(ROOT).as_posix()}`", f"Rows: {len(df)}", f"Columns ({len(df.columns)}): {list(df.columns)}", ""]

    expected_net = df["Food_Exports_Pct"] - df["Food_Imports_Pct"]
    expected_log = np.log(df["GDP_Per_Capita_USD"])

    need_file = False
    if "Food_Net_Trade_Pct" not in df.columns:
        lines.append("Food_Net_Trade_Pct is missing.")
        df["Food_Net_Trade_Pct"] = expected_net
        need_file = True
    else:
        diff = (df["Food_Net_Trade_Pct"] - expected_net).abs()
        lines.append(
            f"Food_Net_Trade_Pct vs Food_Exports_Pct - Food_Imports_Pct: "
            f"max abs diff {diff.max():.3e}, rows above {ATOL}: {int((diff > ATOL).sum())}"
        )
        if (diff > ATOL).any():
            df["Food_Net_Trade_Pct"] = expected_net
            need_file = True

    if "Log_GDP_Per_Capita" not in df.columns:
        lines.append("Log_GDP_Per_Capita is missing.")
        df["Log_GDP_Per_Capita"] = expected_log
        need_file = True
    else:
        diff = (df["Log_GDP_Per_Capita"] - expected_log).abs()
        lines.append(
            f"Log_GDP_Per_Capita vs ln(GDP_Per_Capita_USD): "
            f"max abs diff {diff.max():.3e}, rows above {ATOL}: {int((diff > ATOL).sum())}"
        )
        if (diff > ATOL).any():
            df["Log_GDP_Per_Capita"] = expected_log
            need_file = True

    if need_file:
        df.to_csv(OUT, index=False)
        lines.append(f"Wrote `{OUT.relative_to(ROOT).as_posix()}`. Original left untouched.")
    else:
        lines.append("Derived columns match the stated formulas. No new CSV written. Original left untouched.")

    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
