"""Write sigconf-revised.tex. Does not modify sigconf (2).tex."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "sigconf (2).tex"
DEST = ROOT / "sigconf-revised.tex"
LOG = ROOT / "report" / "change-log.md"

REPLACEMENTS = [
    (
        "reporting negligible undernourishment",
        "with undernourishment left unreported in this WDI extract",
        "Abstract called a blank series negligible.",
    ),
    (
        "dedicating 40.6\\% of its land area to agriculture yet facing rising food import burdens (13.9\\% of merchandise imports in 2023)",
        "with a 2000--2023 mean agricultural land share of 40.6\\% of land area and a 2023 food import share of merchandise imports of 13.9\\%",
        "The 40.6% figure is a 24-year mean, not a 2023 value.",
    ),
    (
        "We evaluate trade expenditure dependencies",
        "We evaluate food import and export value shares of merchandise trade",
        "The indicator is a value share.",
    ),
    (
        "Our findings demonstrate that while physical land endowments do not guarantee nutritional stability, Singapore's urban resilience mechanisms---specifically import source diversification across 180+ regions and strategic buffer reserves---offer transferable policy frameworks under UN Sustainable Development Goals 2 (Zero Hunger) and 12 (Responsible Consumption and Production) to strengthen Philippine agrifood policy.",
        "Our findings are consistent with the view that physical land endowments do not guarantee nutritional stability. Singapore's urban resilience mechanisms---import source diversification across 180+ regions and strategic buffer reserves---are treated here as candidates for Philippine agrifood policy under SDG 2 (Zero Hunger, the primary goal), with SDG 12 as a supporting lens, rather than as a framework that transfers wholesale.",
        "Drop demonstrate/transferable. SDG 2 stays primary.",
    ),
    (
        "exemplifying high-density urban food access, subsidized dining infrastructure, and commercial import distribution in a land-scarce city-state \\cite{sfa2022}.",
        "a picture of dense urban food access in a city-state whose mean agricultural land share is about 1.1\\% of land area. This caption does not claim that meals are subsidized or that the system is socialized. The photograph credit is unresolved.",
        "Hawker caption claims were unsourced. The photo stays.",
    ),
    (
        "the lowest in ASEAN---because its massive commercial trade volume absorbs food purchases as a minor expenditure slice.",
        "the lowest food import share of merchandise imports among the six ASEAN economies studied. A large merchandise total can leave food as a small value slice; this panel does not measure re-exports, and that explanation is kept only as a candidate reading until the trade-review source is added.",
        "Scope the superlative. Keep the re-export idea as a candidate, not a cause.",
    ),
    (
        "the Philippines dedicates 40.6\\% of its land area to agriculture, yet food accounts for 13.9\\%",
        "the Philippines has a 2000--2023 mean agricultural land share of 40.6\\% of land area, yet food accounts for 13.9\\%",
        "Label 40.6% as a period mean.",
    ),
    (
        "Singapore's socialized food infrastructure anchors urban access despite a complete absence of domestic agricultural hinterlands. This study interrogates how wealth, trade diversification, and agricultural weight interact to shape food security across ASEAN.",
        "The hawker photograph is a picture of urban food access, not evidence of a subsidized or socialized system, and Singapore's mean agricultural land share is about 1.1\\% rather than a complete absence of agricultural land. This study asks how wealth, trade, and agricultural weight move together across the six ASEAN economies studied.",
        "Remove socialized/absence claims and the bare ASEAN scope.",
    ),
    (
        "despite possessing an agricultural land share 37 times larger than Singapore's (40.6\\% vs. 1.1\\% of total land area), its food import reliance has roughly doubled",
        "despite a mean agricultural land share about 37 times Singapore's (40.6\\% vs. 1.1\\% of land area, 2000--2023 means), its food import share of merchandise imports has roughly doubled",
        "Reliance was standing in for the value share. Means are labeled.",
    ),
    (
        "or vulnerable foreign import dependency",
        "or a higher food import share of merchandise imports",
        "Dependency was standing in for the value share.",
    ),
    (
        "\\textbf{RQ1 (Trade Dependency Trajectories):} In the broader ASEAN diagnostic baseline, how has the evolution of food import dependency (\\texttt{Food\\_Imports\\allowbreak\\_Pct}) and net trade positions evolved across Singapore, the Philippines, and regional ASEAN peers between 2000 and 2023?",
        "\\textbf{RQ1 (Trade paths):} Among the six ASEAN economies studied, how did the food import share of merchandise imports (\\texttt{Food\\_Imports\\allowbreak\\_Pct}) and the net trade position change for Singapore, the Philippines, and the four peer economies from 2000 to 2023?",
        "Remove the double evolved, the bare ASEAN scope, and dependency.",
    ),
    (
        "How does logarithmic GDP per capita (\\texttt{Log\\_GDP\\_Per\\allowbreak\\_Capita}) moderate food security, and which components of Singapore's urban import diversification model are transferable to the Philippines under UN SDGs 2 and 12?",
        "How does logarithmic GDP per capita (\\texttt{Log\\_GDP\\_Per\\allowbreak\\_Capita}) relate to undernourishment in the five economies that report it, and which parts of Singapore's import-diversification approach are candidates for the Philippines under SDG 2, with SDG 12 as a supporting lens?",
        "Moderate implied an interaction that is not tested. Transferable was too strong.",
    ),
    (
        "rising food import reliance or domestic agricultural productivity.",
        "the food import share of merchandise imports or the food production index.",
        "Objective 2 named the indicator as reliance.",
    ),
    (
        "\\item Evaluate which elements of Singapore's urban import diversification and buffer stockpiling framework are structurally transferable to the Philippine agricultural context.",
        "\\item Evaluate which elements of Singapore's urban import diversification and buffer stockpiling are candidates for the Philippine context, and which remain tied to Singapore's land and income position.\n    \\item Describe how log GDP per capita relates to undernourishment in each reporting economy. Report n with each correlation. Do not treat the association as an effect of income.",
        "Pair the GDP question with an objective. Soften transferable.",
    ),
    (
        "WDI's \\texttt{Food\\_Imports\\allowbreak\\_Pct} measures food expenditure as a percentage of total merchandise import value, not the physical volume percentage of total national food supply imported (which exceeds 90\\% for Singapore per SFA) \\cite{sfa2022,worldbank2024}. Fiscal import shares are explicitly not conflated with physical supply dependency.",
        "WDI's \\texttt{Food\\_Imports\\allowbreak\\_Pct} is the food value share of merchandise imports, not the physical share of the national food supply (above 90\\% for Singapore in the SFA sources already cited) \\cite{sfa2022,worldbank2024}. In the project metadata for \\texttt{TM.VAL.FOOD.ZS.UN} and \\texttt{TX.VAL.FOOD.ZS.UN}, food covers SITC Rev.\\ 3 sections 0 (food and live animals), 1 (beverages and tobacco), and 4 (animal and vegetable oils and fats), plus division 22 (oil seeds). The export share uses the same commodity list. A value share is not a volume and not a list of suppliers.",
        "Definition from sg_paradox_raw_meta.csv. Expenditure was looser than the metadata.",
    ),
    (
        "With less than 1.1\\% of its land area suitable for agriculture, Singapore operates entirely on the trade-management end of Clapp's continuum \\cite{sfa2022}.",
        "Singapore's agricultural land share averages 1.1\\% of land area over 2000--2023 (about 0.9\\% to 1.8\\%) \\cite{worldbank2024}. That figure is the WDI period mean, not an SFA measure of land suitability. On Clapp's continuum, Singapore sits at the trade-management end \\cite{clapp2017,sfa2022}.",
        "1.1% was attributed to SFA. It is the WDI mean.",
    ),
    (
        "qualitative tariffs replaced quantitative import quotas, accelerating food import volumes \\cite{irdf2025,pdp2023}. While lower import prices contributed to expanding food access and reducing undernourishment to 3.0\\% in 2023, smallholder farmers face compressed margins and agricultural trade deficits, highlighting the ongoing tension between consumer food affordability and domestic producer viability \\cite{irdf2025}.",
        "the statute replaced quantitative import restrictions with tariffs. The phrase ``qualitative tariffs'' is withdrawn. IRDF and the PDP are the sources already in the paper for vulnerability and for the reform \\cite{irdf2025,pdp2023}. The WDI series cannot show rice volumes or farm prices. Philippine undernourishment was 3.0\\% in 2023 \\cite{worldbank2024}. That level coincides with the years after 2019; this paper does not identify the law as the cause. The smallholder-margin account stays with IRDF, pending the statute and a PIDS evaluation in the literature folder.",
        "qualitative tariffs and the price-to-hunger cause were the risky sentences. The topic stays.",
    ),
    (
        "What is missing is a single, multi-decadal comparative analysis",
        "In the sources reviewed, what is missing is a single, multi-decadal comparative analysis",
        "The gap was a universal negative.",
    ),
    (
        "across ASEAN. This study addresses that empirical gap",
        "across the six ASEAN economies studied. This study addresses that gap in the sources reviewed",
        "Scope ASEAN and the gap.",
    ),
    (
        "This flag distinguishes genuine reporting lags from structural non-reporting: countries whose undernourishment prevalence falls below the FAO's approximate 2.5\\% reporting threshold are assigned \\texttt{FALSE}, preserving Singapore's complete 24-year missingness as positive empirical evidence of high food security rather than an artifact to be imputed away \\cite{fao2023sofi}.",
        "The flag is \\texttt{FALSE} wherever \\texttt{Undernourishment\\_Pct} is null and \\texttt{TRUE} otherwise. It does not separate a below-threshold case from an edge-of-series gap: Singapore is null in all 24 years, and the other five economies are null in 2000. A blank is not entered as 2.5. The WDI metadata says a printed 2.5 may mean prevalence below 2.5\\%; Singapore's cells are blank, not 2.5. The FAO reporting rule is cited only after that metadata page is confirmed in the SOFI file \\cite{fao2023sofi}.",
        "The flag marks every null FALSE. The text claimed it could tell the two gaps apart.",
    ),
    (
        "flagged via \\texttt{\\small Undernourishment\\_Reported = FALSE}. This is not a data-quality deficiency: it reflects the FAO and World Bank's own reporting convention, under which countries whose undernourishment prevalence falls below an approximate 2.5\\% threshold are not assigned a numeric estimate at all. Singapore's absence from this series is therefore direct empirical evidence for this study's central paradox, rather than a gap that undermines it.",
        "left as null and flagged \\texttt{FALSE} by the same rule as every other null. Singapore is described as not reported. The blank is consistent with a reporting floor only if the SOFI annex says so; until that page is marked in the local PDF, the blank is not treated as a measured prevalence.",
        "The null was being used as if it were a measured rate below 2.5%.",
    ),
    (
        "\\subsection{Univariate Summary Statistics (eda-4)}",
        "\\subsection{Univariate Summary Statistics}",
        "Remove the internal filename from the heading.",
    ),
    (
        "derived from \\texttt{eda-4.xlsx}.",
        "recomputed from the clean CSV with \\texttt{analysis/compute\\_stats.py}. The printed means and standard deviations match that script within ordinary rounding.",
        "Remove the internal workbook name.",
    ),
    (
        "(2000--2023, eda-4)",
        "(2000--2023)",
        "Remove the internal filename from the table caption.",
    ),
    (
        "\\textbf{ASEAN Peers Mean (Std)}",
        "\\textbf{Four peers, pooled, mean (std)}",
        "Peers are four economies, not ASEAN as a whole.",
    ),
    (
        "\\subsection{Multi-Line Trade Dependency Inspection (eda-1)}",
        "\\subsection{Multi-Line Trade Paths}",
        "Remove the internal filename. Dependency was the value share.",
    ),
    (
        "from 2000 to 2023 (\\texttt{eda-1.png}).",
        "from 2000 to 2023.",
        "Remove the internal filename.",
    ),
    (
        "confirming that its high commercial trade volume absorbs food purchases as a minor fiscal share \\cite{sfa2022}. Vietnam exhibited a structural export transition, dropping from 25.3\\% in 2000 to 9.4\\% in 2023 due to rapid macro-industrialization.",
        "which is consistent with food sitting as a small value slice of a large merchandise total. The re-export reading is not measured in this panel. Vietnam's food export share of merchandise exports fell from 25.3\\% in 2000 to 9.4\\% in 2023. The industrialization reading is kept as a candidate and is not stated as the cause until that source is in the literature folder.",
        "Keep both explanations, and take the cause out of the verb.",
    ),
    (
        "\\subsection{Box Plot Distributions: Agrarian Weight vs. Food Security (eda-2)}",
        "\\subsection{Box Plot Distributions: Agrarian Weight and Undernourishment}",
        "Remove the internal filename.",
    ),
    (
        "across all six countries (\\texttt{eda-2.png}).",
        "across all six countries.",
        "Remove the internal filename.",
    ),
    (
        "across ASEAN (2000--2023). Singapore's undernourishment box is absent by design due to structural non-reporting below 2.5\\% \\cite{fao2023sofi}.",
        "across the six ASEAN economies studied (2000--2023). Singapore has no box because the series is null, not because a 2.5 value was plotted \\cite{fao2023sofi}.",
        "Scope ASEAN. A blank is not a plotted 2.5.",
    ),
    (
        "The decline in Philippine undernourishment to 3.0\\% in 2023 demonstrates improved access, but rising import reliance underscores ongoing fiscal vulnerability \\cite{irdf2025}. Singapore's absence from the top panel verifies structural non-reporting below the 2.5\\% FAO threshold \\cite{fao2023sofi}.",
        "Philippine undernourishment was 3.0\\% in 2023, down from 18.5\\% in 2001. That is a lower prevalence of undernourishment as WDI defines it, not a demonstrated gain in access. The food import share of merchandise imports was higher in 2023 than in 2000. Singapore's absence means the series is not reported \\cite{worldbank2024,irdf2025}.",
        "demonstrates improved access was too strong.",
    ),
    (
        "\\subsection{Bivariate Regression and Income Coupling (eda-3)}",
        "\\subsection{Log income and undernourishment}",
        "Remove the internal filename. Regression was being treated as proof.",
    ),
    (
        "versus \\texttt{Undernourishment\\allowbreak\\_Pct} (\\texttt{eda-3.png}).",
        "versus \\texttt{Undernourishment\\allowbreak\\_Pct}.",
        "Remove the internal filename.",
    ),
    (
        "illustrating strong negative logarithmic income coupling.",
        "for the five reporting economies. Singapore is omitted because it is not reported. Malaysia does not follow the same slope.",
        "The pooled slope was hiding Malaysia.",
    ),
    (
        "The logarithmic linear regression proves that higher per capita wealth strongly correlates with reduced undernourishment across ASEAN, validating macroeconomic purchasing power as a critical moderator that enables buffer reserves and diversified trade contracts \\cite{clapp2017}.",
        "Among the five reporting economies pooled, log GDP per capita and undernourishment move together (Pearson $r = -0.848$, Spearman $\\rho = -0.848$, $n = 115$). The Philippines is similar ($r = -0.866$, $n = 23$). Malaysia is not ($r = 0.109$, $\\rho = -0.099$, $n = 23$). The association is consistent with an income gradient in four of the five series. It does not validate purchasing power as a moderator, and Clapp is not the source of the correlation \\cite{worldbank2024}.",
        "proves/validating/moderator, and the Malaysia exception.",
    ),
    (
        "prior to formal econometric modeling.",
        "prior to the audience visuals. No causal model is estimated.",
        "The draft promised econometrics it does not run.",
    ),
]

INSERT_BEFORE = "\\begin{thebibliography}{99}"
INSERT = r"""
\section{Analysis and Insights}
\label{sec:analysis}

