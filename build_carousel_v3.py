"""
India 2026: Growth, Diplomacy & Friction — v3 LinkedIn Carousel PDF (12 slides, 1080x1350)
Built directly in the user's reference visual pattern:
  - Deep Oxblood-Espresso canvas (#261114) + Mahogany Wine elevated cards (#37171B)
  - Two-tone White + Warm Copper (#DF8B50) bold sans headlines + short underline accent
  - Soft Alabaster (#F7F1EC) rounded chart cards holding analogous-family graphs
  - Split KPI callout cards (+Copper / -Coral) & 4-step icon-ring arrow flows
  - Decorative dot-matrix accent grids & Raisina Hill warm-duotone cover photo
  - NO personal name repeated; NO unbuilt future promises.
"""

from pathlib import Path
import subprocess

BASE_DIR = Path(__file__).resolve().parent
CHART_DIR = BASE_DIR / "charts"
ASSET_DIR = BASE_DIR / "assets"
OUT_DIR = BASE_DIR / "carousel"
OUT_DIR.mkdir(parents=True, exist_ok=True)

HTML_PATH = OUT_DIR / "carousel_v3.html"
PDF_PATH = OUT_DIR / "India_2026_Strategic_Review_v3.pdf"

cover_img = (ASSET_DIR / "cover_raisina_hill.jpg").as_posix()
c = lambda name: (CHART_DIR / name).as_posix()

# Minimal crisp SVG dot-matrix accent
DOTS_SVG = """<svg class="dots" width="110" height="92" viewBox="0 0 110 92" fill="none" xmlns="http://www.w3.org/2000/svg">
  <g fill="#DF8B50" opacity="0.62">
    <circle cx="8" cy="8" r="2.6"/><circle cx="24" cy="8" r="2.6"/><circle cx="40" cy="8" r="2.6"/><circle cx="56" cy="8" r="2.6"/><circle cx="72" cy="8" r="2.6"/>
    <circle cx="8" cy="24" r="2.6"/><circle cx="24" cy="24" r="2.6"/><circle cx="40" cy="24" r="2.6"/><circle cx="56" cy="24" r="2.6"/><circle cx="72" cy="24" r="2.6"/>
    <circle cx="8" cy="40" r="2.6"/><circle cx="24" cy="40" r="2.6"/><circle cx="40" cy="40" r="2.6"/><circle cx="56" cy="40" r="2.6"/><circle cx="72" cy="40" r="2.6"/>
    <circle cx="40" cy="56" r="2.6"/><circle cx="56" cy="56" r="2.6"/><circle cx="72" cy="56" r="2.6"/><circle cx="88" cy="56" r="2.6"/><circle cx="102" cy="56" r="2.6"/>
    <circle cx="40" cy="72" r="2.6"/><circle cx="56" cy="72" r="2.6"/><circle cx="72" cy="72" r="2.6"/><circle cx="88" cy="72" r="2.6"/><circle cx="102" cy="72" r="2.6"/>
    <circle cx="40" cy="86" r="2.6"/><circle cx="56" cy="86" r="2.6"/><circle cx="72" cy="86" r="2.6"/><circle cx="88" cy="86" r="2.6"/><circle cx="102" cy="86" r="2.6"/>
  </g>
</svg>"""

# Clean minimal inline SVG icons inside dark rings
ICON_GLOBE = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="#FAF6F2" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'
ICON_UP = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="#DF8B50" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/></svg>'
ICON_DOWN = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="#C94D43" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7l6 6 4-4 8 8"/><path d="M15 17h6v-6"/></svg>'
ICON_SHIELD = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="#FAF6F2" stroke-width="1.8" stroke-linejoin="round"><path d="M12 3l8 3.5V12c0 4.8-3.4 8-8 9-4.6-1-8-4.2-8-9V6.5L12 3z"/></svg>'
ICON_BOLT = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="#FAF6F2" stroke-width="1.8" stroke-linejoin="round"><path d="M13 2L4 14h7l-1 8 9-12h-7l1-8z"/></svg>'
ICON_CHIP = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="#FAF6F2" stroke-width="1.8"><rect x="7" y="7" width="10" height="10" rx="1.5"/><path d="M9 3v4M15 3v4M9 17v4M15 17v4M3 9h4M3 15h4M17 9h4M17 15h4"/></svg>'
ICON_SCALE = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="#FAF6F2" stroke-width="1.8" stroke-linecap="round"><path d="M12 4v16M5 7h14M7 7l-3 7h6L7 7zm10 0l-3 7h6l-3-7zM8 20h8"/></svg>'
ICON_CHART = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="#FAF6F2" stroke-width="1.8" stroke-linecap="round"><path d="M4 19h16M7 16v-5M12 16V7M17 16v-3"/></svg>'
ICON_FLAG = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="#FAF6F2" stroke-width="1.8" stroke-linejoin="round"><path d="M5 21V4m0 0h11l-2 4 2 4H5"/></svg>'

ARROW = '<span class="arr">&rarr;</span>'

