#!/usr/bin/env python3
"""Render a Zeno Design v1.0.0 comprehensive statistical overview plate for
Anthropic's "What work can robots do?" (Legate-Yang & Massenkoff, 2026).

Design system: Zeno Design v1.0.0 (Warm Cotton #F7F5F0, Mineral Linen #EFECE4,
Primary Ink #1C1B19, Cobalt #0A265C/#2672E8/#66A7FF/#DCEBFF, Vermilion #EB5634,
Gamboge #F5BF2E, single brand typeface ZenoSong Variable 400-700, Booktabs
three-line table, unified-scale common-zero Tufte horizontal bars, zero green/purple).
"""

from __future__ import annotations

import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_HTML = HERE / "what-work-can-robots-do-zeno-stat.html"
OUT_PNG = HERE.parent / "what-work-can-robots-do-zeno-stat.png"
ZENO_FONT = Path("/Users/yusenthebot/dev/zeno-design-system/assets/webfonts/ZenoSong.woff2")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# Unified 0% to 80% scale across both side-by-side percentage bar charts so every
# percentage bar is visually comparable on one honest linear scale.
def pct_w(val: float, max_val: float = 80.0) -> str:
    return f"{(val / max_val) * 100:.2f}%"


HTML = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=1920, initial-scale=1" />
<title>What work can robots do - Zeno Statistical Plate</title>
<style>
  @font-face {{
    font-family: "ZenoSong";
    src: url("file://{ZENO_FONT}") format("woff2");
    font-weight: 400 700;
    font-style: normal;
    font-display: block;
  }}

  :root {{
    --cotton: #F7F5F0;
    --linen: #EFECE4;
    --paper-lift: #FAF9F5;
    --stone: #EAE6DD;
    --ink: #1C1B19;
    --charcoal: #5A5854;
    --mist: #8F8B83;
    --navy: #0A265C;
    --cobalt-700: #164BB8;
    --cobalt: #2672E8;
    --cobalt-300: #66A7FF;
    --cobalt-100: #DCEBFF;
    --vermilion: #EB5634;
    --vermilion-900: #7D1F0D;
    --vermilion-100: #FDE6DF;
    --gamboge: #F5BF2E;
  }}

  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}

  html, body {{
    width: 1920px;
    height: 1080px;
    overflow: hidden;
    background: var(--cotton);
    color: var(--ink);
    font-family: "ZenoSong", "Songti SC", serif;
    font-synthesis: none;
    font-variant-numeric: tabular-nums;
    font-feature-settings: "palt" 1, "kern" 1;
    line-break: strict;
    -webkit-font-smoothing: antialiased;
  }}

  .canvas {{
    position: relative;
    width: 1920px;
    height: 1080px;
    display: flex;
    flex-direction: column;
  }}

  .grain {{
    position: absolute;
    inset: 0;
    pointer-events: none;
    opacity: 0.015;
    mix-blend-mode: multiply;
    z-index: 10;
  }}

  /* Top Warm Cotton Editorial Header */
  .header {{
    height: 220px;
    background: var(--cotton);
    padding: 38px 88px 26px 88px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  .meta-row {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-size: 16.5px;
    font-weight: 400;
    color: var(--charcoal);
    letter-spacing: 0.01em;
  }}

  .meta-right {{
    color: var(--mist);
  }}

  .title-block {{
    display: flex;
    flex-direction: column;
    gap: 10px;
  }}

  h1 {{
    font-size: 48px;
    font-weight: 400;
    line-height: 1.15;
    letter-spacing: -0.025em;
    color: var(--ink);
  }}

  .subtitle {{
    font-size: 19.5px;
    font-weight: 400;
    line-height: 1.45;
    color: var(--charcoal);
  }}

  /* Lower Mineral Linen Workspace */
  .workspace {{
    flex: 1;
    background: var(--linen);
    padding: 30px 88px 26px 88px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  .grid {{
    display: grid;
    grid-template-columns: 492px 1fr;
    gap: 32px;
    height: 758px;
  }}

  /* Left Deep Navy Anchor Block */
  .anchor {{
    background: var(--navy);
    border-radius: 14px;
    padding: 40px 38px 36px 38px;
    color: #FFFFFF;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: 0 18px 42px rgba(10, 38, 92, 0.14);
  }}

  .anchor-kicker {{
    font-size: 19px;
    font-weight: 400;
    color: var(--cobalt-300);
    margin-bottom: 10px;
  }}

  .hero-num {{
    font-size: 122px;
    font-weight: 400;
    line-height: 1.0;
    letter-spacing: -0.03em;
    color: #FFFFFF;
    margin-bottom: 16px;
  }}

  .hero-desc {{
    font-size: 18px;
    font-weight: 400;
    line-height: 1.66;
    color: rgba(255, 255, 255, 0.86);
  }}

  .ledger {{
    margin-top: 26px;
    border-top: 1px solid rgba(255, 255, 255, 0.18);
  }}

  .ledger-row {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    padding: 15px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.13);
  }}

  .ledger-label {{
    font-size: 17.5px;
    font-weight: 400;
    color: rgba(255, 255, 255, 0.82);
  }}

  .ledger-val {{
    font-size: 22px;
    font-weight: 600;
    color: #FFFFFF;
  }}

  .ledger-val.accent-sky {{
    color: var(--cobalt-300);
  }}

  .ledger-val.accent-warm {{
    color: #FAD978;
  }}

  .ledger-sub {{
    font-size: 14.5px;
    font-weight: 400;
    color: rgba(255, 255, 255, 0.72);
    margin-left: 7px;
  }}

  .anchor-foot {{
    font-size: 16.5px;
    font-weight: 400;
    line-height: 1.68;
    color: rgba(255, 255, 255, 0.78);
    padding-top: 14px;
  }}

  /* Right Column: Two Spatial Glass Panels */
  .right-col {{
    display: flex;
    flex-direction: column;
    gap: 24px;
    height: 758px;
  }}

  .glass-panel {{
    background: rgba(255, 255, 255, 0.84);
    border-radius: 14px;
    border: 1px solid rgba(255, 255, 255, 0.94);
    box-shadow: 0 10px 28px rgba(28, 27, 25, 0.045), inset 0 1px 0 rgba(255, 255, 255, 0.95);
    padding: 26px 34px 24px 34px;
  }}

  .upper-panel {{
    height: 368px;
    display: grid;
    grid-template-columns: 1.04fr 0.96fr;
    gap: 44px;
  }}

  .sub-chart {{
    display: flex;
    flex-direction: column;
    height: 100%;
  }}

  .chart-title {{
    font-size: 20.5px;
    font-weight: 600;
    color: var(--ink);
    margin-bottom: 4px;
  }}

  .chart-sub {{
    font-size: 14.5px;
    font-weight: 400;
    color: var(--mist);
    margin-bottom: 16px;
  }}

  /* Honest Tufte Common-Zero Bar Chart (continuous zero-axis flush on bar edge) */
  .bar-grid {{
    display: grid;
    grid-template-columns: 158px 1fr 54px;
    column-gap: 12px;
    row-gap: 0;
    align-items: center;
  }}

  .bar-grid.right-chart {{
    grid-template-columns: 156px 1fr 52px;
  }}

  .bar-name {{
    font-size: 15.5px;
    font-weight: 400;
    color: var(--ink);
    white-space: nowrap;
    padding: 6.5px 0;
  }}

  .bar-grid.right-chart .bar-name,
  .bar-grid.right-chart .bar-val {{
    padding: 9px 0;
  }}

  .bar-name.indent {{
    padding-left: 14px;
    color: var(--charcoal);
  }}

  .bar-name.strong {{
    font-weight: 600;
    color: var(--ink);
  }}

  .axis-cell {{
    position: relative;
    border-left: 1.5px solid var(--ink);
    padding: 6.5px 0;
    height: 100%;
    display: flex;
    align-items: center;
  }}

  .bar-grid.right-chart .axis-cell {{
    padding: 9px 0;
  }}

  .bar-track {{
    width: 100%;
    height: 20px;
    background: var(--stone);
    border-radius: 0 3px 3px 0;
    overflow: hidden;
    position: relative;
  }}

  /* Subtle 50% vertical reference hair inside 0-80% track (50/80 = 62.5%) */
  .bar-track::after {{
    content: "";
    position: absolute;
    left: 62.5%;
    top: 0;
    bottom: 0;
    width: 1px;
    background: rgba(28, 27, 25, 0.08);
    pointer-events: none;
  }}

  .bar-fill {{
    height: 100%;
    border-radius: 0 3px 3px 0;
    position: relative;
    z-index: 1;
  }}

  .bar-val {{
    font-size: 16.5px;
    font-weight: 400;
    text-align: right;
    color: var(--charcoal);
    padding: 6.5px 0;
  }}

  .bar-val.cobalt {{
    font-weight: 700;
    color: var(--cobalt);
  }}

  .bar-val.navy {{
    font-weight: 600;
    color: var(--navy);
  }}

  .bar-val.vermilion {{
    font-weight: 700;
    color: var(--vermilion);
  }}

  .axis-ticks {{
    display: grid;
    grid-template-columns: 158px 1fr 54px;
    column-gap: 12px;
    margin-top: 6px;
    font-size: 12.5px;
    color: var(--mist);
  }}

  .axis-ticks.right-chart {{
    grid-template-columns: 156px 1fr 52px;
  }}

  .tick-bar {{
    position: relative;
    height: 16px;
  }}

  .tick-0 {{ position: absolute; left: 0; }}
  .tick-50 {{ position: absolute; left: 62.5%; transform: translateX(-50%); }}
  .tick-80 {{ position: absolute; right: 0; }}

  .chart-note {{
    margin-top: auto;
    padding-top: 8px;
    font-size: 14px;
    font-weight: 400;
    color: var(--mist);
  }}

  /* Lower Panel: Zeno Academic Booktabs Table */
  .lower-panel {{
    height: 366px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  .table-head-row {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 12px;
  }}

  table.booktabs {{
    width: 100%;
    border-collapse: collapse;
    border-top: 1.8px solid var(--navy);
    border-bottom: 1.6px solid var(--navy);
  }}

  table.booktabs thead th {{
    font-size: 15.5px;
    font-weight: 600;
    color: var(--charcoal);
    padding: 10px 10px;
    border-bottom: 1px solid var(--navy);
    text-align: right;
    white-space: nowrap;
  }}

  table.booktabs thead th:first-child {{
    text-align: left;
    padding-left: 14px;
  }}

  table.booktabs thead th.col-mult {{
    text-align: left;
    padding-left: 24px;
  }}

  table.booktabs tbody td {{
    font-size: 16.5px;
    font-weight: 400;
    color: var(--ink);
    padding: 11px 10px;
    border-bottom: 0.6px solid #E3DFD6;
    text-align: right;
    white-space: nowrap;
  }}

  table.booktabs tbody tr:last-child td {{
    border-bottom: none;
  }}

  table.booktabs tbody td:first-child {{
    text-align: left;
    padding-left: 14px;
  }}

  table.booktabs tbody td.col-mult {{
    text-align: left;
    padding-left: 24px;
    width: 296px;
  }}

  table.booktabs tbody tr.protagonist {{
    background: var(--cobalt-100);
  }}

  table.booktabs tbody tr.protagonist td {{
    font-weight: 600;
    color: var(--ink);
  }}

  table.booktabs tbody tr.protagonist td:first-child {{
    box-shadow: inset 3.5px 0 0 var(--cobalt);
  }}

  table.booktabs tbody tr.protagonist .mult-track {{
    background: rgba(255, 255, 255, 0.78);
  }}

  .td-cobalt {{
    color: var(--cobalt) !important;
    font-weight: 700 !important;
  }}

  .td-vermilion {{
    color: var(--vermilion) !important;
    font-weight: 600 !important;
  }}

  .muted-pop {{
    font-size: 14px;
    font-weight: 400;
    color: var(--mist);
    margin-left: 6px;
  }}

  .mult-wrap {{
    display: flex;
    align-items: center;
    gap: 10px;
  }}

  .mult-track {{
    width: 128px;
    height: 11px;
    background: var(--stone);
    border-radius: 3px;
    overflow: hidden;
    flex-shrink: 0;
  }}

  .mult-bar {{
    height: 100%;
    border-radius: 3px;
  }}

  .mult-text {{
    font-size: 15.5px;
    color: var(--charcoal);
  }}

  /* Quiet Footer */
  .footer {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-size: 14.5px;
    font-weight: 400;
    color: var(--mist);
    padding-top: 8px;
  }}
</style>
</head>
<body>
<div class="canvas">
  <svg class="grain" width="1920" height="1080" xmlns="http://www.w3.org/2000/svg">
    <filter id="cottonGrain">
      <feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="3" stitchTiles="stitch" />
      <feColorMatrix type="saturate" values="0" />
    </filter>
    <rect width="100%" height="100%" filter="url(#cottonGrain)" />
  </svg>

  <!-- Top Editorial Header -->
  <header class="header">
    <div class="meta-row">
      <span>Anthropic 实证报告拆解 · What work can robots do? (2026)</span>
      <span class="meta-right">O*NET 900 个职业 · 19,000 条任务 · BLS 就业与薪酬加权</span>
    </div>
    <div class="title-block">
      <h1>机器人能做 74% 的物理工作，但算上账只有 0.3% 划算</h1>
      <p class="subtitle">按当前实证能力、环境控制等级、落地阻碍与全周期年化部署成本，汇总美国全经济工时分布</p>
    </div>
  </header>

  <!-- Lower Mineral Linen Workspace -->
  <main class="workspace">
    <div class="grid">
      <!-- Left Deep Navy Anchor -->
      <section class="anchor">
        <div>
          <div class="anchor-kicker">今日具备成本竞争力的全美工时</div>
          <div class="hero-num">0.3%</div>
          <p class="hero-desc">虽然机器人理论上已覆盖全美 34% 的工作时间，但将采购、场地改造、运维与人工监管计入年化成本后，当前低于人工薪酬的任务仅占 0.3%。</p>

          <div class="ledger">
            <div class="ledger-row">
              <span class="ledger-label">理论可做物理工时</span>
              <span class="ledger-val accent-sky">34%<span class="ledger-sub">占物理活 74%</span></span>
            </div>
            <div class="ledger-row">
              <span class="ledger-label">叠加 LLM 联合暴露</span>
              <span class="ledger-val">81%<span class="ledger-sub">余 19% 未暴露</span></span>
            </div>
            <div class="ledger-row">
              <span class="ledger-label">扩至 10% 工时划算</span>
              <span class="ledger-val accent-warm">降本 70%<span class="ledger-sub">约 40 年</span></span>
            </div>
            <div class="ledger-row">
              <span class="ledger-label">半数物理工时打平</span>
              <span class="ledger-val">2085 年<span class="ledger-sub">激进 2050 年</span></span>
            </div>
          </div>
        </div>

        <p class="anchor-foot">按 1990 年代以来工业机器人年均降价 3%、每年新攻克 2% 物理任务的历史斜率推演；前十高暴露职业中有九个为驾驶与工程车辆岗位。</p>
      </section>

      <!-- Right Visual Data Panels -->
      <section class="right-col">
        <!-- Upper Panel: Two Side-by-Side Unified-Scale (0-80%) Tufte Bar Charts -->
        <div class="glass-panel upper-panel">
          <!-- Sub-chart 1: US Work Hours -->
          <div class="sub-chart">
            <div class="chart-title">全美工时的能力与环境分布</div>
            <div class="chart-sub">统一 0% - 80% 标尺（占全美总工时，物理任务合计 46%）</div>
            <div class="bar-grid">
              <span class="bar-name">认知与人际任务</span>
              <div class="axis-cell"><div class="bar-track"><div class="bar-fill" style="width: {pct_w(54)}; background: #D4CFC4;"></div></div></div>
              <span class="bar-val">54%</span>

              <span class="bar-name strong">E1 专用机器环境</span>
              <div class="axis-cell"><div class="bar-track"><div class="bar-fill" style="width: {pct_w(23)}; background: var(--cobalt);"></div></div></div>
              <span class="bar-val cobalt">23%</span>

              <span class="bar-name">E0 尚不可自动化</span>
              <div class="axis-cell"><div class="bar-track"><div class="bar-fill" style="width: {pct_w(12)}; background: #B8B2A6;"></div></div></div>
              <span class="bar-val">12%</span>

              <span class="bar-name">E2 结构化人类场所</span>
              <div class="axis-cell"><div class="bar-track"><div class="bar-fill" style="width: {pct_w(10)}; background: var(--cobalt-300);"></div></div></div>
              <span class="bar-val">10%</span>

              <span class="bar-name">E3 开放非结构环境</span>
              <div class="axis-cell"><div class="bar-track"><div class="bar-fill" style="width: {pct_w(1)}; min-width: 4px; background: var(--navy);"></div></div></div>
              <span class="bar-val navy">1%</span>

              <span class="bar-name strong">今日成本低于人工</span>
              <div class="axis-cell"><div class="bar-track"><div class="bar-fill" style="width: {pct_w(0.3)}; min-width: 3.5px; background: var(--vermilion);"></div></div></div>
              <span class="bar-val vermilion">0.3%</span>
            </div>
            <div class="axis-ticks">
              <span></span>
              <div class="tick-bar"><span class="tick-0">0%</span><span class="tick-50">50%</span><span class="tick-80">80%</span></div>
              <span></span>
            </div>
            <div class="chart-note">可做物理活（34%）中近三分之二依赖 E1 专用产线；开放环境仅 1%。</div>
          </div>

          <!-- Sub-chart 2: Adoption Barriers -->
          <div class="sub-chart">
            <div class="chart-title">物理任务规模落地的阻碍</div>
            <div class="chart-sub">统一 0% - 80% 标尺（占全部 7,594 条物理任务工时）</div>
            <div class="bar-grid right-chart">
              <span class="bar-name strong">能力短板合计</span>
              <div class="axis-cell"><div class="bar-track"><div class="bar-fill" style="width: {pct_w(70)}; background: var(--navy);"></div></div></div>
              <span class="bar-val navy">70%</span>

              <span class="bar-name indent strong">手部灵巧操作</span>
              <div class="axis-cell"><div class="bar-track"><div class="bar-fill" style="width: {pct_w(50)}; background: var(--vermilion);"></div></div></div>
              <span class="bar-val vermilion">50%</span>

              <span class="bar-name indent">规划与推理</span>
              <div class="axis-cell"><div class="bar-track"><div class="bar-fill" style="width: {pct_w(8)}; background: var(--cobalt-300);"></div></div></div>
              <span class="bar-val">8%</span>

              <span class="bar-name">人类信任与偏好</span>
              <div class="axis-cell"><div class="bar-track"><div class="bar-fill" style="width: {pct_w(25)}; background: var(--gamboge);"></div></div></div>
              <span class="bar-val">25%</span>

              <span class="bar-name">现行法规限制</span>
              <div class="axis-cell"><div class="bar-track"><div class="bar-fill" style="width: {pct_w(14)}; background: #C7C1B5;"></div></div></div>
              <span class="bar-val">14%</span>
            </div>
            <div class="axis-ticks right-chart">
              <span></span>
              <div class="tick-bar"><span class="tick-0">0%</span><span class="tick-50">50%</span><span class="tick-80">80%</span></div>
              <span></span>
            </div>
            <div class="chart-note">除上述因素外，成本几乎制约全部物理任务；偏好与法规合占约 30%。</div>
          </div>
        </div>

        <!-- Lower Panel: Zeno Booktabs Three-Line Table -->
        <div class="glass-panel lower-panel">
          <div class="table-head-row">
            <div class="chart-title" style="margin-bottom: 0;">五类典型物理职业的人工薪酬与机器人年化成本对比</div>
            <div class="chart-sub" style="margin-bottom: 0;">单位：美元 / 年（按暴露工时折算人工成本比较倍数）</div>
          </div>

          <table class="booktabs">
            <thead>
              <tr>
                <th>典型职业（全美就业）</th>
                <th>能力覆盖</th>
                <th>人工年总薪</th>
                <th>机器人年化成本</th>
                <th class="col-mult">相对暴露人工成本倍数</th>
              </tr>
            </thead>
            <tbody>
              <tr class="protagonist">
                <td>手工打包与装箱工<span class="muted-pop">56 万</span></td>
                <td>97%</td>
                <td>$49,000</td>
                <td class="td-cobalt">$45,400</td>
                <td class="col-mult">
                  <div class="mult-wrap">
                    <div class="mult-track"><div class="mult-bar" style="width: 11.9%; background: var(--cobalt);"></div></div>
                    <span class="mult-text td-cobalt">0.95× 已低于人工</span>
                  </div>
                </td>
              </tr>
              <tr>
                <td>出租车司机<span class="muted-pop">4.1 万雇员</span></td>
                <td>89%</td>
                <td>$56,800</td>
                <td>$57,800</td>
                <td class="col-mult">
                  <div class="mult-wrap">
                    <div class="mult-track"><div class="mult-bar" style="width: 14.2%; background: var(--cobalt-300);"></div></div>
                    <span class="mult-text">1.14× 贴近打平</span>
                  </div>
                </td>
              </tr>
              <tr>
                <td>洗碗工<span class="muted-pop">47.7 万</span></td>
                <td>100%</td>
                <td>$45,000</td>
                <td>$172,000</td>
                <td class="col-mult">
                  <div class="mult-wrap">
                    <div class="mult-track"><div class="mult-bar" style="width: 47.5%; background: #B8B2A6;"></div></div>
                    <span class="mult-text">3.82×</span>
                  </div>
                </td>
              </tr>
              <tr>
                <td>焊工与切割工<span class="muted-pop">41.6 万</span></td>
                <td>90%</td>
                <td>$73,400</td>
                <td>$334,600</td>
                <td class="col-mult">
                  <div class="mult-wrap">
                    <div class="mult-track"><div class="mult-bar" style="width: 63.1%; background: #9B958A;"></div></div>
                    <span class="mult-text">5.07×</span>
                  </div>
                </td>
              </tr>
              <tr>
                <td>清洁与保洁员<span class="muted-pop">221 万</span></td>
                <td>73%</td>
                <td>$47,700</td>
                <td class="td-vermilion">$280,000</td>
                <td class="col-mult">
                  <div class="mult-wrap">
                    <div class="mult-track"><div class="mult-bar" style="width: 100%; background: var(--vermilion);"></div></div>
                    <span class="mult-text td-vermilion">8.04×</span>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>
    </div>

    <footer class="footer">
      <span>数据来源：Anthropic《What work can robots do?》(Legate-Yang &amp; Massenkoff, 2026) · O*NET 29.3 · BLS (OEWS 2025, ECEC 2026)</span>
      <span>yusenthebot.github.io/blog</span>
    </footer>
  </main>
</div>
</body>
</html>
"""

OUT_HTML.write_text(HTML, encoding="utf-8")
if OUT_PNG.exists():
    OUT_PNG.unlink()
proc = subprocess.run(
    [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--virtual-time-budget=2000",
        "--force-device-scale-factor=2",
        "--window-size=1920,1080",
        f"--screenshot={OUT_PNG}",
        f"file://{OUT_HTML}",
    ],
    check=False,
)
if not OUT_PNG.is_file() or OUT_PNG.stat().st_size == 0:
    raise RuntimeError(f"Chrome screenshot failed (rc={proc.returncode})")
print("RENDERED:", OUT_PNG, OUT_PNG.stat().st_size)
