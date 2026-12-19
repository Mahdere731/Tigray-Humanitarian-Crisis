# Tigray Humanitarian Crisis

[![License: CC BY-NC-ND 4.0](https://img.shields.io/badge/License-CC--BY--NC--ND%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-nd/4.0/)

**In-depth Analysis into the Genocidal Crisis in Tigray.**

## Project Overview

This repository presents a geographical analysis of humanitarian conditions in the Tigray region, combining geospatial visualization with data preparation and exploratory analysis. The goal is to examine geographical patterns in food insecurity, internal displacement, medical access constraints, and health facility functionality during the crisis period, while also acknowledging the limitations of humanitarian data availability.

This goal is addressed through the use of multiple geographical layers, which are visually and analytically compared to identify overlapping and divergent patterns across the study area.

Rather than attempting to map all crisis points, this project uses a focused set of data and complements the maps with contextual analysis of broader systemic impacts such as agriculture disruption and market access constraints.

---

## Key Findings

- **Western and Northwestern Tigray are the most severely affected zones**, scoring 77.2 and 71.2 on a 0–100 composite severity index; Southern scores lowest (45.0).
- **Severity and displacement rise together (r = 0.96).** Displacement is not part of the index, so this is an independent check on it.
- **Health system collapse tracks medical need (r = −0.98).** Zones with fewer working health facilities have higher medical need.
- **Displacement is concentrated, not proportional to population.** Western Tigray holds 13.2% of the population but accounts for 25.9% of IDPs; zone size shows no relationship with IDP counts (r = 0.03).

_Based on six zones; these are descriptive patterns, not causal claims. See the [full statistical analysis](statistics/analysis.md)._

---

## Project Resources

### Tigray Conflict Timeline

A detailed chronological timeline documenting key political, military, and humanitarian events of the Tigray War (2020–present), including the renewed war of 2026. It opens with a Historical Background section (1872–2000) covering the shift of power away from Tigray, the 1943 First Woyane and the British bombing of Tigray, the Derg era and the Hawzen massacre, and the 1998–2000 Ethiopia–Eritrea war. The timeline compiles investigations from international organizations, humanitarian reports, investigative journalism, and advocacy documentation to provide context on major incidents including civilian massacres, infrastructure destruction, humanitarian access restrictions, displacement, and military developments throughout the conflict.

- ### [Tigray Conflict Timeline](./timeline/Tigray%20Conflict%20Timeline.md)
  ***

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

### Reference Library

**A curated collection of reports, investigations, humanitarian updates, government publications, academic research, and international news resources documenting the humanitarian crisis in the Tigray Region.**

The library can be browsed two ways:

- **Browse by Source:** every source listed once under its outlet or organization (e.g. Human Rights Watch, MSF, Reuters, BBC), ordered by publication date.
- **Browse by Event:** the same sources grouped by war crime or situation (massacres, airstrikes, sexual violence, ethnic cleansing in Western Tigray, famine and aid access, displacement, accountability, and more), then by outlet.

- ### [Reference Library of the Tigray Crisis](./references/Reference-Library.md)
  ***

---

### Statistical Analysis

A zone-level statistical analysis built in Excel from the same data as the QGIS maps. It covers descriptive statistics, a composite severity index, displacement ratios, z-scores and correlations between humanitarian indicators. Each of the seven charts is explained with its calculation, its significance, and supporting reporting from the Reference Library.

- ### [Statistics and Graph Analysis](./statistics/analysis.md)
  ***

---

## Hitsats IDP Center Crisis

Information is sourced through reported humanitarian conditions in Tigray, including the dire situation at the Hitsats internally displaced persons (IDP) center in Northwestern Tigray, which shelters people expelled from Western Tigray during the war. In December 2025, Addis Standard, citing local media, reported that more than 1,700 IDPs at Hitsats were in critical condition amid severe hunger, malnutrition and a lack of medical care, with elderly people, women, and children especially affected. By March 2026, camp officials told Addis Standard that at least 333 displaced people had died at Hitsats since May 2025 from hunger and lack of medicine, as humanitarian assistance remained insufficient and access continued to be constrained.

These circumstances illustrate the severe humanitarian impacts of conflict-related access constraints and infrastructure breakdown which tell us these cases aren't isolated circumstances. They provide an important background for interpreting the geographical patterns of displacement, food insecurity, and medical need presented in this analysis.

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

- The same zone-level data was analyzed in Excel with live formulas, so every result can be traced back to its inputs
- Descriptive statistics (Analysis ToolPak), a composite severity index (`AVERAGE`), zone rankings (`RANK.EQ`) and z-scores (`STANDARDIZE`)
- Pearson correlations between indicators (`CORREL`) and population-weighted averages (`SUMPRODUCT`)
- The workbook is available at [`statistics/Tigray_Zone_Statistics.xlsx`](statistics/Tigray_Zone_Statistics.xlsx)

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

Key results from the zone-level statistical analysis. The full write-up, with all seven charts, calculations and supporting reporting, is in [`statistics/analysis.md`](statistics/analysis.md).

### Composite Severity Index by Zone

![Composite Severity Index by Zone](statistics/charts/Composite_Severity_Index_by_Zone.png)

_Western (77.2) and Northwestern (71.2) score as the most severe zones on a 0–100 index combining food need, medical need, access constraints, health facility and market functionality._

---

### Severity vs Displacement

![Severity vs Displacement](statistics/charts/Severity_vs_Displacement.png)

_Zones with higher severity scores have far higher displacement (r = 0.96). Displacement is not part of the index, so this works as an independent check._

---

### Fewer Working Health Facilities, Higher Medical Need

![Fewer Working Health Facilities, Higher Medical Need](statistics/charts/Fewer_Working_Health_Facilities_Higher_Medical_Need.png)

_The fewer health facilities that are operating, the higher the medical need (r = −0.98), the strongest relationship in the dataset._

➡️ **[See all seven charts and the full analysis](statistics/analysis.md)**

---

## Why This Analysis Matters

This project demonstrates how geographical analysis can be utilized to explore humanitarian conditions in data-constrained and conflict-affected settings. By combining Python-based data preparation, GIS visualization, and statistical analysis in Excel, this analysis highlights geographical disparities while being careful to avoid over-interpretation of incomplete or uncertain data in order to bring proper awareness of the humanitarian situation in the region.

---

## Limitations & Ethics

- Pre-2020 subnational humanitarian data availability is limited
- Reporting constraints during conflict affect completeness of data
- Maps represent relative patterns, not exact measurements
- The statistical analysis covers six zones, so correlations describe patterns in this data rather than tested or causal relationships
- Certain crisis dimensions are discussed contextually rather than geographically for clarity and to avoid misrepresentation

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
└── charts/
    ├── README.md
    ├── Composite_Severity_Index_by_Zone.png
    ├── Correlation_Between_Humanitarian_Indicators.png
    ├── Displacement_Ratio_by_Zone.png
    ├── Displacement_Relative_to_Average_z-score.png
    ├── Fewer_Working_Health_Facilities_Higher_Medical_Need.png
    ├── Severity_vs_Displacement.png
    └── Share_of_Population_vs_Share_of_IDPs.png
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
- GitHub for version control and public documentation

---

## AI Disclosure

AI tools assisted with writing refinement, repository organization, Python code structure, and guidance on navigating QGIS. Source selection, data compilation, all QGIS mapping and spatial analysis, interpretation, and conclusions are the analyst's own. Zone-level figures are drawn from the cited humanitarian sources; the 0–100 indices are derived by the analyst from those figures for comparison between zones.

---

## Analyst

**Mahdere Fikre**

**Student @ Seattle Pacific University**

_**Bachelor of Arts in Business Administration |
Concentration in Information Systems |
Minor in Data Analytics**_