def flow_strip(title, steps):
    """steps = list of 4 tuples: (icon_svg, heading, subline)"""
    items = []
    for idx, (ico, h, s) in enumerate(steps):
        items.append(f"""
        <div class="f-step">
          <div class="f-ring">{ico}</div>
          <div class="f-h">{h}</div>
          <div class="f-s">{s}</div>
        </div>""")
        if idx < len(steps) - 1:
            items.append(f'<div class="f-arrow">{ARROW}</div>')
    return f"""
    <div class="flow-card">
      <div class="flow-title">{title}</div>
      <div class="flow-row">{''.join(items)}</div>
    </div>"""

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>India 2026: Growth, Diplomacy &amp; Friction</title>
<style>
  @page {{
    size: 1080px 1350px;
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}
  body {{
    font-family: "Liberation Sans", "DejaVu Sans", Arial, sans-serif;
    background: #261114;
    color: #FAF6F2;
  }}
  .slide {{
    width: 1080px;
    height: 1350px;
    background: #261114;
    padding: 58px 66px 50px 66px;
    position: relative;
    display: flex;
    flex-direction: column;
    page-break-after: always;
    overflow: hidden;
  }}
  .slide:last-child {{
    page-break-after: auto;
  }}
  .slide.cover {{
    padding: 0;
  }}
  .dots {{
    position: absolute;
    top: 108px;
    right: 66px;
    pointer-events: none;
  }}
  .kicker {{
    font-size: 16px;
    font-weight: 700;
    letter-spacing: 0.22em;
    color: #E7D5C7;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .kicker .pg {{
    font-family: "Liberation Mono", monospace;
    letter-spacing: 0.08em;
    color: #DF8B50;
  }}
  .h-white {{
    margin-top: 22px;
    font-size: 62px;
    line-height: 1.03;
    font-weight: 800;
    color: #FAF6F2;
    letter-spacing: -0.028em;
    max-width: 820px;
  }}
  .h-copper {{
    font-size: 62px;
    line-height: 1.04;
    font-weight: 800;
    color: #DF8B50;
    letter-spacing: -0.028em;
    max-width: 840px;
  }}
  .sub {{
    margin-top: 16px;
    font-size: 22.5px;
    line-height: 1.4;
    color: #DECFC3;
    max-width: 880px;
  }}
  .accent-bar {{
    width: 78px;
    height: 4px;
    background: #DF8B50;
    margin-top: 18px;
    border-radius: 2px;
  }}

  /* Cover */
  .cover-img-wrap {{
    width: 1080px;
    height: 585px;
    position: relative;
    overflow: hidden;
    border-bottom: 4px solid #DF8B50;
  }}
  .cover-img-wrap img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center 46%;
    filter: contrast(1.06) sepia(0.28) saturate(0.85) brightness(0.82);
  }}
  .cover-scrim {{
    position: absolute;
    inset: 0;
    background: linear-gradient(to bottom, rgba(38,17,20,0.68) 0%, rgba(38,17,20,0.18) 45%, rgba(38,17,20,0.92) 100%);
  }}
  .cover-top {{
    position: absolute;
    top: 44px;
    left: 66px;
    right: 66px;
    display: flex;
    justify-content: space-between;
    font-size: 16px;
    letter-spacing: 0.2em;
    font-weight: 700;
    color: #F4E8DE;
  }}
  .cover-body {{
    flex: 1;
    padding: 58px 66px 50px 66px;
    display: flex;
    flex-direction: column;
    position: relative;
  }}
  .cover-tags {{
    margin-top: 44px;
    padding-top: 22px;
    border-top: 1px solid rgba(223,139,80,0.42);
    display: flex;
    justify-content: space-between;
    font-family: "Liberation Mono", monospace;
    font-size: 15px;
    letter-spacing: 0.06em;
    color: #E9AE7E;
    font-weight: 700;
  }}

  /* Alabaster Chart Panel (matches the light contrast card in screenshot!) */
  .alabaster-card {{
    margin-top: 26px;
    background: #F7F1EC;
    border-radius: 16px;
    padding: 16px 18px 14px 18px;
    box-shadow: 0 10px 28px rgba(0,0,0,0.22);
    color: #2B1417;
  }}
  .alabaster-card img {{
    width: 100%;
    height: auto;
    display: block;
    border-radius: 6px;
  }}
  .card-src-note {{
    margin-top: 10px;
    background: #EFE3D9;
    border-radius: 10px;
    padding: 10px 16px;
    font-size: 16.5px;
    line-height: 1.38;
    color: #5C3D3E;
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .info-dot {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 22px;
    height: 22px;
    border-radius: 50%;
    border: 1.6px solid #DF8B50;
    color: #A65224;
    font-size: 13px;
    font-weight: 800;
    flex-shrink: 0;
  }}

  /* Split KPI Panel (matches "+5.9% | -1.0%" dark bordered card!) */
  .kpi-panel {{
    margin-top: 22px;
    background: #34161A;
    border: 1px solid rgba(223,139,80,0.34);
    border-radius: 16px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    overflow: hidden;
  }}
  .kpi-cell {{
    padding: 20px 26px;
    display: flex;
    align-items: center;
    gap: 18px;
  }}
  .kpi-cell:first-child {{
    border-right: 1px solid rgba(223,139,80,0.25);
  }}
  .kpi-icon {{
    width: 56px;
    height: 56px;
    border-radius: 50%;
    background: #471F25;
    border: 1.5px solid rgba(223,139,80,0.4);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }}
  .kpi-icon.neg {{
    border-color: rgba(201,77,67,0.55);
  }}
  .kpi-val {{
    font-size: 38px;
    font-weight: 800;
    color: #DF8B50;
    line-height: 1.05;
    letter-spacing: -0.02em;
  }}
  .kpi-val.neg {{
    color: #D96055;
  }}
  .kpi-txt {{
    margin-top: 4px;
    font-size: 17.5px;
    line-height: 1.3;
    color: #E7D5C7;
  }}

  /* 4-step Horizontal Flow Strip (matches "Why can Spotify do this?") */
  .flow-card {{
    margin-top: 20px;
    background: #34161A;
    border: 1px solid rgba(223,139,80,0.24);
    border-radius: 16px;
    padding: 20px 24px 22px 24px;
  }}
  .flow-title {{
    font-size: 20px;
    font-weight: 700;
    color: #DF8B50;
    margin-bottom: 16px;
  }}
  .flow-row {{
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 6px;
  }}
  .f-step {{
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
  }}
  .f-ring {{
    width: 52px;
    height: 52px;
    border-radius: 50%;
    background: #532129;
    border: 1.8px solid #DF8B50;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 12px;
  }}
  .f-h {{
    font-size: 17px;
    font-weight: 700;
    color: #FAF6F2;
    line-height: 1.25;
  }}
  .f-s {{
    margin-top: 5px;
    font-size: 15.2px;
    line-height: 1.35;
    color: #D3BFAF;
  }}
  .f-arrow {{
    padding-top: 10px;
    color: #DF8B50;
    font-size: 26px;
    font-weight: 700;
    flex-shrink: 0;
  }}

  /* Slide 2 Paradox Grid */
  .px-card {{
    background: #34161A;
    border: 1px solid rgba(223,139,80,0.3);
    border-radius: 16px;
    padding: 24px 28px;
    margin-bottom: 18px;
    display: flex;
    align-items: center;
    gap: 22px;
  }}
  .px-side {{
    flex: 1;
  }}
  .px-tag {{
    font-family: "Liberation Mono", monospace;
    font-size: 14px;
    letter-spacing: 0.14em;
    color: #E9AE7E;
    font-weight: 700;
    margin-bottom: 6px;
  }}
  .px-num {{
    font-size: 46px;
    font-weight: 800;
    color: #DF8B50;
    line-height: 1.05;
    letter-spacing: -0.02em;
  }}
  .px-num.neg {{
    color: #D96055;
  }}
  .px-desc {{
    margin-top: 6px;
    font-size: 18.5px;
    line-height: 1.34;
    color: #E5D6CB;
  }}
  .px-mid {{
    width: 48px;
    height: 48px;
    border-radius: 50%;
    border: 1.5px solid rgba(223,139,80,0.5);
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: "Liberation Mono", monospace;
    font-size: 14px;
    font-weight: 700;
    color: #DF8B50;
    flex-shrink: 0;
  }}

  /* Tech Mini Row */
  .tri-kpi {{
    margin-top: 22px;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
  }}
  .tri-cell {{
    background: #34161A;
    border: 1px solid rgba(223,139,80,0.3);
    border-radius: 14px;
    padding: 20px 20px;
  }}
  .tri-cell .v {{
    font-size: 36px;
    font-weight: 800;
    color: #DF8B50;
    line-height: 1.05;
  }}
  .tri-cell .d {{
    margin-top: 8px;
    font-size: 16.5px;
    line-height: 1.34;
    color: #E3D2C6;
  }}

  /* Hurdles Table Card */
  .tbl-wrap {{
    margin-top: 26px;
    background: #F7F1EC;
    border-radius: 16px;
    overflow: hidden;
    color: #2B1417;
    box-shadow: 0 10px 28px rgba(0,0,0,0.22);
  }}
  table.h-tbl {{
    width: 100%;
    border-collapse: collapse;
    font-size: 19px;
  }}
  table.h-tbl th {{
    background: #4B1D24;
    color: #FAF6F2;
    text-align: left;
    padding: 16px 18px;
    font-size: 14.5px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
  }}
  table.h-tbl td {{
    padding: 22px 18px;
    border-bottom: 1px solid #E3D4C8;
    vertical-align: top;
    line-height: 1.36;
  }}
  table.h-tbl tr:nth-child(even) td {{
    background: #F2E8DF;
  }}
  table.h-tbl td.sp {{
    font-weight: 800;
    color: #5E1F2A;
    width: 215px;
  }}
  table.h-tbl td.wt {{
    font-weight: 700;
    color: #A83E34;
    width: 240px;
    font-size: 17.5px;
  }}

  /* Quote box (Slide 12) */
  .quote-card {{
    margin-top: 40px;
    background: #34161A;
    border: 1.5px solid rgba(223,139,80,0.42);
    border-radius: 18px;
    padding: 40px 44px;
    display: flex;
    gap: 24px;
    align-items: flex-start;
  }}
  .qmark {{
    font-family: "Bitstream Charter", Georgia, serif;
    font-size: 112px;
    line-height: 0.72;
    color: #DF8B50;
    font-weight: 700;
    flex-shrink: 0;
  }}
  .qtext {{
    font-size: 38px;
    line-height: 1.26;
    font-weight: 700;
    color: #FAF6F2;
    letter-spacing: -0.015em;
  }}
  .qtext span {{
    color: #DF8B50;
  }}

  .src-card {{
    margin-top: 32px;
    background: #34161A;
    border: 1px solid rgba(223,139,80,0.28);
    border-radius: 16px;
    padding: 28px 32px;
    font-size: 16.5px;
    line-height: 1.52;
    color: #DFCFC2;
  }}
  .src-card .st {{
    font-family: "Liberation Mono", monospace;
    font-size: 14px;
    letter-spacing: 0.14em;
    color: #DF8B50;
    font-weight: 700;
    margin-bottom: 14px;
  }}
  .src-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px 30px;
  }}
  .src-grid strong {{
    color: #FAF6F2;
  }}

  /* Footer */
  .footer {{
    margin-top: auto;
    padding-top: 16px;
    border-top: 1px solid rgba(223,139,80,0.24);
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 15.5px;
    color: #C4AEA0;
  }}
  .footer .pg {{
    font-family: "Liberation Mono", monospace;
    color: #DF8B50;
    font-weight: 700;
    white-space: nowrap;
  }}
