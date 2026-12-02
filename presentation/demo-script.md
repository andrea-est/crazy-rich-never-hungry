# 10-minute presentation

The timed talk is seven slides plus the live workbook. Literature and the methodology flowchart stay after the thank-you slide as backup. Do not speak them inside the 10 minutes.

Speak only the sentences below. They match `sigconf-revised.tex`. Do not say “14.2% import peak,” “R²,” “p-value,” “moderator,” “dependency,” “first unified panel,” “proof of a 2.5 floor,” or “Vietnam’s export fall was caused by industrial expansion.”

Reset before you start: dashboard `Policy`, parameter `Countries shown` = `All six`, nothing selected. If Tableau Public shows an error, open `Crazy-Rich-Never-Hungry-final.twb` on the laptop. The sheets are the same.

## Timing

| Clock | What you do |
|---|---|
| 0:00–0:40 | Title, then the two audiences |
| 0:40–1:40 | The problem and the three questions |
| 1:40–2:10 | The file, in one breath |
| 2:10–5:10 | Three result slides: hunger, income, trade |
| 5:10–8:20 | Live workbook: Policy, then Supply chain |
| 8:20–9:40 | One recommendation for each audience |
| 9:40–10:00 | Stop on the thank-you slide |

## Slides to change in the deck

Keep slide 1 (title) and the thank-you slide. Move the literature slide, the Prep flowchart, and the methodology bullets to after thank you. Replace the text on the slides you will actually present.

**Slide 2 — two audiences.** Delete the Singapore “<2.5% undernourishment” box. Title: `Two readers, one panel`. Body:

- Food-policy decision-maker. Needs the hunger series, the income comparison, and the land comparison. Must hear that Singapore’s undernourishment series is not reported.
- Food supply-chain professional. Needs the Philippine food import share of merchandise imports, the 2008 step, and net trade. Must hear that this is a value share and that WDI has no supplier-level data.

**Slide 3 — the problem.** Title: `The question`. Delete “expanding food import dependency,” “across ASEAN,” “buffer,” and “moderate.” Body:

The Philippines has a 2000–2023 mean agricultural land share of 40.6% of land area. Singapore’s is 1.1%. In 2023 the Philippine food import share of merchandise imports was 13.9%. Singapore’s was 4.0%. That 4.0% is a value slice of the merchandise bill. It is not the same fact as Singapore importing most of its physical food supply. Philippine prevalence of undernourishment moved from 18.5% in 2001 to 3.0% in 2023.

Three questions, same six economies, 2000–2023:

1. How did the food import share and net trade move?
2. Did the larger agricultural footprint line up with the lower prevalence?
3. How does log GDP per capita relate to prevalence in the five economies that report it, and which parts of Singapore’s approach are only candidates?

**Slide 4 — the file.** Keep the 144-row description. Add two lines: `Food is SITC Rev. 3 sections 0, 1, and 4, plus division 22. A value share, not a volume and not a supplier list.` and `35 of 1,008 indicator cells are null and were left blank. Singapore’s undernourishment series is blank in all 24 years. A blank is not a measured 2.5.`

**Results slide A — hunger.** Use `presentation/V5-Undernourishment-lines.png`. Title: `Prevalence of undernourishment, five reporting economies`. Delete “absent by design (<2.5% floor).” Caption on the slide: `Philippines: 18.5% in 2001 to 3.0% in 2023. Malaysia stays between 2.5% and 3.8%. Singapore is not plotted. A printed 2.5 may mean below 2.5%. These blanks are not a printed 2.5.`

**Results slide B — income.** Use `presentation/V1-Income-Path.png`. Title: `Log GDP per capita and prevalence`. Delete `R² = 0.84`, `p < 0.001`, and “purchasing power acts as the primary moderator.” Caption: `Five economies pooled: r = −0.848, rho = −0.848, n = 115. Malaysia: r = 0.109, n = 23. Association, not an effect. 2023 GDP per capita: Singapore $86,383, Philippines $3,804, ratio 22.7. Natural log of current US$.`

**Results slide C — trade.** Use `presentation/V3-Trade-paths.png`. Title: `Food import share, food export share, and net trade`. Delete “peaking at 14.2% in 2020” and “due to industrial expansion.” Caption: `Philippine food import share: 7.0% in 2000, low 6.5% in 2003, 10.8% in 2008, high 13.9% in 2022, 13.9% in 2023. The 14.2% in the summary table is the peers’ mean food-export share, not this series. Viet Nam’s food export share fell from 25.3% to 9.4%. The file does not name a cause.`

**Recommendations slide.** Title: `What each reader can use`. Two lines only:

- Policy: do not copy a stockpile or a “30 by 30” target until you say whether you mean Singapore’s physical import exposure, above 90% in the SFA sources, or the 4.0% merchandise value share.
- Supply chain: watch the Philippine value share, including the step of about 3.5 points into 2008. This workbook cannot name the supplier.

## What to say

**0:00.** “The paper is about six economies from 2000 to 2023: Singapore, the Philippines, Indonesia, Malaysia, Thailand, and Viet Nam. SDG 2 is the question. Two people have to be able to use the same evidence.”

