#!/usr/bin/env python3
"""Render Figures 1-4 for agentic-robot-evolution:
- fig-roadmap.png (1920x1080): Zeno Design v1.0.0 brandbook roadmap template
- fig-opus-shift.png (1600x600): Anthropic minimal academic style (Node 1)
- fig-skill-granularity.png (1600x600): Anthropic minimal academic style (Node 2)
- fig-small-models.png (1600x580): Anthropic minimal academic style (Node 3)
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE / "_agentic_evo_html"
WORK.mkdir(exist_ok=True)
OUT_DIR = Path("/Users/yusenthebot/Developer/blog/src/content/posts/agentic-robot-evolution")
FIG_ARCHIVE = HERE.parent

ZENO_FONT = Path("/Users/yusenthebot/dev/zeno-design-system/assets/webfonts/ZenoSong.woff2")
NOTO_REG = Path("/Users/yusenthebot/dev/zeno-design-system/fonts/NotoSansSC-Regular.ttf")
NOTO_MED = Path("/Users/yusenthebot/dev/zeno-design-system/fonts/NotoSansSC-Medium.ttf")
MONO_REG = Path("/Users/yusenthebot/dev/zeno-design-system/fonts/IBMPlexMono-Regular.ttf")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

FONT_FACE_CSS = f"""
@font-face {{
  font-family: "ZenoSong";
  src: url("file://{ZENO_FONT}") format("woff2");
  font-weight: 400 700;
  font-style: normal;
  font-display: block;
}}
@font-face {{
  font-family: "NotoSC";
  src: url("file://{NOTO_REG}") format("truetype");
  font-weight: 400;
  font-style: normal;
  font-display: block;
}}
@font-face {{
  font-family: "NotoSC";
  src: url("file://{NOTO_MED}") format("truetype");
  font-weight: 500 700;
  font-style: normal;
  font-display: block;
}}
@font-face {{
  font-family: "PlexMono";
  src: url("file://{MONO_REG}") format("truetype");
  font-weight: 400 600;
  font-style: normal;
  font-display: block;
}}
"""


def render(name: str, html_str: str, w: int, h: int, also_cover: bool = False) -> Path:
    html_path = WORK / f"{name}.html"
    png_path = OUT_DIR / f"{name}.png"
    html_path.write_text(html_str, encoding="utf-8")
    if png_path.exists():
        png_path.unlink()
    proc = subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--virtual-time-budget=2000",
            "--force-device-scale-factor=2",
            f"--window-size={w},{h}",
            f"--screenshot={png_path}",
            f"file://{html_path}",
        ],
        check=False,
        capture_output=True,
    )
    if not png_path.is_file() or png_path.stat().st_size == 0:
        raise RuntimeError(f"Failed to render {name}: rc={proc.returncode} {proc.stderr.decode()}")
    shutil.copy2(png_path, FIG_ARCHIVE / f"agentic-evo-{name}.png")
    if also_cover:
        cover_jpg = OUT_DIR / "cover.jpg"
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", str(png_path),
                "-vf", "scale=1600:900:flags=lanczos", "-q:v", "2", str(cover_jpg),
            ],
            check=True,
        )
    print(f"OK {name}: {w}x{h} ({png_path.stat().st_size // 1024} KB)")
    return png_path


# ==============================================================================
# Figure 1: Zeno Design v1.0.0 Brandbook Roadmap Template (1920x1080)
# ==============================================================================
FIG1_ROADMAP = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<style>
{FONT_FACE_CSS}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: 1920px;
  height: 1080px;
  overflow: hidden;
  background: #F7F5F0;
  color: #1C1B19;
  font-family: "ZenoSong", "Songti SC", serif;
  font-synthesis: none;
  font-variant-numeric: tabular-nums;
  font-feature-settings: "palt" 1, "kern" 1;
  -webkit-font-smoothing: antialiased;
}}
.top-zone {{
  height: 440px;
  background: #F7F5F0;
  padding: 96px 88px 0 88px;
  position: relative;
}}
.page-title {{
  font-size: 64px;
  font-weight: 400;
  letter-spacing: -0.025em;
  line-height: 1.15;
  color: #1C1B19;
}}
.axis-wrap {{
  position: absolute;
  left: 88px;
  right: 88px;
  bottom: 54px;
  height: 92px;
}}
.axis-line {{
  position: absolute;
  left: 16px;
  right: 0;
  top: 66px;
  height: 4px;
  border-radius: 2px;
  background: linear-gradient(90deg, #66A7FF 0%, #3E84F2 28%, #2672E8 52%, #164BB8 76%, #0A265C 100%);
}}
.nodes-grid {{
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 26px;
  position: relative;
}}
.node-head {{
  position: relative;
  height: 92px;
}}
.node-date {{
  font-size: 26px;
  font-weight: 600;
  line-height: 1.2;
}}
.node-dot {{
  width: 30px;
  height: 30px;
  border-radius: 50%;
  position: absolute;
  left: 0;
  top: 53px;
}}
.bottom-zone {{
  height: 640px;
  background: #EAE6DD;
  padding: 46px 88px 64px 88px;
}}
.cards-grid {{
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 26px;
  height: 100%;
}}
.card {{
  background: rgba(255, 255, 255, 0.88);
  border-radius: 22px;
  padding: 44px 32px 38px 32px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  box-shadow: 0 12px 32px rgba(28, 27, 25, 0.045);
}}
.card-title {{
  font-size: 27px;
  font-weight: 600;
  line-height: 1.3;
  color: #1C1B19;
  margin-bottom: 24px;
  white-space: nowrap;
}}
.card-body {{
  font-size: 24px;
  font-weight: 400;
  line-height: 1.78;
  color: #4A4844;
}}
.card-milestone {{
  font-size: 22px;
  font-weight: 600;
  line-height: 1.4;
}}
</style>
</head>
<body>
  <div class="top-zone">
    <h1 class="page-title">2026 Agentic Robot 演进路线图</h1>
    <div class="axis-wrap">
      <div class="axis-line"></div>
      <div class="nodes-grid">
        <div class="node-head">
          <div class="node-date" style="color:#5B9BF8;">2025 底 - 2026.02</div>
          <div class="node-dot" style="background:#5B9BF8;"></div>
        </div>
        <div class="node-head">
          <div class="node-date" style="color:#367DF0;">2026.04 - 05</div>
          <div class="node-dot" style="background:#367DF0;"></div>
        </div>
        <div class="node-head">
          <div class="node-date" style="color:#2672E8;">2026.06 - 07</div>
          <div class="node-dot" style="background:#2672E8;"></div>
        </div>
        <div class="node-head">
          <div class="node-date" style="color:#164BB8;">2026 秋</div>
          <div class="node-dot" style="background:#164BB8;"></div>
        </div>
        <div class="node-head">
          <div class="node-date" style="color:#0A265C;">2026 底</div>
          <div class="node-dot" style="background:#0A265C;"></div>
        </div>
      </div>
    </div>
  </div>
  <div class="bottom-zone">
    <div class="cards-grid">
      <div class="card">
        <div>
          <div class="card-title">规则拼接 → Opus 4.6</div>
          <div class="card-body">早期 VLM 靠硬编码拼细粒度模块，非常脆弱。Opus 4.6 起可自主组合短任务，长链路仍会衰减。</div>
        </div>
        <div class="card-milestone" style="color:#5B9BF8;">转折：短 CoT 自主组合</div>
      </div>
      <div class="card">
        <div>
          <div class="card-title">Skill Graph 撞墙</div>
          <div class="card-body">跳过实时写代码，改为运行时生成技能图。但原子技能费人力、未通 VLA，并遇上粒度两难。</div>
        </div>
        <div class="card-milestone" style="color:#367DF0;">瓶颈：粒度与维护开销</div>
      </div>
      <div class="card">
        <div>
          <div class="card-title">小模型后训练萌芽</div>
          <div class="card-body">提出向小基座注入物理与 3D 理解。Gemma 端侧、RynnBrain 与 RoboBrain 陆续落地。</div>
        </div>
        <div class="card-milestone" style="color:#2672E8;">方向：端侧物理大脑</div>
      </div>
      <div class="card">
        <div>
          <div class="card-title">GPT-6 Astra 爆点</div>
          <div class="card-body">WAM、世界模型与 VLA 集体碰壁。Astra 直接输出机器人动作，不限时刷爆基准，但极慢。</div>
        </div>
        <div class="card-milestone" style="color:#164BB8;">突破：直接操控上限</div>
      </div>
      <div class="card">
        <div>
          <div class="card-title">ICL 与 RUA 爆发</div>
          <div class="card-body">经验存为上下文推迟抽象；PEAR、Fast-RUA 与蒸馏压低延迟，走向四层编排闭环。</div>
        </div>
        <div class="card-milestone" style="color:#0A265C;">落地：亚秒级编排闭环</div>
      </div>
    </div>
  </div>
</body>
</html>
"""