</style>
</head>
<body>

<!-- SLIDE 1: COVER -->
<section class="slide cover">
  <div class="cover-img-wrap">
    <img src="file://{cover_img}" alt="Raisina Hill, New Delhi">
    <div class="cover-scrim"></div>
    <div class="cover-top">
      <span>2026 YEAR-END BRIEF</span>
      <span class="mono" style="color:#DF8B50;">01 / 12</span>
    </div>
  </div>
  <div class="cover-body">
    <h1 class="h-white" style="margin-top:6px; font-size:74px;">India 2026</h1>
    <div class="h-copper" style="font-size:68px;">Growth, Diplomacy &amp; Friction.</div>
    <p class="sub" style="font-size:25px; margin-top:24px;">
      A primary-data review across 8 spheres — what actually moved, where the pressure built, and what faces India in 2027.
    </p>
    <div class="accent-bar" style="width:110px;"></div>
    <div class="cover-tags">
      <span>TRADE</span><span>NEIGHBOURHOOD</span><span>DEFENCE</span><span>MACRO</span>
      <span>TECH &amp; AI</span><span>ENERGY</span><span>CARE</span><span>SDGs</span>
    </div>
    <div class="footer" style="margin-top:auto;">
      <span>Official 2026 data &bull; Full Excel, CSV &amp; Python linked in comments</span>
      <span class="pg">SWIPE &rarr;</span>
    </div>
  </div>
