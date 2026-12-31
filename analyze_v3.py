"""
India 2026: Growth, Diplomacy & Friction — v3 Cohesive Family-Color Charts & Excel
Palette modeled directly on the user's Oxblood Espresso / Mahogany Wine / Warm Copper reference:
  - Chart card background: Soft Alabaster (#F7F1EC) to pop cleanly inside dark #271114 slides
  - Analogous color family ONLY (no jarring blues/greens):
      OXBLOOD  = #2E1318 (deepest anchor / ink)
      WINE     = #5E1F2A (primary dark series)
      ROSEWOOD = #8C2E39 (secondary mid-dark series)
      CORAL    = #C94D43 (decline / shock / risk)
      COPPER   = #DF8B50 (primary highlight / gain)
      APRICOT  = #E9AE7E (light warm comparison series)
      SAND     = #CDB5A3 (neutral baseline / target)
"""

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CHART_DIR = BASE_DIR / "charts"
CHART_DIR.mkdir(parents=True, exist_ok=True)

ALABASTER = "#F7F1EC"
OXBLOOD = "#2E1318"
INK = "#2B1417"
MUTED = "#6E5254"
GRID = "#E5D8CE"
WINE = "#5E1F2A"
ROSEWOOD = "#8C2E39"
CORAL = "#C94D43"
COPPER = "#DF8B50"
APRICOT = "#E9AE7E"
SAND = "#CBB5A4"
PALE_PEACH = "#F0E2D4"