# ==============================================================================
# Shared Anthropic Minimal Academic Base CSS
# ==============================================================================
ANTHROPIC_HEAD = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<style>
{FONT_FACE_CSS}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  background: #FAF9F5;
  color: #1D1C1A;
  font-family: "NotoSC", -apple-system, BlinkMacSystemFont, sans-serif;
  font-variant-numeric: tabular-nums;
  -webkit-font-smoothing: antialiased;
  overflow: hidden;
}}
svg text {{
  font-family: "NotoSC", -apple-system, BlinkMacSystemFont, sans-serif;
}}
.serif {{
  font-family: "ZenoSong", "Songti SC", Georgia, serif;
}}
.mono {{
  font-family: "PlexMono", monospace;
}}
</style>
</head>
"""

# ==============================================================================
# Figure 2: Node 1 - Opus 4.6 Shift & Long-Horizon Decay (1600x600)
# ==============================================================================
FIG2_OPUS = ANTHROPIC_HEAD + """
<body style="width:1600px;height:600px;">
<svg width="1600" height="600" viewBox="0 0 1600 600" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#4A4741"/>
    </marker>
    <marker id="arr-r" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#C96442"/>
    </marker>
    <marker id="arr-g" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#4D7C5B"/>
    </marker>
  </defs>

  <rect width="1600" height="600" fill="#FAF9F5"/>

  <!-- Left Title -->
  <text x="64" y="68" font-size="28" font-weight="500" fill="#1D1C1A" class="serif">范式切换：从硬编码规则到推理组合</text>

  <!-- Row 1: Before Opus 4.6 -->
  <text x="64" y="138" font-size="22" font-weight="500" fill="#8F3D22">Opus 4.6 之前</text>

  <rect x="64" y="160" width="164" height="74" rx="12" fill="#F1EFE8" stroke="#D3CEC2" stroke-width="1.2"/>
  <text x="146" y="205" text-anchor="middle" font-size="22" font-weight="500" fill="#1D1C1A">VLM</text>

  <line x1="228" y1="197" x2="274" y2="197" stroke="#4A4741" stroke-width="1.8" marker-end="url(#arr)"/>

  <rect x="278" y="160" width="224" height="74" rx="12" fill="#F6E6DF" stroke="#D97757" stroke-width="1.3"/>
  <text x="390" y="205" text-anchor="middle" font-size="22" font-weight="500" fill="#8F3D22">规则调度器拼接</text>

  <line x1="502" y1="197" x2="548" y2="197" stroke="#4A4741" stroke-width="1.8" marker-end="url(#arr)"/>

  <rect x="552" y="160" width="218" height="74" rx="12" fill="#F1EFE8" stroke="#D3CEC2" stroke-width="1.2"/>
  <text x="661" y="205" text-anchor="middle" font-size="22" font-weight="500" fill="#1D1C1A">细粒度小模块</text>

  <!-- Row 2: After Opus 4.6 -->
  <text x="64" y="346" font-size="22" font-weight="500" fill="#2B5438">Opus 4.6 之后</text>

  <rect x="64" y="368" width="224" height="74" rx="12" fill="#F1EFE8" stroke="#D3CEC2" stroke-width="1.2"/>
  <text x="176" y="413" text-anchor="middle" font-size="21" font-weight="500" fill="#1D1C1A">Prompt + 技能描述</text>

  <line x1="288" y1="405" x2="334" y2="405" stroke="#4A4741" stroke-width="1.8" marker-end="url(#arr)"/>

  <rect x="338" y="368" width="204" height="74" rx="12" fill="#E9EFF5" stroke="#5B7FA6" stroke-width="1.5"/>
  <text x="440" y="413" text-anchor="middle" font-size="22" font-weight="500" fill="#274463">Opus 4.6 推理</text>

  <line x1="542" y1="405" x2="588" y2="405" stroke="#4D7C5B" stroke-width="1.8" marker-end="url(#arr-g)"/>

  <rect x="592" y="368" width="178" height="74" rx="12" fill="#EAF1EC" stroke="#5E8B6A" stroke-width="1.3"/>
  <text x="681" y="413" text-anchor="middle" font-size="22" font-weight="500" fill="#2B5438">短链组合</text>

  <!-- Clean breathing room -->

  <!-- Right Plot: Long-horizon Multiplicative Decay -->
  <text x="888" y="68" font-size="28" font-weight="500" fill="#1D1C1A" class="serif">长链路乘法衰减</text>
  <text x="1536" y="64" text-anchor="end" font-size="18" fill="#8C8980" class="mono">@yusenthebot</text>

  <!-- Axes -->
  <line x1="920" y1="490" x2="1520" y2="490" stroke="#3A3834" stroke-width="1.8"/>
  <line x1="920" y1="490" x2="920" y2="128" stroke="#3A3834" stroke-width="1.8"/>

  <!-- Y ticks (0%, 50%, 100%) -->
  <line x1="912" y1="140" x2="920" y2="140" stroke="#3A3834" stroke-width="1.5"/>
  <text x="900" y="147" text-anchor="end" font-size="19" fill="#6B6860" class="mono">100%</text>
  <line x1="912" y1="315" x2="920" y2="315" stroke="#3A3834" stroke-width="1.5"/>
  <text x="900" y="322" text-anchor="end" font-size="19" fill="#6B6860" class="mono">50%</text>
  <line x1="912" y1="490" x2="920" y2="490" stroke="#3A3834" stroke-width="1.5"/>
  <text x="900" y="497" text-anchor="end" font-size="19" fill="#6B6860" class="mono">0%</text>

  <!-- X ticks (H=1, 3, 5, 8, 10) -->
  <!-- map H in [1..10] -> x = 940 + (H-1)*58 -->
  <text x="940" y="524" text-anchor="middle" font-size="19" fill="#6B6860" class="mono">1</text>
  <text x="1056" y="524" text-anchor="middle" font-size="19" fill="#6B6860" class="mono">3</text>
  <text x="1172" y="524" text-anchor="middle" font-size="19" fill="#6B6860" class="mono">5</text>
  <text x="1346" y="524" text-anchor="middle" font-size="19" fill="#6B6860" class="mono">8</text>
  <text x="1462" y="524" text-anchor="middle" font-size="19" fill="#6B6860" class="mono">10</text>
  <text x="1220" y="562" text-anchor="middle" font-size="20" fill="#4A4741">串行步骤数 H</text>

  <!-- Subtle highlight band for short CoT (H=1..3) -->
  <rect x="922" y="132" width="154" height="356" fill="#EAF1EC" opacity="0.52"/>
  <text x="999" y="464" text-anchor="middle" font-size="19" font-weight="500" fill="#2B5438">短链可用区</text>

  <!-- Curve 2 (Sage): With verification & recovery (p=0.90, r=0.70 -> eff=0.97^H) -->
  <!-- y = 490 - val*350 -->
  <!-- H=1:0.97->150.5, H=2:0.941->160.7, H=3:0.913->170.5, H=4:0.885->180.2, H=5:0.859->189.4, H=6:0.833->198.5, H=7:0.808->207.2, H=8:0.784->215.6, H=9:0.760->224.0, H=10:0.737->232.0 -->
  <path d="M 940 151 L 998 161 L 1056 171 L 1114 180 L 1172 189 L 1230 199 L 1288 207 L 1346 216 L 1404 224 L 1462 232"
        fill="none" stroke="#4D7C5B" stroke-width="3.2" stroke-linecap="round"/>
  <circle cx="1462" cy="232" r="6" fill="#4D7C5B"/>
  <text x="1476" y="226" font-size="21" font-weight="500" fill="#2B5438">74%</text>
  <text x="1250" y="180" font-size="20" font-weight="500" fill="#2B5438">闭环验证 + 恢复</text>

  <!-- Curve 1 (Terracotta): Open-loop chaining (p=0.90, r=0 -> 0.9^H) -->
  <!-- H=1:0.90->175, H=2:0.81->206.5, H=3:0.729->234.9, H=4:0.656->260.4, H=5:0.590->283.3, H=6:0.531->304.0, H=7:0.478->322.6, H=8:0.430->339.3, H=9:0.387->354.4, H=10:0.349->367.9 -->
  <path d="M 940 175 L 998 207 L 1056 235 L 1114 260 L 1172 283 L 1230 304 L 1288 323 L 1346 339 L 1404 354 L 1462 368"
        fill="none" stroke="#C96442" stroke-width="3.2" stroke-linecap="round"/>
  <circle cx="1462" cy="368" r="6" fill="#C96442"/>
  <text x="1476" y="375" font-size="21" font-weight="500" fill="#8F3D22">35%</text>
  <text x="1200" y="362" font-size="20" font-weight="500" fill="#8F3D22">开环细粒度拼接</text>