</section>

<!-- SLIDE 2: HOOK — 4 PARADOXES -->
<section class="slide">
  {DOTS_SVG}
  <div class="kicker"><span>THE 2026 SNAPSHOT</span><span class="pg">02 / 12</span></div>
  <div class="h-white">Big gains.</div>
  <div class="h-copper">Sharp constraints.</div>
  <p class="sub">Across trade, security, energy, and gender, every 2026 milestone came paired with a structural test for 2027.</p>
  <div class="accent-bar"></div>

  <div style="margin-top:34px;">
    <div class="px-card">
      <div class="px-side">
        <div class="px-tag">TRADE &amp; DIPLOMACY</div>
        <div class="px-num">$862.8B</div>
        <div class="px-desc">Record FY26 exports + EU, UK &amp; NZ trade deals signed or live</div>
      </div>
      <div class="px-mid">VS</div>
      <div class="px-side">
        <div class="px-num neg">50% Tariff</div>
        <div class="px-desc">US tariff dispute extended into 2026; deal still pending</div>
      </div>
    </div>

    <div class="px-card">
      <div class="px-side">
        <div class="px-tag">DEFENCE &amp; SECURITY</div>
        <div class="px-num">₹7.85L cr</div>
        <div class="px-desc">Record MoD FY27 budget; exports surged +62.7% in FY26</div>
      </div>
      <div class="px-mid">VS</div>
      <div class="px-side">
        <div class="px-num neg">2nd Largest</div>
        <div class="px-desc">Global arms importer (SIPRI 2021–25); 48.2% in pay &amp; pensions</div>
      </div>
    </div>

    <div class="px-card">
      <div class="px-side">
        <div class="px-tag">ENERGY &amp; CLIMATE</div>
        <div class="px-num">309.7 GW</div>
        <div class="px-desc">Renewable capacity Nov 2026 (3rd globally in RE &amp; solar)</div>
      </div>
      <div class="px-mid">VS</div>
      <div class="px-side">
        <div class="px-num neg">9.3 GWh</div>
        <div class="px-desc">Battery storage installed vs. ~400 GWh need; LPG −8% in H1</div>
      </div>
    </div>

    <div class="px-card" style="margin-bottom:0;">
      <div class="px-side">
        <div class="px-tag">LAW &amp; CARE ECONOMY</div>
        <div class="px-num">107th Act</div>
        <div class="px-desc">Enables 1/3rd women’s seats via 50% expansion (Dec 12, 2026)</div>
      </div>
      <div class="px-mid">VS</div>
      <div class="px-side">
        <div class="px-num neg">140 min/day</div>
        <div class="px-desc">Women’s unpaid care time (men: 74m); urban FLFPR at 25.9%</div>
      </div>
    </div>
  </div>

  <div class="footer">
    <span>Each sphere ahead pairs hard numbers with aftermath &amp; 2027 pressures</span>
    <span class="pg">02 / 12</span>
  </div>
</section>

<!-- SLIDE 3: TRADE & ECONOMIC DIPLOMACY -->
<section class="slide">
  {DOTS_SVG}
  <div class="kicker"><span>01 &bull; TRADE &amp; ECONOMIC DIPLOMACY</span><span class="pg">03 / 12</span></div>
  <div class="h-white">Tariff shocks.</div>
  <div class="h-copper">FTA counterpunch.</div>
  <div class="accent-bar"></div>

  <div class="alabaster-card">
    <img src="file://{c('chart1_trade.png')}" alt="India Export Momentum and EU-India FTA">
    <div class="card-src-note">
      <span class="info-dot">i</span>
      <span>Sources: Commerce Dept / PIB Note 161199 (27 Dec 2026) &amp; PRID 2353688; EU Commission FTA Summary (16 Dec 2026).</span>
    </div>
  </div>

  <div class="kpi-panel">
    <div class="kpi-cell">
      <div class="kpi-icon">{ICON_UP}</div>
      <div>
        <div class="kpi-val">+15.3%</div>
        <div class="kpi-txt">Total exports YoY (Apr–Nov FY27)<br>reaching $645.07B</div>
      </div>
    </div>
    <div class="kpi-cell">
      <div class="kpi-icon neg">{ICON_DOWN}</div>
      <div>
        <div class="kpi-val neg">50%</div>
        <div class="kpi-txt">US tariff headwind still pending<br>resolution entering 2027</div>
      </div>
    </div>
  </div>

  {flow_strip("How India hedged global trade risk in 2026", [
      (ICON_GLOBE, "US tariff pressure", "Dispute carried into 2026"),
      (ICON_FLAG, "FTAs accelerated", "UK Jul &bull; EU Dec &bull; NZ live"),
      (ICON_CHART, "36 WTO bilaterals", "Plus Mexico PTA (Oct 28)"),
      (ICON_SCALE, "2027 test", "Clearing EU non-tariff rules"),
  ])}

  <div class="footer">
    <span>EU–India goods trade: €119B (2025); full-year FY26 exports: $441.5B merch + $421.3B services</span>
    <span class="pg">03 / 12</span>
  </div>