plt.rcParams.update({
    "figure.facecolor": ALABASTER,
    "axes.facecolor": ALABASTER,
    "axes.edgecolor": GRID,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "text.color": INK,
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def build_excel(df: pd.DataFrame):
    wb = Workbook()
    wine_fill = PatternFill("solid", fgColor="3B161B")
    zebra = PatternFill("solid", fgColor="F5EDE6")
    hfont = Font(bold=True, color="FAF6F2", name="Calibri", size=10)
    thin = Side(style="thin", color="E5D8CE")
    bdr = Border(left=thin, right=thin, top=thin, bottom=thin)

    def style_header(ws, n_cols):
        for col in range(1, n_cols + 1):
            cell = ws.cell(row=1, column=col)
            cell.fill = wine_fill
            cell.font = hfont
            cell.border = bdr
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.row_dimensions[1].height = 24
        ws.freeze_panes = "A2"

    ws = wb.active
    ws.title = "Indicators"
    headers = ["Sphere", "Metric", "Unit", "Prior_Value", "Current_Value", "Abs_Change", "Pct_Change", "Period", "Source_Agency", "Source_URL"]
    ws.append(headers)
    style_header(ws, len(headers))

    for i, r in df.iterrows():
        rn = i + 2
        pv = None if pd.isna(r["prior_value"]) else float(r["prior_value"])
        cv = None if pd.isna(r["current_value"]) else float(r["current_value"])
        ws.append([
            r["sphere"], r["metric"], r["unit"], pv, cv,
            f'=IF(OR(D{rn}="",E{rn}=""),"",E{rn}-D{rn})',
            f'=IF(OR(D{rn}="",E{rn}="",D{rn}=0),"",(E{rn}-D{rn})/ABS(D{rn}))',
            r["period"], r["source_agency"], r["source_url"],
        ])
        for col in range(1, len(headers) + 1):
            cell = ws.cell(row=rn, column=col)
            cell.border = bdr
            cell.font = Font(name="Calibri", size=9.5, color="2B1417")
            if rn % 2 == 1:
                cell.fill = zebra
        ws.cell(row=rn, column=4).number_format = "#,##0.00"
        ws.cell(row=rn, column=5).number_format = "#,##0.00"
        ws.cell(row=rn, column=6).number_format = "+#,##0.00;-#,##0.00;0.00"
        ws.cell(row=rn, column=7).number_format = "+0.0%;-0.0%;0.0%"
    for col_i, w in enumerate([15, 34, 13, 13, 13, 13, 12, 26, 26, 48], start=1):
        ws.column_dimensions[get_column_letter(col_i)].width = w

    # Tab 2: Sphere_Summary
    ws2 = wb.create_sheet("Sphere_Summary")
    ws2.append(["Sphere", "Metrics_Tracked", "Core_2026_Story"])
    style_header(ws2, 3)
    spheres = [
        ("Trade", "Record $862.8B exports + EU/UK/NZ FTAs counter US 50% tariff shock."),
        ("Neighbourhood", "MEA FY27 BE ₹22,119 cr; Bhutan/Nepal/SL rise, Bangladesh cut 50%, Chabahar omitted."),
        ("Defence", "₹7.85L cr MoD budget (+15.2%); exports +62.7% to ₹38,424 cr; 2nd-largest arms importer."),
        ("Macro", "Q2 FY27 GDP 7.9% vs 1.2% Primary GVA; 2022–23 base year; RBI hiked to 6.00%."),
        ("Tech", "Electronics 3rd-largest export (₹4.24L cr); Semicon 2.0 (₹1.275L cr); AI Impact Summit."),
        ("Energy", "309.7 GW RE (+51.69 GW YTD) vs 9.3 GWh storage & −8% H1 LPG dip."),
        ("Care", "107th Amendment & Labour Codes vs 25.9% urban female LFPR & 140m unpaid care."),
        ("SDGs", "NITI SDG 7 (96) & 13 (67) vs SDG 5 (49); UN SDSN rank 94/169; COP31 grant gap."),
    ]
    for idx, (sp, st) in enumerate(spheres, start=2):
        ws2.append([sp, f'=COUNTIF(Indicators!$A$2:$A$50,A{idx})', st])
        for col in range(1, 4):
            ws2.cell(row=idx, column=col).border = bdr
    for col_i, w in enumerate([16, 16, 78], start=1):
        ws2.column_dimensions[get_column_letter(col_i)].width = w

    # Tab 3: Defence_Split
    ws3 = wb.create_sheet("Defence_Budget_Split")
    ws3.append(["Component", "Share_Pct", "Note"])
    style_header(ws3, 3)
    for idx, (nm, sh, nt) in enumerate([
        ("Capital Outlay", 27.95, "₹2.19 lakh cr (acquisition ₹1.85L cr; ~75% domestic)"),
        ("Pay & Allowances", 26.40, "Committed revenue spend"),
        ("Defence Pensions", 21.84, "₹1.71 lakh cr; 34 lakh+ pensioners"),
        ("Sustenance & Operations", 20.17, "Readiness, fuel, spares & maintenance"),
        ("Civil Organisations", 3.64, "MoD civil establishments"),
    ], start=2):
        ws3.append([nm, sh, nt])
        for col in range(1, 4):
            ws3.cell(row=idx, column=col).border = bdr
    ws3.append(["TOTAL", "=SUM(B2:B6)", "Total MoD FY27 BE = ₹7.85 lakh cr"])
    ws3.cell(row=7, column=1).font = Font(bold=True)
    ws3.cell(row=7, column=2).font = Font(bold=True)
    for col_i, w in enumerate([26, 12, 54], start=1):
        ws3.column_dimensions[get_column_letter(col_i)].width = w

    # Tab 4: Data_Caveats
    ws4 = wb.create_sheet("Data_Caveats")
    ws4.append(["Sphere", "Caveat_or_Comparability_Rule"])
    style_header(ws4, 2)
    for idx, (sp, cv) in enumerate([
        ("Macro", "GDP, CPI, and IIP moved to the 2022–23 base year in Feb 2026; do not splice directly with old 2011–12 headlines."),
        ("Macro", "RBI MPC circular 2026-27/322 records 6.00% repo (SDF 5.75%, MSF 6.25%, calibrated tightening); vote split intentionally omitted."),
        ("Neighbourhood", "All FY27 figures are Budget Estimates (BE), not actuals; Bangladesh FY26 RE fell to ₹34.48 cr; Bhutan FY26 BE omitted."),
        ("Defence", "FY27 MoD budget components sum to 100.00% (displayed rounded to 1 decimal in chart); exports are FY25–26 actuals vs 2029 target."),
        ("Energy", "PMUY 2024–25 avg. refills (~4.47) is an estimate; CSEP ~400 GWh storage need is a long-run benchmark vs Jun 2026 installed 9.3 GWh."),
        ("Care", "Monthly PLFS Oct 2026 uses Current Weekly Status (CWS, 15+), distinct from annual Usual Status (PS+SS)."),
        ("SDGs", "NITI SDG India Index 2023–24 is the latest edition published as of Dec 2026; UN SDSN SDR 2026 uses global thresholds, not domestic schemes."),
    ], start=2):
        ws4.append([sp, cv])
        for col in range(1, 3):
            c = ws4.cell(row=idx, column=col)
            c.border = bdr
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws4.column_dimensions["A"].width = 16
    ws4.column_dimensions["B"].width = 96

    # Tab 5: Hurdles_2027
    ws5 = wb.create_sheet("Hurdles_2027")
    ws5.append(["Sphere", "2027_Pressure_or_Aftermath", "Metric_to_Watch"])
    style_header(ws5, 3)
    for idx, (sp, pr, mw) in enumerate([
        ("Trade & Exports", "Unresolved US 50% tariff impasse; turning EU & UK FTAs into real access past non-tariff rules.", "Non-oil US & EU export share (monthly)"),
        ("Neighbourhood", "Managing H2 2026 LAC/Arunachal friction alongside Xi thaw; Dhaka reset & Chabahar gap.", "MEA FY27 Revised vs. Budget Estimates"),
        ("Defence", "Converting capital outlay into delivered domestic systems — easing #2 global importer reliance.", "Private export share & capex spend"),
        ("Macro & Fiscal", "Balancing 6.00% repo & 1.2% primary GVA with 8th Pay Commission pressure (~May 2027 report).", "Food CPI, rabi output & FY28 deficit"),
        ("Energy & Climate", "Closing the 9.3 GWh storage gap, protecting kitchens from LPG shocks, funding post-COP31 adaptation.", "BESS tenders & PMUY refill rate"),
        ("Labour, Tech & Care", "Extending Labour Codes to informal workers, easing the 140m care gap, AI-era skilling.", "Urban FLFPR & FY28 care outlay"),
    ], start=2):
        ws5.append([sp, pr, mw])
        for col in range(1, 4):
            c = ws5.cell(row=idx, column=col)
            c.border = bdr
            c.alignment = Alignment(wrap_text=True, vertical="top")
    for col_i, w in enumerate([20, 66, 36], start=1):
        ws5.column_dimensions[get_column_letter(col_i)].width = w

    out = DATA_DIR / "india_2026_all_spheres.xlsx"
    wb.save(out)
    print("Saved Excel ->", out)


def chart1_trade():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.35), dpi=220, gridspec_kw={"width_ratios": [1.18, 1]})
    labels = ["Apr–Nov\nFY26", "Apr–Nov\nFY27", "Full Year\nFY26"]
    merch = [291.2, 350.85, 441.5]
    serv = [268.4, 294.21, 421.3]
    x = np.arange(3)
    ax1.bar(x, merch, width=0.52, color=WINE, edgecolor=OXBLOOD, linewidth=0.6, label="Merchandise", zorder=3)
    ax1.bar(x, serv, width=0.52, bottom=merch, color=COPPER, edgecolor=OXBLOOD, linewidth=0.6, label="Services", zorder=3)
    for i, t in enumerate([559.69, 645.07, 862.8]):
        lbl = f"${t:.1f}B" + ("\n(+15.3%)" if i == 1 else "")
        ax1.text(i, t + 18, lbl, ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=OXBLOOD)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=9.1, fontweight="bold")
    ax1.set_ylim(0, 1025)
    ax1.set_ylabel("USD Billion", fontsize=8.8, color=MUTED)
    ax1.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax1.legend(loc="upper left", frameon=False, fontsize=8.2)
    ax1.set_title("A. Merchandise + Services Exports", fontsize=10.2, fontweight="bold", pad=10, color=OXBLOOD)

    f_labels = ["EU cuts on\nIndia (lines)", "India cuts on\nEU (lines)", "India cuts on\nEU (value)"]
    vals = [90, 86, 93]
    cols = [COPPER, ROSEWOOD, WINE]
    y = np.arange(3)
    ax2.barh(y, vals, height=0.50, color=cols, edgecolor=OXBLOOD, linewidth=0.6, zorder=3)
    for i, v in enumerate(vals):
        ax2.text(v - 4, i, (">" if i == 0 else "") + f"{v}%", ha="right", va="center", fontsize=10, fontweight="bold", color=ALABASTER)
    ax2.set_yticks(y)
    ax2.set_yticklabels(f_labels, fontsize=8.8, fontweight="bold")
    ax2.set_xlim(0, 106)
    ax2.set_xlabel("% of Goods Tariff-Free", fontsize=8.8, color=MUTED)
    ax2.grid(axis="x", color=GRID, linewidth=0.7, zorder=0)
    ax2.set_title("B. EU–India FTA (€119B Goods)", fontsize=10.2, fontweight="bold", pad=10, color=OXBLOOD)

    plt.subplots_adjust(left=0.08, right=0.97, top=0.84, bottom=0.17, wspace=0.38)
    fig.savefig(CHART_DIR / "chart1_trade.png", dpi=220, facecolor=ALABASTER)
    plt.close(fig)


