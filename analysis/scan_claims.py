"""Locate risky phrases in the proposal TeX. Does not edit the TeX."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT / "sigconf (2).tex"
OUT = ROOT / "report" / "claim-scan.md"

PATTERNS = [
    "14.2",
    "continuously",
    "proves",
    "demonstrat",
    "validat",
    "due to",
    "qualitative tariffs",
    "dependency",
    "reliance",
    "eda-",
]


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    text = TEX.read_text(encoding="utf-8")
    lines = text.splitlines()
    chunks = ["# Claim scan", "", f"File: `{TEX.name}`", "The original file was not edited by this scan.", ""]

    for pattern in PATTERNS:
        chunks.append(f"## {pattern}")
        hits = 0
        for i, line in enumerate(lines, start=1):
            if pattern.lower() in line.lower():
                hits += 1
                chunks.append(f"- Line {i}: {line.strip()[:240]}")
        if hits == 0:
            chunks.append("- No match.")
        chunks.append("")

    chunks.append("## ASEAN not already limited to the six economies")
    for i, line in enumerate(lines, start=1):
        if re.search(r"ASEAN", line) and not re.search(r"six ASEAN|6 ASEAN|four ASEAN", line):
            chunks.append(f"- Line {i}: {line.strip()[:240]}")
    chunks.append("")

    chunks.append("## Bibliography keys")
    keys = re.findall(r"\\bibitem\{([^}]+)\}", text)
    cited = set(re.findall(r"\\cite\{([^}]+)\}", text))
    cited_flat = set()
    for group in cited:
        for key in group.split(","):
            cited_flat.add(key.strip())
    for key in keys:
        status = "cited" if key in cited_flat else "NEVER CITED"
        chunks.append(f"- {key}: {status}")
    chunks.append("")
    chunks.append("## 14.2 note")
    chunks.append(
        "The only `14.2` in this file is the printed peer standard deviation for food export share in Table 2. "
        "It is not a Philippine import peak. The clean series peaks at 13.92% in 2022."
    )
    OUT.write_text("\n".join(chunks) + "\n", encoding="utf-8")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