</section>

<!-- SLIDE 4: NEIGHBOURHOOD & MULTILATERALISM -->
<section class="slide">
  {DOTS_SVG}
  <div class="kicker"><span>02 &bull; NEIGHBOURHOOD &amp; DIPLOMACY</span><span class="pg">04 / 12</span></div>
  <div class="h-white">Closer to home.</div>
  <div class="h-copper">Selective triage.</div>
  <div class="accent-bar"></div>

  <div class="alabaster-card">
    <img src="file://{c('chart2_neighbourhood.png')}" alt="MEA Neighbourhood Aid FY27 BE">
    <div class="card-src-note">
      <span class="info-dot">i</span>
      <span>Sources: Union Budget 2026–27 (MEA total ₹22,119 cr; ORF &amp; ET Feb 2026 breakdowns); MEA BRICS Declaration (Sep 2026).</span>
    </div>
  </div>

  <div class="kpi-panel">
    <div class="kpi-cell">
      <div class="kpi-icon">{ICON_UP}</div>
      <div>
        <div class="kpi-val">₹800 cr</div>
        <div class="kpi-txt">Nepal aid (+₹100 cr); Sri Lanka<br>rose ₹300 &rarr; ₹400 cr BE</div>
      </div>
    </div>
    <div class="kpi-cell">
      <div class="kpi-icon neg">{ICON_DOWN}</div>
      <div>
        <div class="kpi-val neg">−50%</div>
        <div class="kpi-txt">Bangladesh BE cut (₹120 &rarr; ₹60 cr);<br>Chabahar dropped to ₹0 BE</div>
      </div>
    </div>
  </div>

  {flow_strip("2026 diplomatic arc across South Asia &amp; BRICS", [
      (ICON_GLOBE, "18th BRICS Summit", "New Delhi, Sep 12–13; GVC plan"),
      (ICON_FLAG, "Xi Jinping visit", "First in 7 yrs, yet LAC tensions"),
      (ICON_SHIELD, "Flood diplomacy", "Rapid aid thawed Kathmandu ties"),
      (ICON_SCALE, "2027 hurdle", "Dhaka reset &amp; Arunachal friction"),
  ])}

  <div class="footer">
    <span>FY27 Budget Estimates (BE); Bangladesh FY26 RE fell to ₹34.48 cr; Bhutan FY26 BE omitted</span>
    <span class="pg">04 / 12</span>
  </div>
</section>

<!-- SLIDE 5: DEFENCE & SECURITY -->
<section class="slide">
  {DOTS_SVG}
  <div class="kicker"><span>03 &bull; DEFENCE &amp; SECURITY</span><span class="pg">05 / 12</span></div>
  <div class="h-white">Bigger budgets.</div>
  <div class="h-copper">Slower autonomy.</div>
  <div class="accent-bar"></div>

  <div class="alabaster-card">
    <img src="file://{c('chart3_defence.png')}" alt="Defence Budget Split and Exports">
    <div class="card-src-note">
      <span class="info-dot">i</span>
      <span>Sources: MoD / PIB PRID 2222601 (Feb 2026), PRID 2273824 (Jun 2026) &amp; Factsheet 150909; SIPRI (Apr 2026).</span>
    </div>
  </div>

  <div class="kpi-panel">
    <div class="kpi-cell">
      <div class="kpi-icon">{ICON_UP}</div>
      <div>
        <div class="kpi-val">+62.7%</div>
        <div class="kpi-txt">FY26 defence exports to ₹38,424 cr<br>(private share: 45.2%)</div>
      </div>
    </div>
    <div class="kpi-cell">
      <div class="kpi-icon neg">{ICON_DOWN}</div>
      <div>
        <div class="kpi-val neg">48.2%</div>
        <div class="kpi-txt">FY27 budget locked in pay &amp; pensions<br>(DPSUs: 76% of ₹1.78L cr output)</div>
      </div>
    </div>
  </div>

  {flow_strip("Where India’s defence push stood in 2026", [
      (ICON_SHIELD, "Post-Op Sindoor", "First MoD budget: ₹7.85L cr"),
      (ICON_CHART, "New capability", "INS Mahendragiri + scramjet test"),
      (ICON_FLAG, "80+ export buyers", "Targeting ₹50,000 cr by 2029"),
      (ICON_SCALE, "2027 hurdle", "Cutting #2 global importer rank"),
  ])}

  <div class="footer">
    <span>SIPRI (Apr 2026): India is 5th largest spender ($92.1B in 2025) &amp; 2nd largest arms importer (2021–25)</span>
    <span class="pg">05 / 12</span>
  </div>
