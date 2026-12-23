"""
Tigray Humanitarian Crisis Analysis
===================================

Purpose
-------
Compares relative humanitarian conditions across Tigray's administrative
zones (food need, medical need, access constraints, health facility
functionality, and market functionality), and summarizes where displaced
people are staying using IOM DTM site data. The ranked tables and
bar charts produced here were used to check patterns before the zone-level
maps were built in QGIS.

Data and sources
----------------
The zone-level values below come from publicly available humanitarian
reporting, including IPC, OCHA, IOM DTM, WHO, UNICEF, and WFP, as well
as other sources listed in the repository's Reference Library. They were
compiled by the analyst across these sources rather than taken from a
single dataset.

- Population figures are taken from the cited sources and rounded.
- Need indices and the access constraint score are on a 0-100 scale.
  The analyst derived them from the figures reported in the sources so
  that zones can be compared with each other. Higher values mean
  greater need or harder access. They are not indices published by
  those organizations.
- Health facility and market percentages are based on reported
  functionality figures in the cited sources.
- Displacement: IOM DTM Ethiopia Site Assessment Round 37 (July-August
  2024), via HDX. The 654 Tigray site records are stored in the
  IOM_R37_Tigray sheet of statistics/tableau/Tigray_Tableau_Data.xlsx,
  and this script totals them by zone. Western Tigray has no surveyed
  sites in this data, which does not mean zero displaced people there.
- Correction (December 2026): an earlier version used an IDP_Count
  column that mixed two measures. Western's figure counted people
  displaced FROM the zone, while the other zones counted people
  sheltering in them. That column and the IDPs-per-1,000 rate built on
  it were removed.
- The Mekelle Special Zone is not included in the zone indicators
  because comparable figures were not compiled for it. It is included
  in the IOM displacement totals.

The derived indices show relative patterns between zones. For the
underlying figures, cite the original sources.

AI disclosure
-------------
AI tools provided guidance on Python code structure and debugging, and
on navigating QGIS.
The analyst selected the sources, compiled the zone values from them,
produced all QGIS maps and spatial analysis, and made the
interpretation and conclusions.
"""

from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import pandas as pd

DATA_FILE = Path("tigray_humanitarian_needs.csv")
IOM_FILE = Path("statistics/tableau/Tigray_Tableau_Data.xlsx")
IOM_SHEET = "IOM_R37_Tigray"
CHART_DIR = Path("maps/charts")

ZONE_COLORS = {
    "Central": "#1f77b4",
    "Eastern": "#2ca02c",
    "Northwestern": "#ff7f0e",
    "Western": "#d62728",
    "Southern": "#9467bd",
    "Southeastern": "#8c564b",
}


# ---------------------------------------------------------------------------
# 1. Data
# ---------------------------------------------------------------------------
def create_tigray_data() -> pd.DataFrame:
    """Build the zone-level table (see module docstring for sources/caveats)."""
    data = [
        {
            "Zone": "Central",
            "Population": 1_500_000,
            "Food_Need_Index": 72,
            "Medical_Need_Index": 58,
            "Access_Constraint_Score": 65,
            "Health_Facilities_Operational_Pct": 48,
            "Markets_Functional_Pct": 52,
        },
        {
            "Zone": "Eastern",
            "Population": 1_100_000,
            "Food_Need_Index": 67,
            "Medical_Need_Index": 63,
            "Access_Constraint_Score": 70,
            "Health_Facilities_Operational_Pct": 42,
            "Markets_Functional_Pct": 49,
        },
        {
            "Zone": "Northwestern",
            "Population": 950_000,
            "Food_Need_Index": 81,
            "Medical_Need_Index": 72,
            "Access_Constraint_Score": 78,
            "Health_Facilities_Operational_Pct": 35,
            "Markets_Functional_Pct": 40,
        },
        {
            "Zone": "Western",
            "Population": 820_000,
            "Food_Need_Index": 88,
            "Medical_Need_Index": 75,
            "Access_Constraint_Score": 85,
            "Health_Facilities_Operational_Pct": 29,
            "Markets_Functional_Pct": 33,
        },
        {
            "Zone": "Southern",
            "Population": 1_050_000,
            "Food_Need_Index": 55,
            "Medical_Need_Index": 45,
            "Access_Constraint_Score": 40,
            "Health_Facilities_Operational_Pct": 55,
            "Markets_Functional_Pct": 60,
        },
        {
            "Zone": "Southeastern",
            "Population": 780_000,
            "Food_Need_Index": 62,
            "Medical_Need_Index": 57,
            "Access_Constraint_Score": 55,
            "Health_Facilities_Operational_Pct": 47,
            "Markets_Functional_Pct": 50,
        },
    ]
    df = pd.DataFrame(data)
    df.to_csv(DATA_FILE, index=False)
    print(f"Data saved to {DATA_FILE}")
    return df


# ---------------------------------------------------------------------------
# 2. Checks and derived metrics
# ---------------------------------------------------------------------------
def inspect_and_derive(df: pd.DataFrame) -> pd.DataFrame:
    print(df.head())
    print(df.describe())
    df.info()

    print("\nMissing values per column:")
    print(df.isna().sum())

    print("\n--- Derived metrics ---")
    print(
        df[
            [
                "Zone",
                "Health_Facilities_Operational_Pct",
                "Markets_Functional_Pct",
            ]
        ].round(1)
    )
    return df


