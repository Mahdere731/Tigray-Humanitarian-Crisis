# Statistics and Graph Analysis

The visualizations below were produced from zone-level indicators in the [`Tigray_Zone_Statistics.xlsx`](Tigray_Zone_Statistics.xlsx) spreadsheet which included indicators from six zones namely (Western, Northwestern, Central, Eastern, Southeastern and Southern). The information used to yield the visualizations comes from published datasets from HDX and other humanitarian data sources used in producing the project's QGIS zone-based heat maps. The spreadsheets contain live Excel formulas, which allows each result to be traced back to its data source.

**Methods used:** descriptive statistics (Analysis ToolPak), a composite severity index (`AVERAGE`), zone rankings (`RANK.EQ`), Pearson correlation (`CORREL`), and population-weighted averages (`SUMPRODUCT`).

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

## Operational Health Facilities vs Medical Need

![Health Facilities vs Medical Need](charts/Fewer_Working_Health_Facilities_Higher_Medical_Need.png)

_This chart compares the share of health facilities still operating with the level of medical need in each zone._

- **Takeaway:** when fewer health facilities are working, the Medical Need Index becomes greater (r = −0.98, R² = 0.97). Western has only 29% of its facilities working with a Medical Need score of 75; Southern has 55% facilities working with a Medical Need score of 45.
- **Calculation:** correlation (CORREL) was calculated using the percentage of operational health facilities with the Medical Need Index and linear trendline was built.
- **Relevance:** this is the strongest correlation that is present in the whole dataset. This correlation demonstrates direct link between the level of damage to the health care systems and unmet medical need. This correlation validates that the disruption in healthcare system should be included among the key components in crisis.
  **Context from reporting:** a [study published in Frontiers in Public Health (2024)](https://doi.org/10.3389/fpubh.2024.1271028) found that of all health posts, health centers, and hospitals in the areas it reached, 81% were fully or partially destroyed or looted (not Western Tigray), which had implications for chronic condition treatments and caused spikes in infectious diseases, as well as cases of severe acute malnutrition and maternal and child deaths. [Humanitarian Outcomes (2021)](https://humanitarianoutcomes.org/sites/default/files/score/score_tigray_report_2021_v2.pdf) found many of the country's health facilities were destroyed or vandalized. [Doctors Without Borders (MSF)](https://www.doctorswithoutborders.org/latest/tigray-crisis-we-are-suffering-lack-medical-care) reported the displaced not having access to health care for extended periods. Following the resumption of violence, the [WHO issued a warning](https://www.aljazeera.com/news/2026/11/2/violence-in-northern-ethiopia-pushing-health-system-towards-collapse-who) that the system was teetering on the edge due to a shortage of health workers, supplies, and medicines.

---

## Correlation Between Humanitarian Indicators

![Correlation Summary](charts/Correlation_Between_Humanitarian_Indicators.png)

_This chart summarizes four relationships between indicators (Pearson r; −1 = perfectly opposite, +1 = perfectly aligned)._

- **Key Takeaway:** all four correlations are strong (|r| ≥ 0.90). Functional health facilities and active markets tend to move inversely to need. Constraints on access tend to move with food insecurity (0.95).

- **Calculation methodology:** The CORREL function was used in order to calculate the correlations for each pair over the six zones. Strengths correspond to the standard guideline: below 0.3 - weak, 0.3-0.7 - moderate, above 0.7 - strong correlation.
- **Implications:** There is a clear pattern in the indicators where access to services and needs are inversely correlated; where there is access constraint there is an increase in need as well as services failing.

**From documented reporting:** [Humanitarian Outcomes (2021)](https://humanitarianoutcomes.org/sites/default/files/score/score_tigray_report_2021_v2.pdf) estimated that at the most only 39% of those in need were able to access any aid. Respondents most often pointed to government restrictions (again), and insecurity, as obstacles. [GEOGLAM Crop Monitor](https://www.cropmonitor.org/conflict-reports) reports that market infrastructure was either damaged or destroyed in 85 out of the 200 Tigray markets; 83% of households faced challenges getting to the market in January 2022, with aid only being received by air starting in December 2021. Restricted access, damaged markets and deteriorated services, the same links of correlation.

---

## Statistical Notes

- **Population-weighted averages** differ from simple averages by less than 1 point on every indicator, so need is spread fairly evenly across larger and smaller zones.
- **Displacement charts removed (December 2026):** earlier versions included charts built on an IDP column that mixed people displaced _from_ Western Tigray with people sheltering in the other zones. Those charts and the three correlations that used them were removed. The correlation chart image above is being updated to show the four remaining pairs.
- **Reporting is context, not data:** the articles cited above come from the Reference Library and are used as documented evidence of causes and effects. The workbook's figures come from the HDX datasets and other humanitarian sources behind the QGIS maps, described in [Data Sources](../Data/Data%20Sources.md)
- **Small sample:** with only six zones, these results describe patterns in this data. They are not tests of statistical significance, and correlation does not show cause. See the project's [assessment analysis](../reports/Tigray_Humanitarian_Assessment_and_Sources/Tigray_Assessment_Analysis.md) for wider data limitations.
- **Equal weights:** the severity index weights its five inputs equally. Different weights would produce different scores.
