# ⚡ Strategic Gap Analysis: US EV Infrastructure (2025)

![Dashboard Preview](dashboard_screenshot.png)

### 📊 [View Interactive Dashboard on Tableau Public](https://public.tableau.com/app/profile/moeez.ahmed3501/viz/Charging_17651833818260/Dashboard1)

## 📖 Executive Summary

The adoption of Electric Vehicles (EVs) in the US is currently stalled by "Range Anxiety"—the fear of running out of power due to infrastructure gaps and broken chargers.

This project analyzes **70,000+ public charging points** using government data (NREL) to identify critical weaknesses in the national network. The analysis focuses on three strategic pillars: **Geospatial Coverage**, **Network Reliability**, and **Market Dominance**.

**The Business Question:** *Where are the critical infrastructure gaps, and which networks are winning the race for fast-charging dominance?*

---

## 🔍 Key Insights & Recommendations

### 1. The "Reliability Crisis" & Data Gaps

* **Finding:** Public-facing networks show concerning failure rates, with **EV Connect (>8%)** and **Blink (~6%)** reporting the highest downtime.
* **The Tesla Anomaly:** Tesla displays a **0.0% failure rate**, which likely indicates a **data reporting gap** in federal submissions rather than mechanical perfection. Unlike public-funded networks, Tesla does not appear to report granular "Temporarily Unavailable" status codes to the NREL.
* **Impact:** Fleet operators should be wary of networks with >5% failure rates, as this represents a significant risk to operational efficiency.

### 2. The "Charging Desert" (Geospatial Analysis)

* **Finding:** A massive infrastructure void exists along the **I-90 and I-94 corridors** in the Mountain West (North Dakota, South Dakota, Montana, Wyoming).
* **Impact:** There is a **200-mile gap** between fast chargers in these regions, making non-Tesla EV travel nearly impossible.
* **Recommendation:** Federal NEVI grants must prioritize "In-Fill" stations in these corridors rather than oversaturating coastal cities.

### 3. The "Connector War" Market Share

* **Finding:** Despite federal pushes for the CCS standard, **Tesla's NACS connector controls ~60%** of the fast-charging market.
* **Impact:** The market has tipped. Manufacturers switching to NACS (Ford, GM) are making a data-backed decision to access the dominant infrastructure.

---

## 🛠️ Technical Approach

### 1. Data Engineering (Python & Pandas)

The raw dataset contained 70+ columns with significant noise. I wrote a Python script to:

* **Filter Dimensions:** Reduced dataset to 8 key attributes (Location, Network, Status, Connectors).
* **Handle Missing Data:** Imputed "Non-Networked" for null `EV Network` values to prevent data loss.
* **Logic Grouping:** Categorized 30+ messy connector types (e.g., `J1772COMBO`, `CHADEMO J1772`) into 3 strategic groups: **Tesla (NACS)**, **Standard (CCS)**, and **Legacy**.
* **Speed Classification:** Created a logic filter to separate **Level 2 (Slow)** chargers from **DC Fast (Rapid)** chargers to ensure fair market comparison.

### 2. Visualization Strategy (Tableau)

* **Density Mapping:** Used geospatial heatmaps to visually isolate "Charging Deserts" rather than standard point maps.
* **Calculated Fields:** Engineered a `Reliability Score` KPI: `COUNT(Active Stations) / TOTAL(Stations)`.
* **Interactive Slicers:** Built Global Filters allowing users to drill down by **State** and **Network** instantly across all charts.

---

## 📂 Files in this Repository

```text
├── alt_fuel_stations.csv      # Raw NREL dataset (Source file)
├── Cleaned_EV_Data.csv        # The processed CSV used for Tableau
├── cleanEvData.py             # Python script for ETL process
├── dashboard_screenshot.png   # Visual preview of the dashboard
└── README.md                  # Project documentation
```

## 🚀 How to Run the Python Script

If you want to reproduce the data cleaning steps:

1. Ensure you have Python and Pandas installed:

   ```bash
   pip install pandas
   ```

2. Open your terminal in this folder.

3. Run the script:

   ```bash
   python cleanEvData.py
   ```

---

## 👤 Author

**Moeez Ahmed**

**Data Source:** National Renewable Energy Laboratory (NREL) - Alternative Fuel Stations Database.
