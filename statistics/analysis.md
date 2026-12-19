# Statistics and Graph Analysis

The charts below come from the zone-level indicators in [`Tigray_Zone_Statistics.xlsx`](Tigray_Zone_Statistics.xlsx). The workbook covers six zones (Western, Northwestern, Central, Eastern, Southeastern, Southern). Its values come from HDX (Humanitarian Data Exchange) datasets and the other humanitarian sources used for the project's QGIS heat maps. Every value comes from a live Excel formula, so each result can be traced back to its inputs.

**Methods used:** descriptive statistics (Analysis ToolPak), a composite severity index (`AVERAGE`), zone rankings (`RANK.EQ`), shares and ratios, z-scores (`STANDARDIZE`), Pearson correlation (`CORREL`), and population-weighted averages (`SUMPRODUCT`).

**About the context notes:** each chart also has a **Context from documented reporting** point, drawn from sources in the project's [Reference Library](../references/Reference-Library.md). These reports are cited as documented evidence that helps explain how the conditions arose and how they affect people. They are **not** the source of the workbook's numbers, and the figures they mention are not compared directly with the chart values.

---

## Composite Severity Index by Zone

![Composite Severity Index by Zone](charts/Composite_Severity_Index_by_Zone.png)

_This chart ranks the six zones by a single 0–100 score that combines five humanitarian indicators._

