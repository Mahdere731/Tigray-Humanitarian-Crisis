# Statistics and Graph Analysis

The charts below come from the zone-level indicators in [`Tigray_Zone_Statistics.xlsx`](Tigray_Zone_Statistics.xlsx). The workbook covers six zones (Western, Northwestern, Central, Eastern, Southeastern, Southern) and uses the same compiled data as the project maps. Every value comes from a live Excel formula, so each result can be traced back to its inputs.

**Methods used:** descriptive statistics (Analysis ToolPak), a composite severity index (`AVERAGE`), zone rankings (`RANK.EQ`), shares and ratios, z-scores (`STANDARDIZE`), Pearson correlation (`CORREL`), and population-weighted averages (`SUMPRODUCT`).

---

## Composite Severity Index by Zone

![Composite Severity Index by Zone](charts/Composite_Severity_Index_by_Zone.png)

_This chart ranks the six zones by a single 0–100 score that combines five humanitarian indicators._

- **Takeaway:** Western (77.2) and Northwestern (71.2) are the most severe. Eastern (61.8), Central (59.0) and Southeastern (55.4) follow, and Southern (45.0) is the least severe. That is a 32-point gap between the highest and lowest zones.
- **How it was calculated:** each zone's score is the equal-weighted average of five measures, all set so that higher means worse: Food Need, Medical Need, Access Constraint, (100 − % Health Facilities Operational) and (100 − % Markets Functional). Zones were ranked with `RANK.EQ`.
- **Why it matters:** the index condenses five separate measures into one comparable score. It shows where conditions overlap most severely, which can help prioritize humanitarian attention.

---

## Severity vs Displacement

![Severity vs Displacement](charts/Severity_vs_Displacement.png)

_This chart compares each zone's severity score with the number of displaced people per 1,000 residents._

- **Takeaway:** zones with higher severity scores also have far higher displacement. The relationship is strong and positive (r = 0.96, R² = 0.93), rising from Southern (45.0, 114 per 1,000) to Western (77.2, 512 per 1,000).
- **How it was calculated:** Pearson correlation (`CORREL`) between the Severity Index and IDPs per 1,000 residents (IDP count ÷ population × 1,000), with a linear trendline.
- **Why it matters:** displacement is **not** one of the five inputs to the index. The close match therefore works as an independent check: the index lines up with a separate measure of crisis impact.

---

## Operational Health Facilities vs Medical Need

![Health Facilities vs Medical Need](charts/Fewer_Working_Health_Facilities_Higher_Medical_Need.png)

_This chart compares the share of health facilities still operating with the level of medical need in each zone._

- **Takeaway:** the fewer health facilities that are operating, the higher the medical need (r = −0.98, R² = 0.97). Western has 29% of facilities operational and a Medical Need score of 75; Southern has 55% operational and a score of 45.
- **How it was calculated:** Pearson correlation (`CORREL`) between % Health Facilities Operational and the Medical Need Index, with a linear trendline.
- **Why it matters:** it is the strongest relationship in the dataset, linking damage to the health system directly to unmet medical need. That supports the project's focus on healthcare disruption as a central part of the crisis.

---

## Share of Population vs Share of Displaced People

![Share of Population vs Share of IDPs](charts/Share_of_Population_vs_Share_of_IDPs.png)

_This chart compares each zone's share of Tigray's population with its share of all internally displaced people._

- **Takeaway:** Western Tigray holds 13.2% of the population but accounts for 25.9% of IDPs. Northwestern shows a similar gap (15.3% vs 21.6%). Central, the most populous zone at 24.2%, accounts for 19.1% of IDPs, and Southern for only 7.4%.
- **How it was calculated:** each zone's population and IDP count were divided by the six-zone totals.
- **Why it matters:** it shows displacement is concentrated in specific zones rather than spread in proportion to population.

---

## Displacement Ratio by Zone

![Displacement Ratio by Zone](charts/Displacement_Ratio_by_Zone.png)

_This chart shows how each zone's share of IDPs compares with its share of the population; the line marks 1.0, where the two are equal._

- **Takeaway:** only Western (1.96) and Northwestern (1.41) are above 1.0. Western's share of displacement is almost twice its share of the population. Eastern (0.90), Central (0.79), Southeastern (0.79) and Southern (0.44) are below it.
- **How it was calculated:** Displacement Ratio = Share of IDPs ÷ Share of Population.
- **Why it matters:** the ratio sums up displacement imbalance in one number per zone. It points to the western zones as the center of displacement, consistent with the conflict reporting documented in the [timeline](../timeline/Tigray%20Conflict%20Timeline.md).

---

## Displacement Relative to the Average (z-scores)

![IDPs per 1,000 z-scores](charts/Displacement_Relative_to_Average_z-score.png)

_This chart shows how far each zone's displacement rate sits above or below the average of the six zones, measured in standard deviations._

- **Takeaway:** Western is 1.67 standard deviations above the average, and Northwestern 0.66 above. Eastern (−0.26), Central (−0.47) and Southeastern (−0.48) are slightly below, and Southern is furthest below (−1.12).
- **How it was calculated:** `STANDARDIZE` on IDPs per 1,000 residents, using the six-zone mean (273.8) and sample standard deviation (142.7).
- **Why it matters:** z-scores put every zone on a common scale. They show that Western's displacement rate is unusually high compared with the rest of Tigray, not just the highest value.

---

## Correlation Between Humanitarian Indicators

![Correlation Summary](charts/Correlation_Between_Humanitarian_Indicators.png)

_This chart summarizes seven relationships between indicators (Pearson r; −1 = perfectly opposite, +1 = perfectly aligned)._

- **Takeaway:** six of the seven relationships are strong (|r| ≥ 0.90). Working health facilities and functioning markets move opposite to need. Access constraints move together with food need (0.95) and displacement (0.91). The exception is **population vs IDP count (r = 0.03)**, which shows no relationship.
- **How it was calculated:** `CORREL` for each pair across the six zones. Strength follows a common guide: below 0.3 weak, 0.3–0.7 moderate, above 0.7 strong.
- **Why it matters:** the indicators tell a consistent story: where access is restricted, services break down and need rises. The near-zero population result shows that displacement is not explained by a zone's size.

---

## Statistical Notes

- **Population-weighted averages** differ from simple averages by less than 1 point on every indicator, so need is spread fairly evenly across larger and smaller zones.
- **IDP figures for Western Tigray** count people displaced _from_ Western Tigray, as recorded in the source data.
- **Small sample:** with only six zones, these results describe patterns in this data. They are not tests of statistical significance, and correlation does not show cause. See the project's [assessment analysis](../reports/Tigray_Humanitarian_Assessment_and_Sources/Tigray_Assessment_Analysis.md) for wider data limitations.
- **Equal weights:** the severity index weights its five inputs equally. Different weights would produce different scores.