</svg>
</body>
</html>
"""

# ==============================================================================
# Figure 3: Node 2 - Runtime Skill Graph & Granularity Dilemma (1600x600)
# Redrawn from Waddle Labs 03:13 & 04:03 + our 4-layer Skill Graph & VLA gap
# ==============================================================================
FIG3_SKILL = ANTHROPIC_HEAD + """
<body style="width:1600px;height:600px;">
<svg width="1600" height="600" viewBox="0 0 1600 600" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#4A4741"/>
    </marker>
    <marker id="arr-r" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#C96442"/>
    </marker>
    <marker id="arr-b" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#3B5978"/>
    </marker>
  </defs>

  <rect width="1600" height="600" fill="#FAF9F5"/>

  <!-- Left: Runtime Skill Graph Architecture & VLA Gap -->
  <text x="64" y="68" font-size="28" font-weight="500" fill="#1D1C1A" class="serif">运行时 Skill Graph 与接口断口</text>

  <!-- Vertical 4-step flow -->
  <rect x="140" y="114" width="480" height="66" rx="12" fill="#F1EFE8" stroke="#D3CEC2" stroke-width="1.2"/>
  <text x="380" y="155" text-anchor="middle" font-size="22" font-weight="500" fill="#1D1C1A">新任务 → SubGoal 分解</text>

  <line x1="380" y1="180" x2="380" y2="220" stroke="#4A4741" stroke-width="1.8" marker-end="url(#arr)"/>

  <rect x="140" y="224" width="480" height="72" rx="12" fill="#E9EFF5" stroke="#5B7FA6" stroke-width="1.5"/>
  <text x="380" y="268" text-anchor="middle" font-size="22" font-weight="500" fill="#274463">Runtime 动态生成 Skill Graph</text>

  <line x1="380" y1="296" x2="380" y2="336" stroke="#4A4741" stroke-width="1.8" marker-end="url(#arr)"/>

  <rect x="140" y="340" width="480" height="68" rx="12" fill="#F1EFE8" stroke="#D3CEC2" stroke-width="1.2"/>
  <text x="380" y="382" text-anchor="middle" font-size="22" font-weight="500" fill="#1D1C1A">Contract（前置与后置校验）</text>

  <!-- Fork down to Traditional Primitives vs VLA/WAM -->
  <path d="M 270 408 L 270 462" fill="none" stroke="#4A4741" stroke-width="1.8" marker-end="url(#arr)"/>
  <path d="M 510 408 L 510 462" fill="none" stroke="#C96442" stroke-width="1.8" stroke-dasharray="6 5" marker-end="url(#arr-r)"/>
  <text x="530" y="444" font-size="19" font-weight="500" fill="#C96442">未打通</text>

  <rect x="86" y="468" width="320" height="74" rx="12" fill="#EAF1EC" stroke="#5E8B6A" stroke-width="1.3"/>
  <text x="246" y="513" text-anchor="middle" font-size="21" font-weight="500" fill="#2B5438">传统原语（IK / 抓取 / 导航）</text>

  <rect x="434" y="468" width="236" height="74" rx="12" fill="#F6E6DF" stroke="#D97757" stroke-width="1.3" stroke-dasharray="6 4"/>
  <text x="552" y="513" text-anchor="middle" font-size="21" font-weight="500" fill="#8F3D22">VLA / WAM</text>

  <!-- Right: Skill Granularity Dilemma -->
  <text x="850" y="68" font-size="28" font-weight="500" fill="#1D1C1A" class="serif">Skill 粒度两难</text>
  <text x="1536" y="64" text-anchor="end" font-size="18" fill="#8C8980" class="mono">@yusenthebot</text>

  <!-- Axes -->
  <line x1="870" y1="440" x2="1520" y2="440" stroke="#3A3834" stroke-width="1.8"/>
  <line x1="870" y1="440" x2="870" y2="128" stroke="#3A3834" stroke-width="1.8"/>

  <text x="900" y="476" font-size="20" fill="#6B6860">太简单</text>
  <text x="1195" y="476" text-anchor="middle" font-size="20" fill="#4A4741">Skill 粒度与耦合度</text>
  <text x="1495" y="476" text-anchor="end" font-size="20" fill="#6B6860">太复杂</text>

  <!-- Curve 1: Reasoning overhead (high on left, drops to right) -->
  <path d="M 900 165 Q 1195 305 1490 398" fill="none" stroke="#5B7FA6" stroke-width="3.2" stroke-linecap="round"/>
  <text x="914" y="152" font-size="21" font-weight="500" fill="#274463">现场重写同样快，省不了推理</text>

  <!-- Curve 2: Adaptation & maintenance overhead (low on left, shoots up on right) -->
  <path d="M 900 398 Q 1195 305 1490 165" fill="none" stroke="#C96442" stroke-width="3.2" stroke-linecap="round"/>
  <text x="1504" y="152" text-anchor="end" font-size="21" font-weight="500" fill="#8F3D22">绑死旧场景，Prompt 膨胀</text>

  <!-- Exact symmetric intersection: x=1195, y=293 -->
  <circle cx="1195" cy="293" r="7" fill="#1D1C1A"/>
  <text x="1195" y="268" text-anchor="middle" font-size="19" font-weight="500" fill="#1D1C1A">平衡点极窄</text>

  <!-- Pivot callout at bottom right -->
  <rect x="870" y="502" width="650" height="58" rx="12" fill="#E9EFF5" stroke="#5B7FA6" stroke-width="1.2"/>
  <text x="1195" y="538" text-anchor="middle" font-size="21" font-weight="500" fill="#274463">转向：保留原始 Rollout Context，把抽象推迟到运行时</text>