- **Takeaway:** Western (77.2) and Northwestern (71.2) are the most severe. Eastern (61.8), Central (59.0) and Southeastern (55.4) follow, and Southern (45.0) is the least severe. That is a 32-point gap between the highest and lowest zones.
- **How it was calculated:** each zone's score is the equal-weighted average of five measures, all set so that higher means worse: Food Need, Medical Need, Access Constraint, (100 − % Health Facilities Operational) and (100 − % Markets Functional). Zones were ranked with `RANK.EQ`.
- **Why it matters:** the index condenses five separate measures into one comparable score. It shows where conditions overlap most severely, which can help prioritize humanitarian attention.
- **Context from documented reporting:** the five inputs describe conditions that humanitarian reporting shows arising together during the conflict. The [GEOGLAM Crop Monitor](https://www.cropmonitor.org/conflict-reports) documents farmers being prevented from ploughing and harvesting, seeds and equipment looted, livestock killed, and aid convoys blocked. In June 2021, [UNICEF](https://www.unicef.org/press-releases/least-33000-children-parts-tigray-ethiopia-imminent-risk-death-conflict-increases) warned that at least 33,000 children in inaccessible parts of Tigray were severely malnourished and at imminent risk of death. In 2026, [Al Jazeera](https://www.aljazeera.com/features/2026/1/23/hunger-death-devastation-no-respite-in-tigray-a-year-after-us-aid-cuts) reported WFP's estimate that up to 80% of Tigray's population needs emergency support after US aid cuts.

---

## Severity vs Displacement

![Severity vs Displacement](charts/Severity_vs_Displacement.png)

_This chart compares each zone's severity score with the number of displaced people per 1,000 residents._

- **Takeaway:** zones with higher severity scores also have far higher displacement. The relationship is strong and positive (r = 0.96, R² = 0.93), rising from Southern (45.0, 114 per 1,000) to Western (77.2, 512 per 1,000).
- **How it was calculated:** Pearson correlation (`CORREL`) between the Severity Index and IDPs per 1,000 residents (IDP count ÷ population × 1,000), with a linear trendline.
- **Why it matters:** displacement is **not** one of the five inputs to the index. The close match therefore works as an independent check: the index lines up with a separate measure of crisis impact.
- **Context from documented reporting:** reporting ties displacement to the same conflict conditions. [Human Rights Watch](https://www.hrw.org/news/2022/04/06/crimes-against-humanity-and-ethnic-cleansing-ethiopias-western-tigray-zone) and [Amnesty International](https://amnesty.org/en/latest/news/2022/04/ethiopia-crimes-against-humanity-in-western-tigray-zone) documented the forced expulsion of hundreds of thousands of Tigrayan civilians from Western Tigray from November 2020, through killings, mass detentions, the pillaging of crops and livestock, and the withholding of aid. Once displaced, people continue to face hunger and a lack of care: [Addis Standard](https://addisstandard.com/over-1700-idps-at-hitsats-center-in-tigray-in-critical-condition-amid-severe-hunger-lack-of-medical-care) reported over 1,700 IDPs at the Hitsats center in critical condition, and [Al Jazeera](https://www.aljazeera.com/features/2026/1/23/hunger-death-devastation-no-respite-in-tigray-a-year-after-us-aid-cuts) described many deaths there, mostly from hunger.

---

## Operational Health Facilities vs Medical Need

![Health Facilities vs Medical Need](charts/Fewer_Working_Health_Facilities_Higher_Medical_Need.png)

_This chart compares the share of health facilities still operating with the level of medical need in each zone._

- **Takeaway:** the fewer health facilities that are operating, the higher the medical need (r = −0.98, R² = 0.97). Western has 29% of facilities operational and a Medical Need score of 75; Southern has 55% operational and a score of 45.
- **How it was calculated:** Pearson correlation (`CORREL`) between % Health Facilities Operational and the Medical Need Index, with a linear trendline.
- **Why it matters:** it is the strongest relationship in the dataset, linking damage to the health system directly to unmet medical need. That supports the project's focus on healthcare disruption as a central part of the crisis.
- **Context from documented reporting:** a [2024 study in Frontiers in Public Health](https://doi.org/10.3389/fpubh.2024.1271028) found that about 81% of health posts, 74% of health centers and 80% of primary hospitals in the areas it could reach were fully or partly damaged or looted (Western Tigray was not included). It linked this to shortages of medicines for chronic conditions, sharp rises in communicable infections, and frequent severe acute malnutrition and maternal and child deaths. [Humanitarian Outcomes (2021)](https://humanitarianoutcomes.org/sites/default/files/score/score_tigray_report_2021_v2.pdf) reported most health facilities vandalized or destroyed, and [MSF](https://www.doctorswithoutborders.org/latest/tigray-crisis-we-are-suffering-lack-medical-care) reported displaced people going without health care for months. After fighting resumed in 2026, the [WHO warned](https://www.aljazeera.com/news/2026/11/2/violence-in-northern-ethiopia-pushing-health-system-towards-collapse-who) that shortages of health workers, medicines and equipment were pushing the health system closer to collapse.

---

## Share of Population vs Share of Displaced People

![Share of Population vs Share of IDPs](charts/Share_of_Population_vs_Share_of_IDPs.png)

_This chart compares each zone's share of Tigray's population with its share of all internally displaced people._

- **Takeaway:** Western Tigray holds 13.2% of the population but accounts for 25.9% of IDPs. Northwestern shows a similar gap (15.3% vs 21.6%). Central, the most populous zone at 24.2%, accounts for 19.1% of IDPs, and Southern for only 7.4%.
- **How it was calculated:** each zone's population and IDP count were divided by the six-zone totals.
- **Why it matters:** it shows displacement is concentrated in specific zones rather than spread in proportion to population.
- **Context from documented reporting:** [Human Rights Watch (2023)](https://hrw.org/news/2023/06/01/ethiopia-ethnic-cleansing-persists-under-tigray-truce) reported that expulsions of Tigrayans from Western Tigray continued after the November 2022 truce, and that conditions were not conducive to safe, voluntary return. In November 2026, [Al Jazeera](https://aljazeera.com/news/2026/11/11/tigray-displaced-families-fear-renewed-war-as-hopes-of-returning-home-fade) described families who fled Western Tigray, including Humera, in 2020 still living in school classrooms, short of food, clean water and medicine. It noted that Western Tigray's status remains unresolved under the Pretoria agreement.

---

## Displacement Ratio by Zone

![Displacement Ratio by Zone](charts/Displacement_Ratio_by_Zone.png)

_This chart shows how each zone's share of IDPs compares with its share of the population; the line marks 1.0, where the two are equal._

- **Takeaway:** only Western (1.96) and Northwestern (1.41) are above 1.0. Western's share of displacement is almost twice its share of the population. Eastern (0.90), Central (0.79), Southeastern (0.79) and Southern (0.44) are below it.
- **How it was calculated:** Displacement Ratio = Share of IDPs ÷ Share of Population.
- **Why it matters:** the ratio sums up displacement imbalance in one number per zone. It points to the western zones as the center of displacement, consistent with the conflict reporting documented in the [timeline](../timeline/Tigray%20Conflict%20Timeline.md).
- **Context from documented reporting:** both zones above 1.0 are central to documented displacement. For Western Tigray, [Human Rights Watch](https://www.hrw.org/news/2022/04/06/crimes-against-humanity-and-ethnic-cleansing-ethiopias-western-tigray-zone) documented the forced expulsion of hundreds of thousands of Tigrayan civilians from November 2020. For the Northwestern Zone, [ReliefWeb (April 2025)](https://reliefweb.int/report/ethiopia/unsafe-and-overcrowded-shelter-crisis-facing-displaced-families-tigray-april-2025) reported that it hosted about 40% of the roughly 760,000 people still displaced in Tigray, many in overcrowded collective centers and in schools still used as shelters, which disrupts education for thousands of children.

---

## Displacement Relative to the Average (z-scores)

![IDPs per 1,000 z-scores](charts/Displacement_Relative_to_Average_z-score.png)

_This chart shows how far each zone's displacement rate sits above or below the average of the six zones, measured in standard deviations._

- **Takeaway:** Western is 1.67 standard deviations above the average, and Northwestern 0.66 above. Eastern (−0.26), Central (−0.47) and Southeastern (−0.48) are slightly below, and Southern is furthest below (−1.12).
- **How it was calculated:** `STANDARDIZE` on IDPs per 1,000 residents, using the six-zone mean (273.8) and sample standard deviation (142.7).
- **Why it matters:** z-scores put every zone on a common scale. They show that Western's displacement rate is unusually high compared with the rest of Tigray, not just the highest value.
- **Context from documented reporting:** the reporting cited above helps explain why this gap persists rather than closing. Return to Western Tigray has remained unresolved since the 2022 truce ([HRW 2023](https://hrw.org/news/2023/06/01/ethiopia-ethnic-cleansing-persists-under-tigray-truce); [Al Jazeera 2026](https://aljazeera.com/news/2026/11/11/tigray-displaced-families-fear-renewed-war-as-hopes-of-returning-home-fade)), and renewed fighting in 2026 has added new uncertainty for displaced families.

---

## Correlation Between Humanitarian Indicators

![Correlation Summary](charts/Correlation_Between_Humanitarian_Indicators.png)

_This chart summarizes seven relationships between indicators (Pearson r; −1 = perfectly opposite, +1 = perfectly aligned)._

- **Takeaway:** six of the seven relationships are strong (|r| ≥ 0.90). Working health facilities and functioning markets move opposite to need. Access constraints move together with food need (0.95) and displacement (0.91). The exception is **population vs IDP count (r = 0.03)**, which shows no relationship.
- **How it was calculated:** `CORREL` for each pair across the six zones. Strength follows a common guide: below 0.3 weak, 0.3–0.7 moderate, above 0.7 strong.
- **Why it matters:** the indicators tell a consistent story: where access is restricted, services break down and need rises. The near-zero population result shows that displacement is not explained by a zone's size.
- **Context from documented reporting:** [Humanitarian Outcomes (2021)](https://humanitarianoutcomes.org/sites/default/files/score/score_tigray_report_2021_v2.pdf) estimated that no more than 39% of people in need had been reached by any aid. Respondents most often blamed government restrictions, then insecurity. The [GEOGLAM Crop Monitor](https://www.cropmonitor.org/conflict-reports) reported market infrastructure damaged or destroyed in 85 of 200 Tigray markets, 83% of households reporting problems reaching markets by January 2022, and aid arriving only by air from December 2021. Restricted access, damaged markets and failing services are the same links that these correlations reflect.

---

## Statistical Notes

- **Population-weighted averages** differ from simple averages by less than 1 point on every indicator, so need is spread fairly evenly across larger and smaller zones.
- **IDP figures for Western Tigray** count people displaced _from_ Western Tigray, as recorded in the source data.
- **Reporting is context, not data:** the articles cited above come from the Reference Library and are used as documented evidence of causes and effects. The workbook's figures come from the HDX datasets and other humanitarian sources behind the QGIS maps, described in [Data Sources](https://github.com/Mahdere731/Tigray-Humanitarian-Crisis/tree/main/Data/Data%20Sources.md)
- **Small sample:** with only six zones, these results describe patterns in this data. They are not tests of statistical significance, and correlation does not show cause. See the project's [assessment analysis](../reports/Tigray_Humanitarian_Assessment_and_Sources/Tigray_Assessment_Analysis.md) for wider data limitations.
- **Equal weights:** the severity index weights its five inputs equally. Different weights would produce different scores.