The numbers in this section come from \texttt{analysis/compute\_stats.py} on \texttt{data/clean/wdi\_singapore\_ph\_2000\_2023.csv}. Standard deviations use the sample divisor. Undernourishment values are three-year averages, so adjacent years overlap. Correlations are descriptive. The panel is the six economies named above.

\subsection{Trade paths}
Philippine food import share of merchandise imports was 7.0\% in 2000, 6.5\% in 2003 (the period low), 10.8\% in 2008, 12.0\% in 2019, 13.8\% in 2020, 13.9\% in 2022 (the period high), and 13.9\% in 2023. The 2008 step, up 3.5 percentage points from 2007, is the sharpest year-over-year move. Singapore's share stayed between 2.2\% and 4.1\%, and was 4.0\% in 2023. Viet Nam's food export share of merchandise exports fell from 25.3\% in 2000 to 9.4\% in 2023. These are value shares. They do not identify a supplier, a rice volume, or a cause. The years 2008, 2019, and 2022 are context marks on the Philippine path.

\subsection{Agrarian weight and undernourishment}
Singapore's undernourishment series is not reported. Among the five that are, Philippine prevalence moved from 18.5\% in 2001 to 3.0\% in 2023 (median 14.3\%). Malaysia's reported values sit between 2.5\% and 3.8\%. For the Philippines, undernourishment versus the food import share is $r = -0.843$ ($n = 23$); versus the food production index, $r = -0.793$ ($n = 22$, years 2001--2022); versus agricultural land share, $r = -0.842$ ($n = 23$). The land share and the prevalence both trend, so the correlation does not mean that land failed or that imports produced the decline. The Philippine mean land share is 40.6\% of land area. Singapore's is 1.1\%. The larger agrarian base did not place the Philippines in Singapore's unreported position. That comparison is the agrarian paradox, stated as a description.