</svg>
</body>
</html>
"""

# ==============================================================================
# Figure 4: Node 3 - Embodied Small Model Post-Training Landscape (1600x580)
# ==============================================================================
FIG4_SMALL_MODELS = ANTHROPIC_HEAD + """
<body style="width:1600px;height:580px;">
<svg width="1600" height="580" viewBox="0 0 1600 580" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#4A4741"/>
    </marker>
  </defs>

  <rect width="1600" height="580" fill="#FAF9F5"/>

  <text x="64" y="68" font-size="28" font-weight="500" fill="#1D1C1A" class="serif">小模型具身后训练：从通用基座到物理理解</text>
  <text x="1536" y="64" text-anchor="end" font-size="18" fill="#8C8980" class="mono">@yusenthebot</text>

  <!-- Column 1: Small Base Models -->
  <text x="172" y="136" text-anchor="middle" font-size="21" font-weight="500" fill="#6B6860">轻量通用基座</text>

  <rect x="64" y="168" width="216" height="104" rx="14" fill="#F1EFE8" stroke="#D3CEC2" stroke-width="1.3"/>
  <text x="172" y="216" text-anchor="middle" font-size="24" font-weight="500" fill="#1D1C1A">Qwen 系列</text>
  <text x="172" y="248" text-anchor="middle" font-size="19" fill="#6B6860">2B - 9B / MoE</text>

  <rect x="64" y="316" width="216" height="104" rx="14" fill="#F1EFE8" stroke="#D3CEC2" stroke-width="1.3"/>
  <text x="172" y="364" text-anchor="middle" font-size="24" font-weight="500" fill="#1D1C1A">Gemma 系列</text>
  <text x="172" y="396" text-anchor="middle" font-size="19" fill="#6B6860">端侧低延迟基座</text>

  <!-- Arrows Col 1 -> Col 2 -->
  <line x1="280" y1="220" x2="366" y2="270" stroke="#4A4741" stroke-width="1.8" marker-end="url(#arr)"/>
  <line x1="280" y1="368" x2="366" y2="318" stroke="#4A4741" stroke-width="1.8" marker-end="url(#arr)"/>

  <!-- Column 2: Embodied Post-Training Injection -->
  <text x="530" y="136" text-anchor="middle" font-size="21" font-weight="500" fill="#274463">具身能力注入</text>

  <rect x="372" y="168" width="316" height="252" rx="16" fill="#E9EFF5" stroke="#5B7FA6" stroke-width="1.5"/>
  <rect x="398" y="196" width="264" height="54" rx="10" fill="#FFFFFF" stroke="#B9CADE" stroke-width="1.1"/>
  <text x="530" y="231" text-anchor="middle" font-size="21" font-weight="500" fill="#274463">原生 3D 几何定位</text>

  <rect x="398" y="268" width="264" height="54" rx="10" fill="#FFFFFF" stroke="#B9CADE" stroke-width="1.1"/>
  <text x="530" y="303" text-anchor="middle" font-size="21" font-weight="500" fill="#274463">接触点与可供性预测</text>

  <rect x="398" y="340" width="264" height="54" rx="10" fill="#FFFFFF" stroke="#B9CADE" stroke-width="1.1"/>
  <text x="530" y="375" text-anchor="middle" font-size="21" font-weight="500" fill="#274463">物理感知与长程规划</text>

  <!-- Arrows Col 2 -> Col 3 -->
  <path d="M 688 232 L 774 196" fill="none" stroke="#4A4741" stroke-width="1.8" marker-end="url(#arr)"/>
  <path d="M 688 294 L 774 294" fill="none" stroke="#4A4741" stroke-width="1.8" marker-end="url(#arr)"/>
  <path d="M 688 356 L 774 396" fill="none" stroke="#4A4741" stroke-width="1.8" marker-end="url(#arr)"/>

  <!-- Column 3: 2026 Representative Examples -->
  <text x="1158" y="136" text-anchor="middle" font-size="21" font-weight="500" fill="#6B6860">2026 代表落地</text>

  <rect x="780" y="148" width="756" height="94" rx="14" fill="#EAF1EC" stroke="#5E8B6A" stroke-width="1.3"/>
  <text x="810" y="190" font-size="23" font-weight="600" fill="#2B5438">Gemini Robotics On-Device &amp; ER 2</text>
  <text x="1506" y="190" text-anchor="end" font-size="19" fill="#2B5438">Google DeepMind</text>
  <text x="810" y="224" font-size="20" fill="#4A4844">Gemma 端侧本地低延迟操作，ER 2 负责视频跟踪与编排</text>

  <rect x="780" y="264" width="756" height="94" rx="14" fill="#F1EFE8" stroke="#D3CEC2" stroke-width="1.3"/>
  <text x="810" y="306" font-size="23" font-weight="600" fill="#1D1C1A">RynnBrain 1.0 / 1.1</text>
  <text x="1506" y="306" text-anchor="end" font-size="19" fill="#6B6860">阿里达摩院</text>
  <text x="810" y="340" font-size="20" fill="#4A4844">2B / 9B 原生 3D 与接触点预测，RynnBrain-VLA 跨本体部署</text>

  <rect x="780" y="380" width="756" height="94" rx="14" fill="#F1EFE8" stroke="#D3CEC2" stroke-width="1.3"/>
  <text x="810" y="422" font-size="23" font-weight="600" fill="#1D1C1A">RoboBrain 2.0</text>
  <text x="1506" y="422" text-anchor="end" font-size="19" fill="#6B6860">智源 BAAI</text>
  <text x="810" y="456" font-size="20" fill="#4A4844">7B / 32B 异构架构，统一可供性、轨迹预测与场景图闭环</text>

  <!-- Clean bottom whitespace -->
</svg>
</body>
</html>
"""


if __name__ == "__main__":
    render("fig-opus-shift", FIG2_OPUS, 1600, 600)
    render("fig-skill-granularity", FIG3_SKILL, 1600, 600)
    render("fig-small-models", FIG4_SMALL_MODELS, 1600, 580)