def chart2_neighbourhood():
    fig, ax = plt.subplots(figsize=(9.4, 4.35), dpi=220)
    countries = ["Chabahar\n(omitted)", "Bangladesh\n(↓ from ₹120)", "Afghanistan\n(↑ from ₹100)", "Myanmar\n(↓ from ₹350)",
                 "Sri Lanka\n(↑ from ₹300)", "Maldives\n(↓ from ₹600)", "Nepal\n(↑ from ₹700)", "Bhutan\n(largest share)"]
    vals = [0, 60, 150, 300, 400, 550, 800, 2288.56]
    # Monochromatic warm-family encoding: cuts = coral/sand, increases = copper, top anchor = wine
    cols = [CORAL, CORAL, COPPER, SAND, COPPER, SAND, COPPER, WINE]
    y = np.arange(len(countries))
    ax.barh(y, vals, height=0.58, color=cols, edgecolor=OXBLOOD, linewidth=0.5, zorder=3)
    ax.grid(axis="x", color=GRID, linewidth=0.7, zorder=0)
    for i, v in enumerate(vals):
        txt = "₹0 (omitted)" if v == 0 else f"₹{v:,.0f} cr"
        ax.text(v + 38, i, txt, va="center", ha="left", fontsize=8.8, fontweight="bold",
                color=CORAL if v in (0, 60) else OXBLOOD)
    ax.set_yticks(y)
    ax.set_yticklabels(countries, fontsize=8.5, fontweight="bold")
    ax.set_xlim(0, 2760)
    ax.set_xlabel("FY 2026–27 Budget Estimate (₹ Crore)  •  Copper = ↑ vs FY26 BE  |  Sand/Coral = ↓ or ₹0", fontsize=8.5, color=MUTED, labelpad=7)
    ax.set_title("MEA Neighbourhood & Regional Aid — FY 2026–27 BE (Total MEA: ₹22,119 cr)", fontsize=10.3, fontweight="bold", pad=10, color=OXBLOOD)
    plt.subplots_adjust(left=0.17, right=0.96, top=0.86, bottom=0.17)
    fig.savefig(CHART_DIR / "chart2_neighbourhood.png", dpi=220, facecolor=ALABASTER)
    plt.close(fig)