**0:20.** “The first is a Philippine food-policy decision-maker. They need the hunger series, income, and land, and they need to hear that Singapore’s undernourishment series is not reported. The second is a food supply-chain professional. They need the Philippine food import share, the 2008 step, and net trade, and they need to hear that WDI has no supplier field. I will show the figures first, then the same views in the workbook.”

**0:40.** “The Philippines has a mean agricultural land share of 40.6% of land area. Singapore’s is 1.1%. In 2023 food was 13.9% of the Philippine merchandise import bill and 4.0% of Singapore’s. That 4.0% is not the statement that Singapore imports most of its physical food. Those are different facts, and the paper keeps them apart. Philippine prevalence of undernourishment went from 18.5% in 2001 to 3.0% in 2023. The three questions are how the trade shares moved, whether the larger agricultural footprint lined up with that decline, and how log GDP per capita relates to prevalence in the five economies that report it.”

**1:40.** “The file is World Bank WDI, 144 country-years. Food is a value share of merchandise trade: SITC sections 0, 1, and 4, plus division 22. Thirty-five cells are blank. Singapore’s undernourishment cells are blank in every year. A printed 2.5 may mean below 2.5%. A blank is not a printed 2.5%.”

**2:10.** On the hunger figure: “These are the five economies that report the series. The heavier line is the Philippines, 18.5 to 3.0. Malaysia stays between 2.5 and 3.8. Singapore is missing because the series is not reported, not because I hid a point. The values are three-year averages, so adjacent years overlap. For the Philippines the import-share correlation is r = −0.843, n = 23, and the production-index correlation is r = −0.793, n = 22. Both series trend. That is consistent with a shared direction. It does not show that imports caused the decline, and it does not show that the land base failed.”

**3:10.** On the income figure: “One path per reporting economy. Four slope down with log GDP per capita. Malaysia does not: r = 0.109, n = 23. Pooled, r = −0.848, n = 115. There is no p-value on this slide. In 2023, Singapore’s GDP per capita was about $86,383 and the Philippines’ was about $3,804, a ratio of 22.7. The axis is the natural log of current US dollars, which is why the Philippines is still visible.”

**4:10.** On the trade figure: “Philippine food import share of merchandise imports: 7.0% in 2000, a low of 6.5% in 2003, 10.8% in 2008, a high of 13.9% in 2022, and 13.9% in 2023. The sharpest step is about 3.5 points into 2008. Singapore stayed between 2.2% and 4.1%. Viet Nam’s food export share fell from 25.3% to 9.4%. I am not assigning that fall to industrialization. The 14.2% in the paper’s summary table is the four peers’ mean food-export share. It is not a Philippine import peak. Net trade is the export share minus the import share. In 2023 the Philippine figure is about −5.5 percentage points.”

**5:10.** Open the Policy view. “This is the policy reader’s screen. The first number is 18.5% to 3.0%. The second is the 22.7 income ratio. The third says Singapore’s series is not reported. The lines are the same V5 you just saw. The income paths are the same V1. The bottom row is land, undernourishment, and log GDP for the Philippines and Singapore. The Philippine land share moves from about 37.7% to 42.7%. Singapore’s moves from about 1.8% to 0.9%. On the hunger dumbbell the 2023 point, 3.0, sits on the left, because the value fell. I will leave the country control on all six.”

**6:40.** Open the Supply chain view. “This is the supply-chain screen. 7.0% to 13.9% is the value share, not a volume and not a supplier list. Net trade in 2023 is about −5.5. The largest step is about 3.5 points into 2008, and 2008 is a context mark, not a cause. The chart under the KPIs is the same trade figure. The Philippine path beside it is the import share against prevalence. The gold marks are 2008, 2019, and 2022. They are not identified causes.”

**8:20.** “For the policy reader: do not copy a stockpile or a 30-by-30 target until the note says which fact it is using, the physical import exposure in the Singapore Food Agency sources or the 4.0% merchandise value share. For the supply-chain reader: the series to watch is that value share, including the 2008 step, with the limit that this file cannot name who sells the food. The next measurement is a commodity or supplier series. Income-group labels are not in the dataset, so they are not on the charts.”

**9:40.** “That is the paper’s result. Same six economies, same blanks, same distinction between a value share and a physical food supply. I can take questions as either reader.”

## If a panelist asks

- Why is Singapore missing? The cells are blank for all 24 years. A printed 2.5 may mean below 2.5%. A blank is not a printed 2.5%.
- Did imports reduce hunger? The Philippine series move in opposite directions. That is consistent with a shared trend. It is not a cause.
- Who supplies the Philippines? This workbook cannot say. WDI has no supplier field.
- Why not all of ASEAN? The panel is those six economies. The results are not a claim about every member.
- Why connect the points? The question was the path over the years. A line keeps the year order.
- Why a log? $86,383 against $3,804. On a raw dollar axis the Philippines compresses. The log is the natural log of current US dollars, not 2015 dollars.
- What would change the conclusion? A supplier or commodity series, or a source that shows Singapore’s blank is in fact a measured rate.