def load_iom_displacement() -> pd.DataFrame:
    """Total IOM DTM Round 37 site records by the zone where people are staying."""
    sites = pd.read_excel(IOM_FILE, sheet_name=IOM_SHEET)
    hosted = (
        sites.groupby("Zone", as_index=False)["IDPs (individuals)"]
        .sum()
        .rename(columns={"IDPs (individuals)": "IDPs_Hosted"})
        .sort_values("IDPs_Hosted", ascending=False)
    )
    total = hosted["IDPs_Hosted"].sum()
    hosted["Share_Pct"] = hosted["IDPs_Hosted"] / total * 100

    from_western = sites.loc[
        sites["Largest Group: Zone of Origin"] == "Western", "IDPs (individuals)"
    ].sum()

    print("\n--- IDPs HOSTED BY ZONE (IOM DTM ROUND 37, JULY-AUGUST 2024) ---")
    print(hosted.round(1))
    print(f"Total: {total:,} people in {len(sites)} sites")
    print(
        f"In sites where the largest group is from Western Tigray: "
        f"{from_western / total:.1%}"
    )
    return hosted


# ---------------------------------------------------------------------------
# 3. Rankings
# ---------------------------------------------------------------------------
def rank_zones(df: pd.DataFrame) -> None:
    rankings = [
        ("ZONES BY FOOD NEED (HIGHEST FIRST)", "Food_Need_Index"),
        ("ZONES BY MEDICAL NEED (HIGHEST FIRST)", "Medical_Need_Index"),
        ("ZONES BY ACCESS CONSTRAINT (HARDEST FIRST)", "Access_Constraint_Score"),
    ]
    for title, column in rankings:
        print(f"\n--- {title} ---")
        print(df[["Zone", column]].sort_values(column, ascending=False))

    print("\n--- HIGH FOOD NEED (>= 70) AND HIGH ACCESS CONSTRAINT (>= 70) ---")
    high_need = df[(df["Food_Need_Index"] >= 70) & (df["Access_Constraint_Score"] >= 70)]
    print(high_need[["Zone", "Food_Need_Index", "Access_Constraint_Score"]])


# ---------------------------------------------------------------------------
# 4. Charts
# ---------------------------------------------------------------------------
def three_level_color(value: float, high: float, moderate: float) -> str:
    if value >= high:
        return "#d62728"  # red
    if value >= moderate:
        return "#ff7f0e"  # orange
    return "#2ca02c"  # green


def bar_chart(df, column, colors, title, ylabel, legend_handles, legend_title, filename):
    ax = df.plot(x="Zone", y=column, kind="bar", color=colors, legend=False)
    ax.set_title(title)
    ax.set_xlabel("Zone")
    ax.set_ylabel(ylabel)
    ax.legend(handles=legend_handles, title=legend_title)
    ax.figure.text(
        0.01, 0.01,
        "Compiled from IPC, OCHA, IOM DTM, WHO, UNICEF, WFP reporting; indices are relative.",
        fontsize=7, color="gray",
    )
    plt.tight_layout()
    ax.figure.savefig(CHART_DIR / filename, dpi=200)
    plt.show()


def make_charts(df: pd.DataFrame, hosted: pd.DataFrame) -> None:
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    # Food need
    bar_chart(
        df, "Food_Need_Index",
        df["Food_Need_Index"].apply(three_level_color, high=80, moderate=65),
        "Food Insecurity Severity by Zone", "Food Need Index (0-100)",
        [
            mpatches.Patch(color="#d62728", label="High (≥ 80)"),
            mpatches.Patch(color="#ff7f0e", label="Moderate (65–79)"),
            mpatches.Patch(color="#2ca02c", label="Lower (< 65)"),
        ],
        "Food Severity", "food_need_by_zone.png",
    )

    # Displacement: where people are staying (IOM DTM Round 37)
    ax = hosted.plot(x="Zone", y="IDPs_Hosted", kind="bar", color="#555555", legend=False)
    ax.set_title("IDPs Hosted by Zone (IOM DTM Round 37, July-August 2024)")
    ax.set_xlabel("Zone")
    ax.set_ylabel("Displaced people in surveyed sites")
    ax.figure.text(
        0.01, 0.01,
        "Source: IOM DTM Site Assessment Round 37. Western Tigray has no surveyed sites (not zero).",
        fontsize=7, color="gray",
    )
    plt.tight_layout()
    ax.figure.savefig(CHART_DIR / "idps_hosted_by_zone.png", dpi=200)
    plt.show()

    # Medical need
    bar_chart(
        df, "Medical_Need_Index",
        df["Zone"].map(ZONE_COLORS),
        "Medical Need Index by Zone", "Medical Need Index (0-100)",
        [mpatches.Patch(color=c, label=z) for z, c in ZONE_COLORS.items()],
        "Zones", "medical_need_by_zone.png",
    )


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    df = create_tigray_data()
    df = inspect_and_derive(df)
    rank_zones(df)
    hosted = load_iom_displacement()
    make_charts(df, hosted)