def chart3_defence():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.35), dpi=220, gridspec_kw={"width_ratios": [1.18, 1]})
    parts = ["Civil Orgs", "Sustenance\n& Ops", "Defence\nPensions", "Pay &\nAllowances", "Capital\nOutlay"]
    shares = [3.64, 20.17, 21.84, 26.40, 27.95]
    # Gradient shades inside the exact oxblood -> copper family!
    cols = [SAND, APRICOT, CORAL, ROSEWOOD, WINE]
    y = np.arange(len(parts))
    ax1.barh(y, shares, height=0.58, color=cols, edgecolor=OXBLOOD, linewidth=0.5, zorder=3)
    for i, s in enumerate(shares):
        ax1.text(s + 0.6, i, f"{s:.1f}%", va="center", ha="left", fontsize=9, fontweight="bold", color=OXBLOOD)
    ax1.set_yticks(y)
    ax1.set_yticklabels(parts, fontsize=8.7, fontweight="bold")
    ax1.set_xlim(0, 35.5)
    ax1.set_xlabel("% of ₹7.85 Lakh Cr MoD Budget", fontsize=8.8, color=MUTED)
    ax1.grid(axis="x", color=GRID, linewidth=0.7, zorder=0)
    ax1.set_title("A. FY27 MoD Budget Composition", fontsize=10.2, fontweight="bold", pad=10, color=OXBLOOD)

    ex_labels = ["FY24–25", "FY25–26\n(+62.7%)", "2029\nTarget"]
    ex_vals = [23622, 38424, 50000]
    ex_cols = [SAND, COPPER, PALE_PEACH]
    ax2.bar([0, 1, 2], ex_vals, width=0.54, color=ex_cols, edgecolor=OXBLOOD, linewidth=0.7, zorder=3)
    for i, v in enumerate(ex_vals):
        ax2.text(i, v + 1300, f"₹{v:,.0f}\ncr", ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=OXBLOOD)
    ax2.set_xticks([0, 1, 2])
    ax2.set_xticklabels(ex_labels, fontsize=9, fontweight="bold")
    ax2.set_ylim(0, 62000)
    ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda val, _: f"{int(val):,}"))
    ax2.set_ylabel("₹ Crore", fontsize=8.8, color=MUTED)
    ax2.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax2.set_title("B. Exports Reaching 80+ Countries", fontsize=10.2, fontweight="bold", pad=10, color=OXBLOOD)

    plt.subplots_adjust(left=0.14, right=0.97, top=0.84, bottom=0.17, wspace=0.31)
    fig.savefig(CHART_DIR / "chart3_defence.png", dpi=220, facecolor=ALABASTER)
    plt.close(fig)