\subsection{Income and what does not travel}
Pooled across the five reporting economies, log GDP per capita and undernourishment give $r = -0.848$ ($n = 115$). Country by country the slope is steep in the Philippines, Indonesia, Thailand, and Viet Nam, and absent in Malaysia ($r = 0.109$, $n = 23$). In 2023, GDP per capita in current US\$ was about \$86,383 in Singapore and \$3,804 in the Philippines, a ratio of 22.7. A path that is available to a high-income, land-scarce city-state is not, on this evidence, a template. Diversification across many origins and buffer stocks remain Singapore's stated approach in the SFA sources. This dataset cannot show that those instruments would do the same work in the Philippines, and it has no supplier field to put on a supply-chain screen.

\section{Conclusion and Recommendations}
\label{sec:conclusion}

Four readings follow. The Philippine food import share of merchandise imports roughly doubled from 2000 to 2023, while Singapore's share stayed near 2\% to 4\%. A mean agricultural land share of 40.6\% coexisted with a long decline in reported undernourishment, from 18.5\% to 3.0\%, and still did not reproduce Singapore's unreported series. The income association is strong in four reporting economies and not in Malaysia, which is the finding a single ASEAN line would hide. No chart in this project can name who supplies Philippine food imports.

For a food-policy reader, the practical distinction is the one the delimitations already draw: Singapore's physical import exposure, above 90\% in the SFA sources, is not the 4.0\% merchandise value share. Advice that copies a stockpile or a ``30 by 30'' target should say which of those two facts it is using. For a supply-chain reader, the Philippine series to watch is the value share itself, including the 2008 step, with the explicit limit that WDI has no supplier-level data.

