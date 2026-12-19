# Statistics and Graph Analysis

The visualizations above were generated from zone-level indicators in the [`Tigray_Zone_Statistics.xlsx`](Tigray_Zone_Statistics.xlsx) spreadsheet which included indicators from six zones namely (Western, Northwestern, Central, Eastern, Southeastern and Southern). The information used to yield the visualizations comes from published datasets from HDX and other humanitarian data sources used in producing the project's QGIS zone-based heat maps. The spreadsheets contain live Excel formulas, which allows the for the ability to trace each result back to its data source.

**Methods used:** descriptive statistics (Analysis ToolPak), a composite severity index (`AVERAGE`), zone rankings (`RANK.EQ`), shares and ratios, z-scores (`STANDARDIZE`), Pearson correlation (`CORREL`), and population-weighted averages (`SUMPRODUCT`).

**About the context notes:** Each chart also includes the **Context from documented reporting** section taken from reports in the project's [Reference Library](../references/Reference-Library.md). The given references in these reports are the documented support evidence, as described in this section, in order to illustrate to the reader how conditions came to be and the extent to which these conditions impacted the civilian population not involved in the armed conflict.

---

## Composite Severity Index by Zone

![Composite Severity Index by Zone](charts/Composite_Severity_Index_by_Zone.png)

_This chart ranks the six zones by a single 0–100 score that combines five humanitarian indicators._