def chart4_macro():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.35), dpi=220, gridspec_kw={"width_ratios": [1.18, 1]})
    labels = ["Primary\n(Agri)", "Overall\nGVA", "Tertiary\n(Services)", "Secondary\n(Mfg/Constr.)"]
    vals = [1.2, 7.8, 8.8, 9.6]
    cols = [CORAL, SAND, COPPER, WINE]
    y = np.arange(4)
    ax1.barh(y, vals, height=0.56, color=cols, edgecolor=OXBLOOD, linewidth=0.6, zorder=3)
    ax1.axvline(7.9, color=OXBLOOD, linestyle="--", linewidth=1.0, zorder=4)
    ax1.text(7.95, 3.44, "GDP: 7.9%", fontsize=8.2, fontweight="bold", color=OXBLOOD)
    for i, v in enumerate(vals):
        ax1.text(v + 0.2, i, f"{v:.1f}%", va="center", ha="left", fontsize=9.8, fontweight="bold", color=OXBLOOD)
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=8.7, fontweight="bold")
    ax1.set_xlim(0, 11.4)
    ax1.set_ylim(-0.55, 3.72)
    ax1.set_xlabel("YoY Growth %, Constant Prices (2022–23 base)", fontsize=8.4, color=MUTED)
    ax1.grid(axis="x", color=GRID, linewidth=0.7, zorder=0)
    ax1.set_title("A. Q2 FY27 Real GVA by Sector", fontsize=10.2, fontweight="bold", pad=10, color=OXBLOOD)

    r_labels = ["Mid-2026\n(4 holds)", "Oct 7,\n2026", "Dec 4,\n2026"]
    r_vals = [5.25, 5.50, 6.00]
    ax2.plot([0, 1, 2], r_vals, color=ROSEWOOD, linewidth=3.0, marker="o", markersize=10,
             markerfacecolor=COPPER, markeredgecolor=OXBLOOD, markeredgewidth=1.4, zorder=4)
    ax2.fill_between([0, 1, 2], 4.8, r_vals, color=COPPER, alpha=0.14, zorder=1)
    for i, v in enumerate(r_vals):
        ax2.text(i, v + 0.09, f"{v:.2f}%", ha="center", va="bottom", fontsize=9.4, fontweight="bold",
                 color=ROSEWOOD if i == 2 else OXBLOOD)
    ax2.annotate("+50 bps\n(tightening)", xy=(1.55, 5.79), xytext=(0.72, 6.13),
                 fontsize=7.8, fontweight="bold", color=ROSEWOOD,
                 arrowprops=dict(arrowstyle="->", color=ROSEWOOD, lw=1.1, connectionstyle="arc3,rad=-0.12"))
    ax2.set_xticks([0, 1, 2])
    ax2.set_xticklabels(r_labels, fontsize=8.7, fontweight="bold")
    ax2.set_xlim(-0.35, 2.34)
    ax2.set_ylim(4.8, 6.48)
    ax2.set_ylabel("Policy Repo Rate (%)", fontsize=8.8, color=MUTED)
    ax2.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax2.set_title("B. RBI Tightening Pivot (2026)", fontsize=10.2, fontweight="bold", pad=10, color=OXBLOOD)

    plt.subplots_adjust(left=0.14, right=0.97, top=0.84, bottom=0.17, wspace=0.31)
    fig.savefig(CHART_DIR / "chart4_macro.png", dpi=220, facecolor=ALABASTER)
    plt.close(fig)