</section>

<!-- SLIDE 6: MACRO & MONETARY -->
<section class="slide">
  {DOTS_SVG}
  <div class="kicker"><span>04 &bull; MACRO &amp; MONETARY POLICY</span><span class="pg">06 / 12</span></div>
  <div class="h-white">7.9% real growth.</div>
  <div class="h-copper">A tighter RBI.</div>
  <div class="accent-bar"></div>

  <div class="alabaster-card">
    <img src="file://{c('chart4_macro.png')}" alt="Q2 FY27 Real GVA and RBI Repo Rate 2026">
    <div class="card-src-note">
      <span class="info-dot">i</span>
      <span>Sources: MoSPI / PIB PRID 2343758 (30 Nov 2026) &amp; PRID 2233518 (27 Feb 2026); RBI Circular 2026-27/322 (4 Dec 2026).</span>
    </div>
  </div>

  <div class="kpi-panel">
    <div class="kpi-cell">
      <div class="kpi-icon">{ICON_UP}</div>
      <div>
        <div class="kpi-val">9.6%</div>
        <div class="kpi-txt">Secondary GVA growth in Q2 FY27<br>(services: 8.8%; GFCF: +10.4%)</div>
      </div>
    </div>
    <div class="kpi-cell">
      <div class="kpi-icon neg">{ICON_DOWN}</div>
      <div>
        <div class="kpi-val neg">6.00%</div>
        <div class="kpi-txt">RBI repo after +75 bps hikes (Oct–Dec)<br>as primary GVA slowed to 1.2%</div>
      </div>
    </div>
  </div>

  {flow_strip("Why monetary policy pivoted in late 2026", [
      (ICON_CHART, "Base-year reset", "GDP, CPI, IIP moved to 2022–23"),
      (ICON_DOWN, "Weak primary", "Agri GVA at 1.2% fed food risk"),
      (ICON_SCALE, "Rate tightening", "5.25% &rarr; 5.50% &rarr; 6.00% Dec 4"),
      (ICON_FLAG, "2027 squeeze", "8th Pay Comm. + borrowing costs"),
  ])}

  <div class="footer">
    <span>Do not mix Feb 2026 (2022–23 base) GDP series directly with old 2011–12 headlines</span>
    <span class="pg">06 / 12</span>
  </div>
</section>

<!-- SLIDE 7: TECH, CHIPS & AI -->
<section class="slide">
  {DOTS_SVG}
  <div class="kicker"><span>05 &bull; TECH, CHIPS &amp; AI</span><span class="pg">07 / 12</span></div>
  <div class="h-white">Hardware scaled.</div>
  <div class="h-copper">Sovereign AI rose.</div>
  <div class="accent-bar"></div>

  <div class="alabaster-card">
    <img src="file://{c('chart5_tech.png')}" alt="Electronics and Semicon 2.0">
    <div class="card-src-note">
      <span class="info-dot">i</span>
      <span>Sources: MeitY Year-End Review 2026, PIB PRID 2353332 (22 Dec 2026) &amp; India AI Impact Summit PRID 2234343.</span>
    </div>
  </div>

  <div class="tri-kpi">
    <div class="tri-cell">
      <div class="v">16,250+</div>
      <div class="d">Datasets on <strong>AIKosh</strong> (386 models; 20 indigenous foundation models picked)</div>
    </div>
    <div class="tri-cell">
      <div class="v">11B+</div>
      <div class="d"><strong>BHASHINI</strong> inferences across 36 text &amp; 23 voice Indian languages</div>
    </div>
    <div class="tri-cell">
      <div class="v">RISC-V</div>
      <div class="d"><strong>THEJAS32/64 &amp; DHRUV64</strong> chips fabricated; DHANUSH next</div>
    </div>
  </div>

  {flow_strip("From summit ambition to industrial depth", [
      (ICON_GLOBE, "AI Summit (Feb)", "1st global AI summit in Global South"),
      (ICON_CHIP, "Semicon 2.0", "₹1.275L cr Cabinet approval"),
      (ICON_UP, "3rd-largest export", "Electronics exports hit ₹4.24L cr"),
      (ICON_SCALE, "2027 hurdle", "Value-add, power &amp; skilled talent"),
  ])}

  <div class="footer">
    <span>Production estimate ₹13.11 lakh cr in 2026 (MeitY Year-End Review, Dec 2026)</span>
    <span class="pg">07 / 12</span>
  </div>
</section>

<!-- SLIDE 8: ENERGY & CLIMATE -->
<section class="slide">
  {DOTS_SVG}
  <div class="kicker"><span>06 &bull; ENERGY &amp; CLIMATE</span><span class="pg">08 / 12</span></div>
  <div class="h-white">Record solar speed.</div>
  <div class="h-copper">Exposed grid gaps.</div>
  <div class="accent-bar"></div>

  <div class="alabaster-card">
    <img src="file://{c('chart6_energy.png')}" alt="RE Capacity and Storage / LPG Gap">
    <div class="card-src-note">
      <span class="info-dot">i</span>
      <span>Sources: MNRE / PIB PRID 2355165 (25 Dec 2026); CSEP / Mercom (30 Dec 2026); CEEW citing PPAC (26 Nov 2026).</span>
    </div>
  </div>

  <div class="kpi-panel">
    <div class="kpi-cell">
      <div class="kpi-icon">{ICON_UP}</div>
      <div>
        <div class="kpi-val">+51.7 GW</div>
        <div class="kpi-txt">RE added Jan–Nov 2026 (vs 44.6 GW)<br>3rd globally in RE &amp; solar</div>
      </div>
    </div>
    <div class="kpi-cell">
      <div class="kpi-icon neg">{ICON_DOWN}</div>
      <div>
        <div class="kpi-val neg">~4%</div>
        <div class="kpi-txt">Share of migrant LPG users on PMUY<br>(79% used informal connections)</div>
      </div>
    </div>
  </div>

  {flow_strip("Why capacity headlines aren’t enough", [
      (ICON_BOLT, "300 GW crossed", "Non-fossil milestone in Jul 2026"),
      (ICON_DOWN, "Hormuz shock", "H1 2026 LPG use fell ~8% YoY"),
      (ICON_CHART, "Storage lag", "9.3 GWh built vs ~400 GWh need"),
      (ICON_SCALE, "2027 priority", "BESS + resilient cooking stacks"),
  ])}

  <div class="footer">
    <span>PMUY avg. refills: 3.00 (FY20) &rarr; 3.68 (FY23) &rarr; ~4.47 est. (FY25) vs. 9-refill subsidy cap</span>
    <span class="pg">08 / 12</span>
  </div>