- **Key takeaway:** The highest level of crisis in terms of vulnerability is observed in the Western region at 77.2 points, then the Northwestern region with 71.2 points. Next, we have the Eastern region (61.8), Central region (59.0) and Southeastern region (55.4), and finally the Southern region is the least vulnerable with a score of 45.0 points. This is a 32 point gap between the highest and lowest levels of crisis.
- **Data calculation:** Each region gets its score through the weighted average of five measures where higher values imply more vulnerability in terms of: Level of Food Need, Level of Medical Need, Access Constraints, the percentage of health facilities that are not operational, the percentage of markets that are not working (100 - % health facilities operational) and (100 - % markets functional). The ranking for regions was performed by using the `RANK.EQ` formula in Microsoft Excel.
- **Why it matters:** This is a combination of five different metrics that allow comparison between them and highlight areas of concern that require humanitarian attention.
- **Context from reported data:** Five separate data inputs provide an accurate representation of conditions that emerge collectively according to humanitarian reports during the conflict. The [GEOGLAM Crop Monitor](https://www.cropmonitor.org/conflict-reports) mentions that people had problems accessing land for sowing and harvesting, stealing of seeds and farm equipment, and killing of livestock. In 2021, [UNICEF](https://www.unicef.org/press-releases/least-33000-children-parts-tigray-ethiopia-imminent-risk-death-conflict-increases) raised concerns that at least 33,000 children were suffering from hunger and facing the possibility of death. The [Al Jazeera](https://www.aljazeera.com/features/2026/1/23/hunger-death-devastation-no-respite-in-tigray-a-year-after-us-aid-cuts) report from 2026 stated that [WFP](https://www.wfp.org/) estimated at least 80% of the Tigray population requires emergency assistance.

---

## Severity vs Displacement

![Severity vs Displacement](charts/Severity_vs_Displacement.png)

_This chart compares each zone's severity score with the number of displaced people per 1,000 residents._

-**Key Takeaway**: areas with more severe scores also experience more displacement; the correlation is very strong and positive (r = 0.96, R² = 0.93). The displacement count goes from Southern (45.0, 114 displacement per 1,000 population) to Western (77.2, 512 displacement per 1,000 population).  

- **How was it calculated?** Pearson correlation (`CORREL`) between the Severity Index and number of Internally Displaced People (IDPs) per 1,000 residents (IDPs count ÷ population × 1,000), based on a linear trendline.  
- **Why it is important**: displacement is not an input to the index. Therefore, the proximity of this measure provides us with another indication of the effectiveness of the index.
-In the context of documentation reporting, it notes the connection with the exact conditions related to the conflict. [Human Rights Watch](https://www.hrw.org/news/2022/04/06/crimes-against-humanity-and-ethnic-cleansing-ethiopias-western-tigray-zone) and [Amnesty International](https://amnesty.org/en/latest/news/2022/04/ethiopia-crimes-against-humanity-in-western-tigray-zone) noted the forced expulsion of more than a hundred thousand of Tigrayans from Western Tigray between November 2020 and onwards. These included killings, mass detentions, the looting of crops and livestock, as well as cutting off of assistance. [Addis Standard](https://addisstandard.com/over-1700-idps-at-hitsats-center-in-tigray-in-critical-condition-amid-severe-hunger-lack-of-medical-care) and [Al Jazeera](https://www.aljazeera.com/features/2026/1/23/hunger-death-devastation-no-respite-in-tigray-a-year-after-us-aid-cuts) further noted that people who had been displaced continued to experience issues with hunger and access to medical care.

---

## Operational Health Facilities vs Medical Need

![Health Facilities vs Medical Need](charts/Fewer_Working_Health_Facilities_Higher_Medical_Need.png)

_This chart compares the share of health facilities still operating with the level of medical need in each zone._

- **Takeaway:** when less health facilities are working, the Medical Need Index becomes greater (r = −0.98, R² = 0.97). Western has only 29% of its facilities working with a Medical Need score of 75; Southern has 55% facilities working with a Medical Need score of 45.
- **Calculation:** correlation (CORREL) was calculated using the percentage of operational health facilities with the Medical Need Index and linear trendline was built.
- **Relevance:** this is the strongest correlation that is present in the whole dataset. This correlation demonstrates direct link between the level of damage to the health care systems and unmet medical need. This correlation validates that the disruption in healthcare system should be included among the key components in crisis.
**Context from reporting:** a [study published in Frontiers in Public Health (2024)](https://doi.org/10.3389/fpubh.2024.1271028) found that of all health posts, health centers, and hospitals in the areas it reached, 81% were fully or partially destroyed or looted (not Western Tigray), which had implications for chronic condition treatments and caused spikes in infectious diseases, as well as cases of severe acute malnutrition and maternal and child deaths. [Humanitarian Outcomes (2021)](https://humanitarianoutcomes.org/sites/default/files/score/score_tigray_report_2021_v2.pdf) found many of the country's health facilities were destroyed or vandalized. [Doctors Without Borders (MSF)](https://www.doctorswithoutborders.org/latest/tigray-crisis-we-are-suffering-lack-medical-care) reported the displaced not having access to health care for extended periods. Following the resumption of violence, the [WHO issued a warning](https://www.aljazeera.com/news/2026/11/2/violence-in-northern-ethiopia-pushing-health-system-towards-collapse-who) that the system was teetering on the edge due to a shortage of health workers, supplies, and medicines.

---

## Share of Population vs Share of Displaced People

![Share of Population vs Share of IDPs](charts/Share_of_Population_vs_Share_of_IDPs.png)

_This chart compares each zone's share of Tigray's population with its share of all internally displaced people._

- **Takeaway:** While Western Tigray represents 13.2% of the population in Tigray, it accounts for almost one-quarter, or 25.9%, of IDPs. A similar gap is seen in the Northwestern (15.3% vs 21.6%). Central, the most populated zone (24.2%), accounts for only 19.1% of the IDPs, while Southern holds a small percentage (7.4%).

- **Methodology:** This was achieved by calculating the share of population and of IDPs per zone relative to the six-zone totals.

- **Why is it important?** This shows the disproportionate numbers and the lack of proportional representation of IDPs based on population distribution.

- **Documented context:** According to Human Rights Watch [here](https://hrw.org/news/2023/06/01/ethiopia-ethnic-cleansing-persists-under-tigray-truce), Tigrayans were still being expelled out of Western Tigray after the November 2022 truce agreement. Al Jazeera also reported in November 2026 [here](https://aljazeera.com/news/2026/11/11/tigray-displaced-families-fear-renewed-war-as-hopes-of-returning-home-fade) that families had not been able to return to their homes even though they fled Western Tigray, including Humera, back in 2020 and they had not found conditions suitable for a safe return.

---

## Displacement Ratio by Zone

![Displacement Ratio by Zone](charts/Displacement_Ratio_by_Zone.png)

_This chart shows how each zone's share of IDPs compares with its share of the population; the line marks 1.0, where the two are equal._

-**Takeaway:** Only Western (1.96) and Northwestern (1.41) are above 1.0. Almost all Western displacement is from the Western population. Eastern (0.90), Central (0.79), Southeastern (0.79) and Southern (0.44) are under 1.0.  
- **Calculation:** Displacement ratio = share of IDPs ÷ share of population.  
- **Relevance:** This number represents displacement imbalance. As we expected, western areas are the zones of displacement.  
- **From reporting:** two zones with above 1.0 are in accordance with the zones reported in the [timeline](../timeline/Tigray%20Conflict%20Timeline.md). In case of the Western zone, as documented by [Human Rights Watch](https://www.hrw.org/news/2022/04/06/crimes-against-humanity-and-ethnic-cleansing-ethiopias-western-tigray-zone), hundreds of thousands of Tigray civilians, forced to flee to other parts of the country since November 2020, were expelled out of the zone; while ReliefWeb (April 2025) reported that the Northwest hosted about 40% of 760,000 who were displaced from the zone.

---

## Displacement Relative to the Average (z-scores)

![IDPs per 1,000 z-scores](charts/Displacement_Relative_to_Average_z-score.png)

_This chart shows how far each zone's displacement rate sits above or below the average of the six zones, measured in standard deviations._

- **Takeaway:** The Western zone ranks 1.67 standard deviations above the average; Northwestern is at 0.66 above average. Eastern (−0.26), Central (−0.47), and Southeastern (−0.48) regions were just slightly below the mean while Southern was the furthest below at −1.12.
- **Calculations:** We performed the *STANDARDIZE* function for IDPs per 1,000 residents, using the average of 273.8 and standard deviation of 142.7 for the six zones.
- **Importance of these data:** Z-scores enable us to compare data from different zones on the same scale. They show Western has not the highest rate among all of Tigray, but an unusually high rate relative to others.
- **Context from the above report:** The above report explains the reasons behind the continued gap.
Returning to Western Tigray has not resolved as of the end of the ceasefire in 2022 (see [HRW 2023](https://hrw.org/news/2023/06/01/ethiopia-ethnic-cleansing-persists-under-tigray-truce) and [Al Jazeera 2026](https://aljazeera.com/news/2026/11/11/tigray-displaced-families-fear-renewed-war-as-hopes-of-returning-home-fade)). Moreover, conflicts resumé in 2026 further increased the difficulties of displaced families in Western Tigray.

---

## Correlation Between Humanitarian Indicators

![Correlation Summary](charts/Correlation_Between_Humanitarian_Indicators.png)

_This chart summarizes seven relationships between indicators (Pearson r; −1 = perfectly opposite, +1 = perfectly aligned)._

-**Key Takeaway:** out of seven correlations there are six strong correlations (|r| ≥ 0.90). Functional health facilities and active markets tend to move inversely to need. Constraints on access tend to move with food insecurity (0.95) and displacement (0.91). There is one exception, which is population size vs. number of IDPs (r = 0.03), where no correlation exists.

- **Calculation methodology:** The CORREL function was used in order to calculate the correlations for each pair over the six zones. Strengths correspond to the standard guideline: below 0.3 - weak, 0.3-0.7 - moderate, above 0.7 - strong correlation.
- **Implications:** There is a clear pattern in the indicators where access to services and needs are inversely correlated; where there is access constraint there is an increase in need as well as services failing. The zero-level correlation between population and IDPs means that displacement is not related to the size of the zone.
  
**From documented reporting:** [Humanitarian Outcomes (2021)] (https://humanitarianoutcomes.org/sites/default/files/score/score_tigray_report_2021_v2.pdf) estimated that at the most only 39% of those in need were able to access any aid. Respondents most often pointed to government restrictions (again), and insecurity, as obstacles. [GEOGLAM Crop Monitor](https://www.cropmonitor.org/conflict-reports) reports that market infrastructure was either damaged or destroyed in 85 out of the 200 Tigray markets; 83% of households faced challenges getting to the market in January 2022, with aid only being received by air starting in December 2021. Restricted access, damaged markets and deteriorated services, the same links of correlation.

---

## Statistical Notes

- **Population-weighted averages** differ from simple averages by less than 1 point on every indicator, so need is spread fairly evenly across larger and smaller zones.
- **IDP figures for Western Tigray** count people displaced _from_ Western Tigray, as recorded in the source data.
- **Reporting is context, not data:** the articles cited above come from the Reference Library and are used as documented evidence of causes and effects. The workbook's figures come from the HDX datasets and other humanitarian sources behind the QGIS maps, described in [Data Sources](https://github.com/Mahdere731/Tigray-Humanitarian-Crisis/tree/main/Data/Data%20Sources.md)
- **Small sample:** with only six zones, these results describe patterns in this data. They are not tests of statistical significance, and correlation does not show cause. See the project's [assessment analysis](../reports/Tigray_Humanitarian_Assessment_and_Sources/Tigray_Assessment_Analysis.md) for wider data limitations.
- **Equal weights:** the severity index weights its five inputs equally. Different weights would produce different scores.