def chart5_tech():
    fig, ax = plt.subplots(figsize=(9.4, 3.85), dpi=220)
    items = ["Semicon 2.0\nCabinet Outlay", "Electronics Exports\n(3rd largest category)", "Electronics Production\n(2026 est.)"]
    vals = [1.275, 4.24, 13.11]
    cols = [APRICOT, COPPER, WINE]
    y = np.arange(3)
    ax.barh(y, vals, height=0.52, color=cols, edgecolor=OXBLOOD, linewidth=0.6, zorder=3)
    for i, v in enumerate(vals):
        ax.text(v + 0.25, i, f"₹{v:.2f} lakh cr" if i != 0 else "₹1.275 lakh cr",
                va="center", ha="left", fontsize=10.1, fontweight="bold", color=OXBLOOD)
    ax.set_yticks(y)
    ax.set_yticklabels(items, fontsize=9.2, fontweight="bold")
    ax.set_xlim(0, 16.5)
    ax.set_xlabel("₹ Lakh Crore  (MeitY Year-End Review, Dec 22, 2026)", fontsize=8.8, color=MUTED, labelpad=7)
    ax.grid(axis="x", color=GRID, linewidth=0.7, zorder=0)
    ax.set_title("India's 2026 Electronics & Semiconductor Scale-Up", fontsize=10.4, fontweight="bold", pad=10, color=OXBLOOD)
    plt.subplots_adjust(left=0.20, right=0.96, top=0.85, bottom=0.20)
    fig.savefig(CHART_DIR / "chart5_tech.png", dpi=220, facecolor=ALABASTER)
    plt.close(fig)


