# Tigray Humanitarian Crisis

[![License: CC BY-NC-ND 4.0](https://img.shields.io/badge/License-CC--BY--NC--ND%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-nd/4.0/)

**In-depth Analysis into the Genocidal Crisis in Tigray.**

## Project Overview

The repository presents a geographical analysis of humanitarian challenges in the region of Tigray where geospatial mapping of data as well as preparation and exploratory analysis is applied. The main goal of the project is to study spatial distribution of food insecurity, internally displaced people, obstacles of access to health services and functionality of health services. At the same time, it takes into account data shortages regarding the humanitarian crisis.

The goal is addressed by multiple geographical layers for comparative analysis both in visual terms and as to spatial dynamics to determine spatial overlap and contrast.

It must be mentioned that the project did not attempt to depict all possible locations affected by the humanitarian crisis, but concentrated its attention on certain geo data made available at the time of analysis and the visual data layers are supplemented by analysis of wider system effects (such as disruption of agricultural activities and market access barriers).

---

## Key Findings

- **Western and Northwestern Tigray are the most severely impacted zones** compared to others (scores of 77.2 and 71.2, respectively) in contrast to Southern Tigray, which has the least (45.0).

- **Health system collapse tracks medical need (r = -0.98).** Zones with reduced working health facilities are seen to show a higher need for medical support.

- **Displacement is concentrated in two zones.** Northwestern and Central Tigray host about two-thirds of the region's 760,406 displaced people (IOM data from 2024, reported by [OCHA, April 2025](https://reliefweb.int/report/ethiopia/unsafe-and-overcrowded-shelter-crisis-facing-displaced-families-tigray-april-2025)). Many were expelled from Western Tigray, as documented by Human Rights Watch and Amnesty International.

_Based on six zones; these are descriptive patterns, not causal claims. See the [full statistical analysis](statistics/analysis.md)._

---

## Project Resources

### Tigray Conflict Timeline

A thorough chronology of events from the Tigray conflict, from 2020 to today, with additional details about the conflict in 2026. This section includes a Historical Background section spanning from 1872 through to 2000 which outlines the power dynamics in Tigray from 1872, the First Woyane (1943) and the British aerial attacks against Tigray, the time of the Derg regime and the Hawzen massacre, and the Ethiopia-Eritrea war from 1998 to 2000. The timeline also draws on materials published by various international bodies, humanitarian reports, investigative journalists, and civil society actors, offering insight into important moments from the war including massacres against civilians, the destruction of infrastructure, access to humanitarian aid, and other related events from the conflict itself.

- ### [Tigray Conflict Timeline](./timeline/Tigray%20Conflict%20Timeline.md)

---

### Tigray Humanitarian Assessment

Included below is a full written assessment analyzing humanitarian conditions in Tigray, connecting geographical data with contextual assessment of food insecurity, market access & stability, medical constraints, internal displacement, and agricultural disruption.

- **Markdown version (GitHub-readable):**

  ### [Tigray Assessment Analysis](./reports/Tigray_Humanitarian_Assessment_and_Sources/Tigray_Assessment_Analysis.md)

  ***

- **PDF version (formatted submission):**

  ### [Tigray - Updated Post-Project Analysis (PDF)](./reports/Tigray_Humanitarian_Assessment_and_Sources/Tigray%20-%20Updated%20Post-Project%20Analysis.pdf)

  ***

---

### Sexual Violence

Data on conflict-based sexual violence in Tigray from the Tigray Regional Health Bureau, a regional commission of inquiry, as well as peer-reviewed survey and medical records, with notes on what each figure measures.

- ### [Sexual Violence in the Tigray War](./Sexual-Violence/sexual-violence.readme.md)

---

### Mortality Estimates

Estimates of the death toll in Tigray during the war from Ghent University, the London School of Hygiene & Tropical Medicine, and other credible sources, with notes on what each figure measures and the limits of the data.

- ### [Tigray Mortality Estimates](./mortalities/Tigray-Mortality-Estimated.md)

---

### Reference Library

**A curated collection of reports, investigations, humanitarian updates, government publications, academic research, and international news resources documenting the humanitarian crisis in the Tigray Region.**

The library can be browsed two ways:

- **Browse by Source:** every source listed once under its outlet or organization (e.g. Human Rights Watch, MSF, Reuters, BBC), ordered by publication date.
- **Browse by Event:** the same sources grouped by war crime or situation (massacres, airstrikes, sexual violence, ethnic cleansing in Western Tigray, famine and aid access, displacement, accountability, and more), then by outlet.

- ### [Reference Library of the Tigray Crisis](./references/Reference-Library.md)
  ***

---

### Statistical Analysis

This is a zone-level statistical analysis that was developed in Excel using the same data sources as the QGIS maps. It includes a wide range of analyses, from descriptive statistics to a composite severity index and correlations between indicators of the humanitarian crisis. Each figure includes an explanation of how the figure was developed, its relevance and meaning, and reference support from the Reference Library.

- ### [Statistics and Graph Analysis](./statistics/analysis.md)

- ### [Tableau Dashboards and Story](./statistics/tableau/README.md)
  Seven interactive dashboards and a guided story built from the same zone-level data, including a zone map with a dropdown to switch between indicators.
  ***

---

## Hitsats IDP Center Crisis

The information is sourced from reports related to the current humanitarian situation in Tigray including the situation at the Hitsats IDP center in the Northwestern part of Tigray which takes shelter to people forced to move from Western Tigray. In December 2025, Addis Standard quoted local reports saying that at that time over 1,700 people in critical condition could be found in Hitsats; people were facing hunger, malnutrition, and lack of medicines. By March 2026, the people running the camp informed Addis Standard that over the course of six months from May 2025 till March 2026, 333 people died because of the lack of food and medicines in Hitsats.

These events underline the profound humanitarian implications resulting from limitations with regard to access as well as the collapse of services and infrastructure, suggesting that they are not isolated events. This is useful for interpreting spatial patterns and the levels of displacement, food insecurity, and need.

### [Addis Standard (22 December 2025). Over 1,700 IDPs at Hitsats Center in Tigray in Critical Condition Amid Severe Hunger, Lack of Medical Care.](https://addisstandard.com/over-1700-idps-at-hitsats-center-in-tigray-in-critical-condition-amid-severe-hunger-lack-of-medical-care/)

### [Addis Standard (19 March 2026). More than 330 IDPs Reported Dead in Hitsats, 125 in Adwa as Coordinators Warn of Worsening Humanitarian Crisis.](https://addisstandard.com/more-than-330-idps-reported-dead-in-hitsats-125-in-adwa-as-coordinators-warn-of-worsening-humanitarian-crisis/)

---

## Data & Methods

### Data Sources

- Humanitarian datasets sourced from the Humanitarian Data Exchange (HDX)
- Administrative boundaries at zone level
- Reported data metrics related to food insecurity, displacement, and health facility operations

### Python

Python was used for data cleaning, preprocessing, and exploratory analysis, which included:

- Standardizing administrative names across datasets
- Filtering and structuring indicators for geographic compatibility
- Creating derived metrics (displacement relative to population)
- Validating distributions and severity rankings prior to mapping

### QGIS

- Zone-level administrative boundaries were used for geographic joins
- Processed datasets were joined using standardized identifiers
- Graduated symbology was used to represent relative intensity across areas rather than a single absolute value
- Each thematic layer was exported as static PNG outputs with consistent map extent and styling

### Excel

- The same data at the zone level was entered into an Excel spreadsheet using live formulae, making it possible to trace back each result to the data upon which it was based.
- Use of the Analysis ToolPak to calculate descriptive statistics (mean = `AVERAGE`, rank = `RANK.EQ`). Pearson correlations between the indicators (`CORREL`) and population weighted averages (`SUMPRODUCT`).
- This spreadsheet is located here: [`Tigray_Zone_Statistics.xlsx`](statistics/Tigray_Zone_Statistics.xlsx)

### Tableau

- The zone-level data and calculated values were rebuilt as seven interactive dashboards and a story in Tableau Desktop Public Edition
- Ethiopia admin-level-2 boundaries were related to the data on zone name to map each indicator by zone
- A parameter and calculated field let viewers switch the map between five indicators; health facilities and markets are shown as "not operational/functional" so darker always means worse
- Files and details: [`statistics/tableau/`](statistics/tableau/README.md)

---

## QGIS Map Visualizations

### Food Insecurity Severity Across Tigray Zones

![Food Insecurity](maps/exported_maps/Tigray_Food_Insecurity.png)

_This map highlights the relative food insecurity severity across administrative zones in Tigray, highlighting geographical variation in food access challenges during the crisis period._

---

### Medical Access Constraints Across Tigray Zones

![Medical Needs](maps/exported_maps/Tigray_Medical_Needs.png)

_This map visualizes relative differences in constraints on access to medical services across Tigray zones, reflecting disparities in healthcare availability and accessibility._

---

### Internal Displacement Across Tigray Zones

![IDP Distribution](maps/exported_maps/Tigray_IDP_Distribution.png)

_This map displays the distribution of internally displaced persons (IDPs) aggregated by administrative zone, emphasizing relative displacement patterns._

---

### Operational Health Facilities Across Tigray Zones

![Operational Health Facilities](maps/exported_maps/Tigray_Health_Facilities_Operational.png)

_This map illustrates differences in the reported operational health facilities across Tigray zones, indicating geographical variation in health system functionality._

---

### Functional Market Access Across Tigray Zones

![Functional Markets](maps/exported_maps/Tigray_Functional_Markets.png)

_This map shows reported levels of market functionality across Tigray zones, indicating geographic variation in access to markets rather than real-time economic activity._

---

## Statistical Analysis

Key results from the zone-level statistical analysis. The full write-up, with all charts, calculations and supporting reporting, is in [`statistics/analysis.md`](statistics/analysis.md).\

### Composite Severity Index by Zone

![Composite Severity Index by Zone](statistics/charts/Composite_Severity_Index_by_Zone.png)

_Western (77.2) and Northwestern (71.2) scored the highest on a 0–100 scale that took into account food need, medical need, access constraints, health facilities and market functionality._

---

### Fewer Working Health Facilities, Higher Medical Need

![Fewer Working Health Facilities, Higher Medical Need](statistics/charts/Fewer_Working_Health_Facilities_Higher_Medical_Need.png)

_In the dataset, the strongest relationship was between the availability of health facilities and the level of medical need (r = −0.98)._

➡️ **[See all charts and the full analysis](statistics/analysis.md)**

---

### Tableau

#### Mortality: Reported and Estimated Deaths

![Tableau Mortality dashboard](statistics/tableau/Tableau_Mortality.png)

_Ghent University recorded estimates of **311,000–808,000** civilian deaths in Tigray between November 2020 and December 2022. UCDP records 39,019 deaths in events located in Tigray, a minimum count of reported deaths. These figures measure different things and should not be added together. See [Tigray Mortality Estimates](mortalities/Tigray-Mortality-Estimated.md) for sources and limits._

#### Interactive Map Link

**[Explore the interactive Tableau dashboards and story](https://public.tableau.com/views/TigrayHumanitarianCrisisWhattheDataShows/TigrayHumanitarianCrisisWhattheDataShows)**

![Tableau Interactive Map dashboard](statistics/tableau/Tableau_Interactive_Map.png)

---

## Why This Analysis Matters

This project shows us how to apply geographical analysis to examine the state of humanitarian crisis in data deficient and conflict situations. Using Python, GIS visualizations, and Excel for data preparation and statistical analysis, it provides insights about the geography of the situation with a caveat about potential misinterpretation of limited or unclear data in order to raise consciousness about the plight of the people in the region.

---

## Limitations

- Subnational humanitarian data was not available before 2020
- The constraints in reporting during periods of conflict affect the accuracy of the data captured
- The maps capture relative trends, not exact figures or measurements
- The statistical analyses include data for six zones, so the correlations described are trends identified from patterns in this data, not relationships based upon testing or causation
- For flow and clarity of communication and to prevent inaccurate representation of the crisis, some crisis-related aspects are explained using a contextual approach instead of a geospatial approach

---

## Ethics

- **No private data:** all data is in the form of aggregates by zone; this project holds no identifiable data about people, including victims and witnesses
- **Claim attribution:** findings of violations, genocide and responsibility belong to the organizations or institutions that made them; they are not presented as the analyst's own claims
- **Sources:** all sources cited are credible and published; their citation does not mean the analyst agrees with all of their conclusions (see the source and disclaimer notes)
- **Sensitivity:** this project discusses killings, sexual violence and mass starvation, but describes them factually, without vivid illustrations or graphic depictions, to avoid further harm to the dignity of the victims of these crimes
- **Positional statement:** the analyst is of Tigrayan heritage, and his interest in the topic is motivated by this identity; however, the methodology, sources and limitations are disclosed in this project so that readers can form their views independently
- **Transparency:** AI assisted with parts of this project (see AI Disclosure); however, every statistical result can be traced to its source in the workbook

---

## Repository Structure

```text
README.md
LICENSE
requirements.txt
.github/workflows/
├── link-checker.yml
├── prettier.yml
└── sync-references.yml
references/
├── Reference-Library.md
├── reference-sync-report.json
└── sync-ignore.txt
timeline/
└── Tigray Conflict Timeline.md
mortalities/
├── Tigray-Mortality-Estimated.md
└── Tigray_Mortality_Data.xlsx
Sexual-Violence/
├── sexual-violence.readme.md
└── Tigray_Sexual_Violence_Data.xlsx
reports/
└── Tigray_Humanitarian_Assessment_and_Sources/
    ├── Analysis_of_Humanitarian_Crisis.pdf
    ├── Tigray - Updated Post-Project Analysis.pdf
    └── Tigray_Assessment_Analysis.md
maps/
└── exported_maps/
    ├── Tigray_Food_Insecurity.png
    ├── Tigray_Functional_Markets.png
    ├── Tigray_Health_Facilities_Operational.png
    ├── Tigray_IDP_Distribution.png
    └── Tigray_Medical_Needs.png
statistics/
├── analysis.md
├── Tigray_Zone_Statistics.xlsx
├── charts/
│   ├── README.md
│   ├── Composite_Severity_Index_by_Zone.png
│   ├── Correlation_Between_Humanitarian_Indicators.png
│   └── Fewer_Working_Health_Facilities_Higher_Medical_Need.png
└── tableau/
    ├── README.md
    ├── Tigray Tableau Dashboards.twbx
    ├── Tigray_Tableau_Data.xlsx
    ├── Tableau_Displacement.png
    ├── Tableau_Food_Markets.png
    ├── Tableau_Health_ Access_Constraints.png
    ├── Tableau_Interactive_Map.png
    └── Tableau_Overview.png
scripts/
├── sync_references.py
└── tigray_analysis.py
```

---

## Automated Reference Sync

The repository includes a deterministic Python sync utility that scans in-repo Markdown content for article URLs and appends any missing references to the reference library.

- Script: `scripts/sync_references.py`
- Primary library target: `references/Reference-Library.md`
- Machine-readable report: `references/reference-sync-report.json`
- Workflow: `.github/workflows/sync-references.yml`

### How it works

1. Scans all `.md` and `.markdown` files in the repository.
2. Extracts URLs from Markdown and plain-text links.
3. Normalizes URLs for deduplication (lowercased host, strips tracking query params, trims trailing slashes, removes fragments).
4. Compares extracted URLs to every URL already in `references/`, so a link already in the library is never added twice.
5. Skips anything listed in `references/sync-ignore.txt` (badges, license links, and known duplicates).
6. Adds only missing URLs to the inferred section of `references/Reference-Library.md`, in the library's `Publisher – _Headline_` format.
7. If no section can be determined, adds the entry under `# Needs Review` for manual placement.
8. Writes a JSON report with totals for found, already present, added, duplicates skipped, and links needing review.

### Category determination

Categories are inferred from the existing `Reference-Library.md` structure by mapping source domains already present in each section. New URLs are placed based on that domain-to-section mapping. No network calls are used.

### Run locally

```bash
python scripts/sync_references.py
```

### Safety behavior

- Never deletes existing reference files.
- Only appends missing references.
- Malformed/unsupported URLs are skipped and listed in the JSON report.
- To stop a specific link from being re-added, add its URL (or domain) on its own line in `references/sync-ignore.txt`.

---

## Tools Used

- Python (pandas, matplotlib)
- QGIS
- Microsoft Excel (descriptive statistics, correlation analysis, and charts)
- Tableau Desktop Public Edition (interactive dashboards, story and zone map)
- GitHub for version control and public documentation

---

## AI Disclosure

AI tools assisted with writing refinement and initial drafts of some documentation (later rewritten by the analyst), repository and Reference Library organization, Python code structure, the calculations layout in the Excel spreadsheet,preparation of the data files used in Tableau, including filtering the UCDP event data to Tigray, and checking for errors in links and calculations. All other work was done by the analyst, including source selection and data compilation, the Excel calculations and charts, QGIS mapping and spatial analysis, the Tableau dashboards, the written humanitarian assessment, and all interpretation and conclusions. Zone-level figures are drawn from the cited humanitarian sources, and the 0–100 indices were developed by the analyst from these figures.

---

## Analyst

**Mahdere Fikre**

**Student @ Seattle Pacific University**

_**B.A Business Administration |
Concentration in Information Systems |
Minor in Data Analytics**_