</section>

<!-- SLIDE 9: LAW, WOMEN & CARE -->
<section class="slide">
  {DOTS_SVG}
  <div class="kicker"><span>07 &bull; LAW, WOMEN &amp; CARE</span><span class="pg">09 / 12</span></div>
  <div class="h-white">Laws moved fast.</div>
  <div class="h-copper">Care time didn’t.</div>
  <div class="accent-bar"></div>

  <div class="alabaster-card">
    <img src="file://{c('chart7_care.png')}" alt="PLFS Oct 2026 LFPR and TUS Unpaid Care">
    <div class="card-src-note">
      <span class="info-dot">i</span>
      <span>Sources: MoSPI PLFS Oct 2026 (CWS, 15+); TUS PIB PRID 2244899; 107th Amend. PRID 2350310; Labour Codes PRID 2356923.</span>
    </div>
  </div>

  <div class="kpi-panel">
    <div class="kpi-cell">
      <div class="kpi-icon">{ICON_UP}</div>
      <div>
        <div class="kpi-val">1/3 Seats</div>
        <div class="kpi-txt">107th Act (Dec 12) + 50% expansion;<br>1971 Census shares till 2051</div>
      </div>
    </div>
    <div class="kpi-cell">
      <div class="kpi-icon neg">{ICON_DOWN}</div>
      <div>
        <div class="kpi-val neg">1.9&times;</div>
        <div class="kpi-txt">More daily unpaid care minutes<br>done by women (140m vs 74m)</div>
      </div>
    </div>
  </div>

  {flow_strip("Where economics meets social psychology", [
      (ICON_SCALE, "Labour Codes", "Crèches, 26-wk leave &amp; WFH rules"),
      (ICON_CHART, "Participation up", "41% W vs 21.4% M share"),
      (ICON_DOWN, "Norms persist", "Daily minutes stuck since 2019"),
      (ICON_FLAG, "2027 hurdle", "Informal workers &amp; public crèches"),
  ])}

  <div class="footer">
    <span>Monthly PLFS Oct 2026 uses Current Weekly Status (CWS) — distinct from annual Usual Status</span>
    <span class="pg">09 / 12</span>
  </div>
</section>

<!-- SLIDE 10: SDGs & CLIMATE DIPLOMACY -->
<section class="slide">
  {DOTS_SVG}
  <div class="kicker"><span>08 &bull; SDGs &amp; CLIMATE FINANCE</span><span class="pg">10 / 12</span></div>
  <div class="h-white">Strong at home.</div>
  <div class="h-copper">Tested globally.</div>
  <div class="accent-bar"></div>

  <div class="alabaster-card">
    <img src="file://{c('chart8_sdgs.png')}" alt="NITI SDG vs UN SDSN 2026">
    <div class="card-src-note">
      <span class="info-dot">i</span>
      <span>Sources: NITI SDG India Index 2023–24 (latest; VNR 2025 caveat); UN SDSN SDR 2026; WRI COP31 Summary (21 Dec 2026).</span>
    </div>
  </div>

  <div class="kpi-panel">
    <div class="kpi-cell">
      <div class="kpi-icon">{ICON_UP}</div>
      <div>
        <div class="kpi-val">71 / 100</div>
        <div class="kpi-txt">NITI composite index (up from 57)<br>SDG 13 gained +13 pts (54 &rarr; 67)</div>
      </div>
    </div>
    <div class="kpi-cell">
      <div class="kpi-icon neg">{ICON_DOWN}</div>
      <div>
        <div class="kpi-val neg">94 / 169</div>
        <div class="kpi-txt">UN SDSN 2026 global rank (68.3);<br>SDG 13 flagged “decreasing”</div>
      </div>
    </div>
  </div>

  {flow_strip("Why COP31 Antalya (Nov 2026) matters next year", [
      (ICON_GLOBE, "COP31 talks", "Finance work programme adopted"),
      (ICON_DOWN, "Grant shortfall", "$50M Adaptation pledge far short"),
      (ICON_SCALE, "Index gap", "Domestic scheme vs. global limit"),
      (ICON_FLAG, "2027 reality", "More adaptation funded at home"),
  ])}

  <div class="footer">
    <span>SDG 5 (Gender Equality: 49) remains the sole goal in NITI’s Aspirant (&lt;50) band</span>
    <span class="pg">10 / 12</span>
  </div>
</section>