def chart6_energy():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.35), dpi=220)
    cats = ["Total RE", "Solar", "Wind"]
    n25 = [253.96, 132.85, 53.99]
    n26 = [309.70, 180.54, 59.77]
    x = np.arange(3)
    w = 0.34
    ax1.bar(x - w/2, n25, width=w, color=SAND, edgecolor=OXBLOOD, linewidth=0.6, label="Nov 2025", zorder=3)
    ax1.bar(x + w/2, n26, width=w, color=COPPER, edgecolor=OXBLOOD, linewidth=0.6, label="Nov 2026", zorder=3)
    for i in range(3):
        ax1.text(x[i] + w/2, n26[i] + 6, f"{n26[i]:.1f}", ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=WINE)
    ax1.axhline(300, color=WINE, linestyle=":", linewidth=1.2)
    ax1.set_xticks(x)
    ax1.set_xticklabels(cats, fontsize=9.5, fontweight="bold")
    ax1.set_ylim(0, 365)
    ax1.set_ylabel("GW Installed", fontsize=8.8, color=MUTED)
    ax1.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax1.legend(loc="upper right", frameon=False, fontsize=8.2)
    ax1.set_title("A. Renewable Capacity (300 GW Jul ’26)", fontsize=10.1, fontweight="bold", pad=10, color=OXBLOOD)

    s_lbl = ["Installed\n(Jun 2026)", "Est. Long-Run\nNeed (CSEP)"]
    ax2.bar([0, 1], [9.3, 400.0], width=0.52, color=[CORAL, PALE_PEACH], edgecolor=OXBLOOD, linewidth=0.7, zorder=3)
    ax2.text(0, 22, "9.3 GWh\n(2.3%)", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=CORAL)
    ax2.text(1, 412, "~400 GWh", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=OXBLOOD)
    ax2.text(0.0, 255, "H1 2026:\nLPG use −8% YoY\n(Hormuz shock)", ha="center", va="center",
             fontsize=7.8, fontweight="bold", color=CORAL,
             bbox=dict(boxstyle="round,pad=0.34", facecolor=ALABASTER, edgecolor=CORAL, linewidth=0.8))
    ax2.set_xticks([0, 1])
    ax2.set_xticklabels(s_lbl, fontsize=8.9, fontweight="bold")
    ax2.set_ylim(0, 480)
    ax2.set_ylabel("GWh", fontsize=8.8, color=MUTED)
    ax2.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax2.set_title("B. Storage Gap & Cooking Fuel Shock", fontsize=10.1, fontweight="bold", pad=10, color=OXBLOOD)

    plt.subplots_adjust(left=0.09, right=0.97, top=0.84, bottom=0.17, wspace=0.28)
    fig.savefig(CHART_DIR / "chart6_energy.png", dpi=220, facecolor=ALABASTER)
    plt.close(fig)


def chart7_care():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.35), dpi=220)
    x = np.arange(2)
    w = 0.34
    ax1.bar(x - w/2, [78.7, 75.2], width=w, color=SAND, edgecolor=OXBLOOD, linewidth=0.6, label="Male (15+)", zorder=3)
    ax1.bar(x + w/2, [39.5, 25.9], width=w, color=WINE, edgecolor=OXBLOOD, linewidth=0.6, label="Female (15+)", zorder=3)
    for i, (m, f) in enumerate([(78.7, 39.5), (75.2, 25.9)]):
        ax1.text(x[i] - w/2, m + 1.8, f"{m:.1f}%", ha="center", fontsize=8.6, fontweight="bold", color=MUTED)
        ax1.text(x[i] + w/2, f + 1.8, f"{f:.1f}%", ha="center", fontsize=9.0, fontweight="bold", color=WINE)
    ax1.set_xticks(x)
    ax1.set_xticklabels(["Rural", "Urban"], fontsize=9.8, fontweight="bold")
    ax1.set_ylim(0, 96)
    ax1.set_ylabel("LFPR % (CWS, Oct 2026)", fontsize=8.8, color=MUTED)
    ax1.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax1.legend(loc="upper right", frameon=False, fontsize=8)
    ax1.set_title("A. Labour Force Participation", fontsize=10.2, fontweight="bold", pad=10, color=OXBLOOD)

    ax2.bar(x - w/2, [73, 137], width=w, color=APRICOT, edgecolor=OXBLOOD, linewidth=0.6, label="TUS 2019", zorder=3)
    ax2.bar(x + w/2, [74, 140], width=w, color=ROSEWOOD, edgecolor=OXBLOOD, linewidth=0.6, label="TUS 2024", zorder=3)
    for i, (a, b) in enumerate([(73, 74), (137, 140)]):
        ax2.text(x[i] - w/2, a + 3, f"{a}m", ha="center", fontsize=8.6, fontweight="bold", color=MUTED)
        ax2.text(x[i] + w/2, b + 3, f"{b}m", ha="center", fontsize=9.0, fontweight="bold", color=ROSEWOOD)
    ax2.set_xticks(x)
    ax2.set_xticklabels(["Men (15–59)", "Women (15–59)"], fontsize=9.2, fontweight="bold")
    ax2.set_ylim(0, 175)
    ax2.set_ylabel("Avg. Caregiving Min / Day", fontsize=8.8, color=MUTED)
    ax2.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax2.legend(loc="upper left", frameon=False, fontsize=8)
    ax2.set_title("B. Unpaid Caregiving Time", fontsize=10.2, fontweight="bold", pad=10, color=OXBLOOD)

    plt.subplots_adjust(left=0.09, right=0.97, top=0.84, bottom=0.17, wspace=0.28)
    fig.savefig(CHART_DIR / "chart7_care.png", dpi=220, facecolor=ALABASTER)
    plt.close(fig)


