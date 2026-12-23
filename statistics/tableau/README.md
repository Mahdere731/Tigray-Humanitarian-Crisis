# Tableau Dashboards and Story

Interactive Tableau version of the zone-level statistical analysis. It uses the same data as the Excel workbook and the QGIS maps.

🔗 **[View the interactive dashboards and story on Tableau Public](https://public.tableau.com/views/TigrayHumanitarianCrisisWhattheDataShows/TigrayHumanitarianCrisisWhattheDataShows)**

_Six zones; correlations describe patterns in this data, not causes._

---

## Story: Tigray Humanitarian Crisis: What the Data Shows

The story walks through the five dashboards in order. Each story point has a caption that states one finding:

| #   | Dashboard                 | Caption                                                                                                  |
| --- | ------------------------- | -------------------------------------------------------------------------------------------------------- |
| 1   | Mortality                 | Ghent University estimates 311,000–808,000 civilian deaths in Tigray (2020–2022)                         |
| 2   | Overview                  | Western and North Western Tigray rank highest on the composite severity index (77.2 and 71.2 out of 100) |
| 3   | Displacement              | Northwestern and Central host 67.5% of Tigray's displaced people (IOM, 2024)                             |
| 4   | Food & Markets            | Zones with fewer functioning markets show higher food need (r = −0.94)                                   |
| 5   | Health & Access           | Zones with fewer working health facilities show higher medical need (r = −0.98)                          |
| 6   | Interactive Map           | Explore by zone: Western and North Western rank highest on every indicator                               |
| 7   | Sources, methods & limits | Sources, methods and limits of this analysis                                                             |

---

## Dashboards

### 1. Mortality

![Tableau Mortality dashboard](Tableau_Mortality.png)

- Reported deaths by zone (UCDP GED v26.1, events located in Tigray, Nov 2020 – Nov 2022)
- Death toll estimates by source: Ghent University (2023), McGowan et al. (2025), UCDP and the Ghent victims database. These measure different things and should not be added together.
- Combatant vs civilian deaths as recorded by UCDP
- Civilian airstrike casualties by type of site (Gebregziabher et al., Population Health Metrics, 2025; Western Tigray not covered)
- Western Tigray is not completely included, as it was occupied by Amhara milita/Fano forces, Ethiopian Army and Eritrean Forces. Making this zone inaccessible to researchers, and the severe access constraints and telecommunications blackout imposed by the Ethiopian Government on the Tigray region as a whole strained accurate reporting and reporting in general.
  
### 2. Overview

![Tableau Overview dashboard](Tableau_Overview.png)

- Composite Severity Index by Zone (0–100)
- Fewer Working Health Facilities, Higher Medical Need (r = −0.98)
- Correlation Between Humanitarian Indicators (n = 6 zones)

### 3. Displacement

![Tableau Displacement dashboard](Tableau_Displacement.png)

- Where displaced people are staying (IOM, July–August 2024)
- Where the largest group at each site came from (IOM, July–August 2024)
- Share of displaced people in sites where the largest group is from Western Tigray (IOM, July–August 2024)
- Source: IOM DTM Site Assessment Round 37. Western Tigray has no surveyed sites in this data, which does not mean zero.

### 4. Food & Markets

![Tableau Food and Markets dashboard](Tableau_Food_Markets.png)

- Food Need by Zone
- Fewer Functioning Markets, Higher Food Need (r = −0.94)
- More Access Constraints, Higher Food Need (r = 0.95)

### 5. Health & Access

![Tableau Health and Access dashboard](Tableau_Health_%20Access_Constraints.png)

- Fewer Working Health Facilities, Higher Medical Need (r = −0.98)
- More Access Constraints, Fewer Working Health Facilities (r = −0.95)
- Access Constraints vs Severity Index (r = 0.98). Access is one of the five components of the Severity Index, so part of this relationship is built into the index.

### 6. Interactive Map

![Tableau Interactive Map dashboard](Tableau_Interactive_Map.png)

- A zone map of Tigray, with a dropdown to switch between five indicators: Severity Index, Food Need, Medical Need, Health Facilities Not Operational (%) and Markets Not Functional (%)
- Health facilities and markets are shown as "not operational" and "not functional", so darker red always means worse conditions
- A bar chart beside the map follows the same dropdown. Clicking a zone on the map highlights it in the bars.
- Mekelle (city zone) is not included in the six-zone data and appears without color

---

## How It Was Built

- **Data:** [`Tigray_Tableau_Data.xlsx`](Tigray_Tableau_Data.xlsx) is a Tableau-ready copy of the zone-level data and calculated values from [`Tigray_Zone_Statistics.xlsx`](../Tigray_Zone_Statistics.xlsx), with one row per zone. Its Displacement and Origin sheets are totals from the 654 Tigray site records in IOM DTM Site Assessment Round 37 (July–August 2024).
- **Boundaries:** Ethiopia admin-level-2 (zone) boundaries, related to the data on zone name and filtered to Tigray.
- **Calculated fields:**
  - `Top Hosting Zones`: highlights Northwestern and Central on the displacement chart
  - `Western`: highlights Western Tigray on the origin chart
  - `Selected Indicator`: switches the map and bars between indicators using the `Map Indicator` parameter
- **Analytics:** linear trend lines on the scatter plots (one line across all six zones)
- **Interactivity:** the indicator dropdown, and a highlight action from the map to the bar chart

---

## Files

```
statistics/tableau/
├── README.md
├── Tigray Tableau Dashboards.twbx
├── Tigray_Tableau_Data.xlsx
├── Tableau_Overview.png
├── Tableau_Displacement.png
├── Tableau_Food_Markets.png
├── Tableau_Health_ Access_Constraints.png
└── Tableau_Interactive_Map.png
```

The `.twbx` file is a packaged workbook. It includes the data and boundaries and opens in Tableau Desktop or the free Tableau Desktop Public Edition.

---

## Data Sources

Zone-level indicators were compiled from HDX and other humanitarian datasets, the same sources used for the QGIS maps. See [Data Sources](../../Data/Data%20Sources.md).

← [Back to the statistical analysis](../analysis.md) · [Back to the main README](../../README.md)