<!-- SLIDE 11: 2027 HURDLES -->
<section class="slide">
  {DOTS_SVG}
  <div class="kicker"><span>LOOKING AHEAD</span><span class="pg">11 / 12</span></div>
  <div class="h-white">2027 hurdles.</div>
  <div class="h-copper">What to watch.</div>
  <p class="sub">Six concrete pressures emerging straight out of 2026’s data — and the indicator that will show whether India clears them.</p>
  <div class="accent-bar"></div>

  <div class="tbl-wrap">
    <table class="h-tbl">
      <thead>
        <tr>
          <th>Sphere</th>
          <th>2027 Pressure / Aftermath</th>
          <th>Metric to Watch</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="sp">Trade &amp; Exports</td>
          <td>Unresolved US 50% tariff impasse; turning EU &amp; UK FTAs into real access past non-tariff rules.</td>
          <td class="wt">Non-oil US &amp; EU export share (monthly)</td>
        </tr>
        <tr>
          <td class="sp">Neighbourhood</td>
          <td>Managing H2 2026 LAC/Arunachal friction alongside Xi thaw; Dhaka reset &amp; Chabahar gap.</td>
          <td class="wt">MEA FY27 Revised vs. Budget Estimates</td>
        </tr>
        <tr>
          <td class="sp">Defence</td>
          <td>Converting capital outlay into delivered domestic systems — easing #2 global importer reliance.</td>
          <td class="wt">Private export share &amp; capex spend</td>
        </tr>
        <tr>
          <td class="sp">Macro &amp; Fiscal</td>
          <td>Balancing 6.00% repo &amp; 1.2% primary GVA with 8th Pay Commission pressure (~May 2027 report).</td>
          <td class="wt">Food CPI, rabi output &amp; FY28 deficit</td>
        </tr>
        <tr>
          <td class="sp">Energy &amp; Climate</td>
          <td>Closing the 9.3 GWh storage gap, protecting kitchens from LPG shocks, funding post-COP31 adaptation.</td>
          <td class="wt">BESS tenders &amp; PMUY refill rate</td>
        </tr>
        <tr>
          <td class="sp">Labour, Tech &amp; Care</td>
          <td>Extending Labour Codes to informal workers, easing the 140m care gap, AI-era skilling.</td>
          <td class="wt">Urban FLFPR &amp; FY28 care outlay</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="footer">
    <span>Built from 2026 primary releases + FICCI Dec 2026 economist survey risk flags</span>
    <span class="pg">11 / 12</span>
  </div>
</section>

<!-- SLIDE 12: CLOSING QUOTE + SOURCE INDEX -->
<section class="slide">
  {DOTS_SVG}
  <div class="kicker"><span>CLOSING REFLECTION</span><span class="pg">12 / 12</span></div>
  <div class="h-white">Scale came first.</div>
  <div class="h-copper">Resilience is next.</div>
  <div class="accent-bar"></div>

  <div class="quote-card">
    <div class="qmark">&ldquo;</div>
    <div class="qtext">
      In 2026, India proved it can build scale in exports, renewables, chips, laws, and alliances. <span>2027 tests whether systems, budgets, and everyday norms keep up.</span>
    </div>
  </div>

  <p class="sub" style="margin-top:28px; max-width:940px;">
    Every chart in this deck is reproduced with its Excel workbook, CSV, Python scripts, and reading guide in the link below — explore the numbers, and share which 2026 shift you think matters most for 2027.
  </p>

  <div class="src-card">
    <div class="st">PRIMARY SOURCE INDEX &bull; ALL 8 SPHERES</div>
    <div class="src-grid">
      <div><strong>Trade:</strong> Commerce Dept / PIB Note 161199 &amp; PRID 2353688; EU Commission FTA Summary (Dec 2026).</div>
      <div><strong>Energy:</strong> MNRE PRID 2355165 (Dec 25); CSEP / Mercom (Dec 30); CEEW / PPAC (Nov 26).</div>
      <div><strong>Neighbourhood:</strong> Union Budget FY27 MEA (ORF/ET); MEA BRICS New Delhi Decl. (Sep 2026).</div>
      <div><strong>Care &amp; Labour:</strong> MoSPI PLFS Oct 2026 (CWS); TUS PRID 2244899; PRID 2350310 &amp; 2356923.</div>
      <div><strong>Defence:</strong> MoD / PIB PRID 2222601, 2273824 &amp; Factsheet 150909; SIPRI (Apr 2026).</div>
      <div><strong>SDGs &amp; COP31:</strong> NITI SDG Index 2023–24; UN SDSN SDR 2026; WRI COP31 Summary (Dec 21).</div>
      <div><strong>Macro &amp; RBI:</strong> MoSPI PRID 2343758 &amp; 2233518; RBI Circular 2026-27/322 (Dec 4, 2026).</div>
      <div><strong>Tech &amp; AI:</strong> MeitY Year-End Review PRID 2353332 (Dec 22); AI Summit PRID 2234343.</div>
    </div>
  </div>

  <div class="footer">
    <span>Full data folder &amp; charts in first comment &bull; Share or save for 2027</span>
    <span class="pg">12 / 12</span>
  </div>
</section>

</body>
</html>
"""

HTML_PATH.write_text(html, encoding="utf-8")
print("Wrote HTML ->", HTML_PATH)

res = subprocess.run([
    "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
    f"--print-to-pdf={PDF_PATH}", "--no-pdf-header-footer", HTML_PATH.as_uri()
], capture_output=True, text=True)
if res.returncode != 0:
    print("Chrome error:", res.stderr)
    raise SystemExit(res.returncode)

print(f"Generated v3 PDF -> {PDF_PATH} ({PDF_PATH.stat().st_size:,} bytes)")