def chart8_sdgs():
    fig, ax = plt.subplots(figsize=(9.4, 3.9), dpi=220)
    labels = [
        "SDG 5: Gender Equality\n(Aspirant — lowest goal)",
        "SDG 13: Climate Action\n(UN SDSN: ‘decreasing’)",
        "UN SDSN 2026 Score\n(India rank: 94 / 169)",
        "NITI Composite Index\n(2023–24, latest)",
        "SDG 7: Clean Energy\n(PMUY: 4.47 / 9 refills)",
    ]
    vals = [49, 67, 68.3, 71, 96]
    cols = [CORAL, ROSEWOOD, APRICOT, SAND, WINE]
    y = np.arange(len(labels))
    ax.axvspan(0, 50, color=CORAL, alpha=0.08, zorder=0)
    ax.axvline(65, color=MUTED, linestyle="--", linewidth=0.9, zorder=1)
    ax.text(65.6, 4.44, "NITI Front Runner (65)", fontsize=7.6, color=MUTED, fontweight="bold")
    ax.barh(y, vals, height=0.56, color=cols, edgecolor=OXBLOOD, linewidth=0.6, zorder=3)
    for i, v in enumerate(vals):
        ax.text(v + 1.2, i, f"{v:g}", va="center", ha="left", fontsize=9.8, fontweight="bold", color=OXBLOOD)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.6, fontweight="bold")
    ax.set_xlim(0, 108)
    ax.set_ylim(-0.55, 4.68)
    ax.set_xlabel("Score out of 100 (NITI domestic targets vs. UN SDSN global thresholds)", fontsize=8.5, color=MUTED, labelpad=7)
    ax.grid(axis="x", color=GRID, linewidth=0.7, zorder=0)
    ax.set_title("Domestic Targets vs. Global Benchmarks — India’s SDG Snapshot", fontsize=10.3, fontweight="bold", pad=10, color=OXBLOOD)
    plt.subplots_adjust(left=0.25, right=0.96, top=0.86, bottom=0.19)
    fig.savefig(CHART_DIR / "chart8_sdgs.png", dpi=220, facecolor=ALABASTER)
    plt.close(fig)


if __name__ == "__main__":
    df = pd.read_csv(DATA_DIR / "india_2026_all_spheres.csv")
    build_excel(df)
    chart1_trade()
    chart2_neighbourhood()
    chart3_defence()
    chart4_macro()
    chart5_tech()
    chart6_energy()
    chart7_care()
    chart8_sdgs()
    print("Done! All v3 analogous-family charts + Excel workbook created cleanly.")