The limits are the six-economy panel, the 35 unimputed nulls, overlapping undernourishment years, value shares that include beverages, tobacco, oils, and oil seeds, and a hawker photograph whose credit is unresolved. Income-group labels are omitted here because the classification lists consulted for 2026 do not agree on the Philippines and Viet Nam, and the official file is not yet in the data folder. A commodity or supplier series, from a source added later, is the concrete next measurement. Event years are context. They are not identified causes.

\section{Note on AI use}
\label{sec:ai}

A coding assistant was used to check the clean file against the raw downloads, recompute the descriptive statistics and correlations, scan wording, and draft Tableau steps. The author is responsible for the text, the figures, and the decision of which sources to cite. Statistics in this draft were checked against \texttt{analysis/outputs/}.

"""


def main() -> None:
    text = SRC.read_text(encoding="utf-8")
    log = ["# Change log", "", "Original left untouched: `sigconf (2).tex`.", "Copy: `sigconf-revised.tex`.", ""]
    for old, new, reason in REPLACEMENTS:
        count = text.count(old)
        if count != 1:
            raise SystemExit(f"Expected 1 occurrence, found {count}, for: {old[:80]}")
        text = text.replace(old, new, 1)
        log.append(f"- {reason}")
        log.append(f"  - Before: {old[:180]}")
        log.append(f"  - After: {new[:180]}")
    if INSERT_BEFORE not in text:
        raise SystemExit("Bibliography anchor missing")
    text = text.replace(INSERT_BEFORE, INSERT + INSERT_BEFORE, 1)
    log.append("- Added Analysis, Conclusion, and Note on AI use before the bibliography. Numbers are from analysis/outputs/.")
    LOG.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(text, encoding="utf-8")
    LOG.write_text("\n".join(log) + "\n", encoding="utf-8")
    print(f"Wrote {DEST.name} and change log. Replacements: {len(REPLACEMENTS)}")


if __name__ == "__main__":
    main()
