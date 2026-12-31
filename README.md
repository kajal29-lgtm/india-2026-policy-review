# India 2026: Growth, Diplomacy & Friction

A primary-data year-end review across **8 policy, economic, and strategic spheres**, built from official 2026 releases (PIB, MoSPI, RBI, MNRE, MeitY, MoD, Union Budget FY26–27) alongside EU Commission, SIPRI, UN SDSN, CSEP, CEEW, and WRI references.

> **New here? Start with [`CHART_GUIDE.md`](CHART_GUIDE.md)** — it explains exactly what each of the 8 charts plots, what the colors and axes mean, the economic/diplomatic takeaway, and the key comparability caveat for every graph.

## What's Inside

- **`CHART_GUIDE.md`** — Detailed chart-by-chart reading guide for all 8 charts (`chart1_trade.png` – `chart8_sdgs.png`).
- **`carousel/India_2026_Strategic_Review_v3.pdf`** — 12-slide LinkedIn PDF carousel (1080×1350 px).
- **`data/india_2026_all_spheres.csv`** — 44-row verified indicator dataset covering all 8 spheres with prior/current values, periods, agencies, and source URLs.
- **`data/india_2026_all_spheres.xlsx`** — 5-tab workbook:
  1. `Indicators` (live Excel formulas for absolute & % change)
  2. `Sphere_Summary` (dynamic `COUNTIF` rollup + core 2026 narrative)
  3. `Defence_Budget_Split` (MoD FY27 BE component breakdown totaling 100.00%)
  4. `Data_Caveats` (base-year, status, and estimate rules)
  5. `Hurdles_2027` (six concrete 2027 pressures and metrics to watch)
- **`charts/chart1_trade.png` – `chart8_sdgs.png`** — High-resolution (220 DPI) matplotlib charts in a unified Oxblood–Copper analogous palette.
- **`analyze_v3.py`** — Rebuilds the 5-tab Excel workbook and all 8 charts from the CSV.
- **`build_carousel_v3.py`** — Builds the 12-slide HTML and prints the PDF via headless Chrome.
- **`linkedin_caption_v3.md`** — Ready-to-post caption + pinned first-comment notes.

## Slide-to-Data Index

| Slide | Sphere | Chart File | Key 2026 Takeaway |
| :--- | :--- | :--- | :--- |
| 03 | Trade & Economic Diplomacy | `charts/chart1_trade.png` | FY26 exports hit $862.8B; Apr–Nov FY27 rose +15.3% YoY to $645.07B; EU, UK & NZ FTAs counter unresolved 50% US tariff pressure. |
| 04 | Neighbourhood & Diplomacy | `charts/chart2_neighbourhood.png` | MEA FY27 BE ₹22,119 cr; Nepal & Sri Lanka rose while Bangladesh BE fell 50% (₹120 → ₹60 cr) and Chabahar was omitted (₹0 BE). |
| 05 | Defence & Security | `charts/chart3_defence.png` | MoD FY27 BE ₹7.85 lakh cr (+15.2%); exports jumped +62.7% to ₹38,424 cr, yet pay & pensions lock up 48.2% and SIPRI ranks India #2 arms importer. |
| 06 | Macro & Monetary Policy | `charts/chart4_macro.png` | Q2 FY27 real GDP +7.9% (2022–23 base) vs. 1.2% primary GVA; RBI tightened repo 5.25% → 5.50% → 6.00% on Dec 4, 2026. |
| 07 | Tech, Chips & AI | `charts/chart5_tech.png` | Electronics production ₹13.11L cr & exports ₹4.24L cr (3rd largest); Semicon 2.0 approved at ₹1.275L cr; AIKosh 16,250+ datasets. |
| 08 | Energy & Climate | `charts/chart6_energy.png` | RE reached 309.7 GW (+51.7 GW Jan–Nov 2026), yet battery storage sits at 9.3 GWh vs. ~400 GWh long-run need and H1 LPG use dipped ~8% YoY. |
| 09 | Law, Women & Care | `charts/chart7_care.png` | 107th Amendment (Dec 12) + Four Labour Codes rollout, vs. 25.9% urban female LFPR (PLFS Oct 2026 CWS) and 140 min/day unpaid care (TUS 2024). |
| 10 | SDGs & Climate Finance | `charts/chart8_sdgs.png` | NITI Composite 71 (SDG 7: 96; SDG 13: 67; SDG 5: 49 sole Aspirant) vs. UN SDSN SDR 2026 rank 94/169 (score 68.3); COP31 grant gap. |

## Key Comparability Caveats

- **Base-year break (Feb 2026):** GDP, CPI, and IIP shifted to the **2022–23** base year. Do not splice directly with old 2011–12 headlines.
- **RBI MPC:** Circular `2026-27/322` records repo at **6.00%** (SDF 5.75%, MSF 6.25%, *calibrated tightening*). Vote split is omitted intentionally.
- **Budget Estimates vs. Actuals:** Neighbourhood & MoD FY27 numbers are **Budget Estimates (BE)**, not final outlays. Bangladesh FY26 RE fell to ₹34.48 cr. Bhutan FY26 BE is omitted where unverified in the primary extract.
- **Labour Status:** Monthly PLFS Oct 2026 uses **Current Weekly Status (CWS, 15+)** — distinct from annual Usual Status.
- **SDG Editions & Benchmarks:** NITI SDG India Index **2023–24** is the latest edition published as of Dec 2026. UN SDSN SDR 2026 applies global sustainability thresholds rather than domestic scheme milestones.
- **Estimates:** PMUY FY24–25 average refills (~4.47) is an estimate vs. the 9-refill subsidy cap. CSEP's ~400 GWh BESS figure is a long-run benchmark.

## Reproduce Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandas numpy matplotlib openpyxl

python analyze_v3.py
python build_carousel_v3.py   # requires Google Chrome installed for headless PDF export
```

*Corrections, source updates, or nuances are always welcome via GitHub issues or comments.*
