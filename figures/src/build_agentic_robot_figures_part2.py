#!/usr/bin/env python3
"""Render Figures 5-7 for agentic-robot-evolution (Anthropic minimal academic style):
- fig-astra-shift.png (1600x580): Node 4 - GPT-6 Astra Direct vs Hybrid & Astranomy data
- fig-generalization-speed.png (1600x620): Node 5 - Redrawn Generalization-Speed frontier + OOD handoff
- fig-architecture.png (1600x600): Node 6 - Final restrained 4-layer Agentic Robot architecture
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

ANTHROPIC_HEAD = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<style>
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


def render(name: str, html_str: str, w: int, h: int) -> Path:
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
    print(f"OK {name}: {w}x{h} ({png_path.stat().st_size // 1024} KB)")
    return png_path


# ==============================================================================
# Figure 5: Node 4 - GPT-6 Astra Direct vs Hybrid & Astranomy Data (1600x580)
# ==============================================================================
FIG5_ASTRA = ANTHROPIC_HEAD + """
<body style="width:1600px;height:580px;">
<svg width="1600" height="580" viewBox="0 0 1600 580" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#4A4741"/>
    </marker>
    <marker id="arr-b" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#3B5978"/>
    </marker>
    <marker id="arr-r" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#C96442"/>
    </marker>
  </defs>

  <rect width="1600" height="580" fill="#FAF9F5"/>

  <!-- Left: Direct vs Hybrid Control Paths -->
  <text x="64" y="68" font-size="28" font-weight="500" fill="#1D1C1A" class="serif">GPT-6 Astra 两种控制路径</text>

  <!-- Direct Lane -->
  <text x="64" y="138" font-size="22" font-weight="500" fill="#8F3D22">Direct 模式（直接输出动作，极慢）</text>

  <rect x="64" y="160" width="176" height="74" rx="12" fill="#F1EFE8" stroke="#D3CEC2" stroke-width="1.2"/>
  <text x="152" y="205" text-anchor="middle" font-size="21" font-weight="500" fill="#1D1C1A">视觉 + 状态</text>

  <line x1="240" y1="197" x2="294" y2="197" stroke="#C96442" stroke-width="1.8" marker-end="url(#arr-r)"/>

  <rect x="298" y="160" width="218" height="74" rx="12" fill="#F6E6DF" stroke="#D97757" stroke-width="1.5"/>
  <text x="407" y="205" text-anchor="middle" font-size="22" font-weight="500" fill="#8F3D22">GPT-6 Astra</text>

  <line x1="516" y1="197" x2="570" y2="197" stroke="#C96442" stroke-width="1.8" marker-end="url(#arr-r)"/>

  <rect x="574" y="160" width="216" height="74" rx="12" fill="#F1EFE8" stroke="#D3CEC2" stroke-width="1.2"/>
  <text x="682" y="205" text-anchor="middle" font-size="21" font-weight="500" fill="#1D1C1A">末端位姿 / 关节</text>

  <!-- Hybrid Lane -->
  <text x="64" y="336" font-size="22" font-weight="500" fill="#274463">Hybrid 模式（保留底层运动先验）</text>

  <rect x="64" y="358" width="176" height="74" rx="12" fill="#F1EFE8" stroke="#D3CEC2" stroke-width="1.2"/>
  <text x="152" y="403" text-anchor="middle" font-size="21" font-weight="500" fill="#1D1C1A">视觉 + 状态</text>

  <line x1="240" y1="395" x2="282" y2="395" stroke="#3B5978" stroke-width="1.8" marker-end="url(#arr-b)"/>

  <rect x="286" y="358" width="194" height="74" rx="12" fill="#EAF1EC" stroke="#5E8B6A" stroke-width="1.3"/>
  <text x="383" y="403" text-anchor="middle" font-size="21" font-weight="500" fill="#2B5438">VLA 提案 (π0.5)</text>

  <line x1="480" y1="395" x2="522" y2="395" stroke="#3B5978" stroke-width="1.8" marker-end="url(#arr-b)"/>

  <rect x="526" y="358" width="264" height="74" rx="12" fill="#E9EFF5" stroke="#5B7FA6" stroke-width="1.5"/>
  <text x="658" y="403" text-anchor="middle" font-size="21" font-weight="500" fill="#274463">Astra 审查（仅改 14.4%）</text>

  <!-- Clean bottom whitespace -->

  <!-- Right: Astranomy Controlled Results (Common 0-100% scale, width=480px) -->
  <text x="890" y="68" font-size="28" font-weight="500" fill="#1D1C1A" class="serif">Astranomy 实测成功率对照</text>
  <text x="1536" y="64" text-anchor="end" font-size="18" fill="#8C8980" class="mono">@yusenthebot</text>

  <!-- Group 1: RoboDojo 10 bimanual tasks -->
  <text x="984" y="142" font-size="22" font-weight="500" fill="#1D1C1A">RoboDojo（10 项双臂任务）</text>

  <text x="968" y="196" text-anchor="end" font-size="20" fill="#274463" font-weight="500">Hybrid</text>
  <rect x="984" y="168" width="230" height="40" rx="8" fill="#5B7FA6"/>
  <text x="1228" y="196" font-size="22" font-weight="600" fill="#274463" class="mono">48%</text>

  <text x="968" y="254" text-anchor="end" font-size="20" fill="#8F3D22" font-weight="500">Direct</text>
  <rect x="984" y="226" width="125" height="40" rx="8" fill="#D97757"/>
  <text x="1123" y="254" font-size="22" font-weight="600" fill="#8F3D22" class="mono">26%</text>

  <!-- Group 2: RoboLab 10 single-arm tasks -->
  <text x="984" y="346" font-size="22" font-weight="500" fill="#1D1C1A">RoboLab（10 项单臂任务）</text>

  <text x="968" y="402" text-anchor="end" font-size="20" fill="#8F3D22" font-weight="500">Direct</text>
  <rect x="984" y="374" width="470" height="40" rx="8" fill="#D97757"/>
  <text x="1468" y="402" font-size="22" font-weight="600" fill="#8F3D22" class="mono">98%</text>

  <text x="968" y="460" text-anchor="end" font-size="20" fill="#274463" font-weight="500">Hybrid</text>
  <rect x="984" y="432" width="442" height="40" rx="8" fill="#5B7FA6"/>
  <text x="1440" y="460" font-size="22" font-weight="600" fill="#274463" class="mono">92%</text>

  <!-- Separate clean baselines (never crossing group headings) -->
  <line x1="984" y1="160" x2="984" y2="274" stroke="#3A3834" stroke-width="1.5"/>
  <line x1="984" y1="366" x2="984" y2="492" stroke="#3A3834" stroke-width="1.5"/>
  <line x1="984" y1="492" x2="1464" y2="492" stroke="#3A3834" stroke-width="1.5"/>
  <text x="984" y="524" text-anchor="middle" font-size="18" fill="#6B6860" class="mono">0%</text>
  <text x="1224" y="524" text-anchor="middle" font-size="18" fill="#6B6860" class="mono">50%</text>
  <text x="1464" y="524" text-anchor="middle" font-size="18" fill="#6B6860" class="mono">100%</text>
</svg>
</body>
</html>
"""

# ==============================================================================
# Figure 6: Node 5 - Redrawn Generalization-Speed Frontier + OOD Handoff (1600x620)
# Reconstructed from Waddle Labs 07:41 & 11:12 + our Post-Training Frontier Push
# ==============================================================================
FIG6_TRADEOFF = ANTHROPIC_HEAD + """
<body style="width:1600px;height:620px;">
<svg width="1600" height="620" viewBox="0 0 1600 620" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-g" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#4D7C5B"/>
    </marker>
    <marker id="arr-r" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#C96442"/>
    </marker>
    <marker id="arr-b" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#274463"/>
    </marker>
    <marker id="arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#4A4741"/>
    </marker>
  </defs>

  <rect width="1600" height="620" fill="#FAF9F5"/>

  <!-- Left: Redrawn Generalization-Speed Curve + Frontier Expansion -->
  <text x="64" y="68" font-size="28" font-weight="500" fill="#1D1C1A" class="serif">泛化与速度：双向切换与小模型推高前沿</text>

  <!-- Axes -->
  <line x1="116" y1="528" x2="940" y2="528" stroke="#3A3834" stroke-width="1.8" marker-end="url(#arr)"/>
  <line x1="116" y1="528" x2="116" y2="118" stroke="#3A3834" stroke-width="1.8" marker-end="url(#arr)"/>
  <text x="90" y="138" text-anchor="end" font-size="21" font-weight="500" fill="#4A4741">泛化</text>
  <text x="932" y="566" text-anchor="end" font-size="21" font-weight="500" fill="#4A4741">执行速度</text>

  <!-- Original frontier curve -->
  <path d="M 176 184 C 370 198, 560 225, 680 326 C 756 392, 796 446, 836 496"
        fill="none" stroke="#9B968D" stroke-width="2.6"/>

  <!-- New pushed-out frontier curve (dashed slate blue) -->
  <path d="M 176 184 C 460 154, 680 176, 816 292"
        fill="none" stroke="#5B7FA6" stroke-width="2.4" stroke-dasharray="7 6"/>

  <!-- Four nodes on base curve -->
  <circle cx="176" cy="184" r="8" fill="#1D1C1A"/>
  <text x="196" y="170" font-size="20" font-weight="500" fill="#1D1C1A">LLMs / VLAs</text>

  <circle cx="486" cy="236" r="8" fill="#1D1C1A"/>
  <text x="476" y="210" text-anchor="end" font-size="19" font-weight="500" fill="#1D1C1A">VLM Code as Policy</text>

  <circle cx="702" cy="348" r="8" fill="#1D1C1A"/>
  <text x="722" y="354" font-size="20" font-weight="500" fill="#1D1C1A">Specialist Policies</text>

  <circle cx="836" cy="496" r="8" fill="#1D1C1A"/>
  <text x="816" y="502" text-anchor="end" font-size="20" font-weight="500" fill="#1D1C1A">Deterministic Code</text>

  <!-- Arrow 1: Push frontier out (PEAR / Fast-RUA / FlashRUA) -->
  <path d="M 508 228 L 634 172" fill="none" stroke="#274463" stroke-width="3.2" marker-end="url(#arr-b)"/>
  <rect x="644" y="120" width="286" height="74" rx="12" fill="#E9EFF5" stroke="#5B7FA6" stroke-width="1.4"/>
  <text x="787" y="151" text-anchor="middle" font-size="20" font-weight="600" fill="#274463">小模型后训练推高前沿</text>
  <text x="787" y="179" text-anchor="middle" font-size="18" fill="#274463">PEAR / Fast-RUA / FlashRUA</text>

  <!-- Arrow 2: Distillation down-right (ACT / FastOPD) -->
  <path d="M 480 264 Q 584 316 664 366" fill="none" stroke="#4D7C5B" stroke-width="2.8" marker-end="url(#arr-g)"/>
  <text x="436" y="322" font-size="20" font-weight="500" fill="#2B5438">蒸馏提速</text>
  <text x="436" y="348" font-size="18" fill="#2B5438">ACT / FastOPD</text>

  <!-- Arrow 3: OOD Escalation up-left (Warm Handoff) -->
  <path d="M 656 426 Q 416 422 214 236" fill="none" stroke="#C96442" stroke-width="2.6" stroke-dasharray="7 5" marker-end="url(#arr-r)"/>
  <text x="206" y="408" font-size="20" font-weight="500" fill="#8F3D22">OOD 升级</text>
  <text x="206" y="434" font-size="18" fill="#8F3D22">Warm Handoff</text>

  <!-- Right: Minimal OOD Surprise Trigger & Handoff -->
  <text x="1030" y="68" font-size="28" font-weight="500" fill="#1D1C1A" class="serif">轻量 OOD 告警与热交接</text>
  <text x="1536" y="64" text-anchor="end" font-size="18" fill="#8C8980" class="mono">@yusenthebot</text>

  <!-- Surprise curve plot -->
  <line x1="1036" y1="306" x2="1536" y2="306" stroke="#3A3834" stroke-width="1.6"/>
  <line x1="1036" y1="306" x2="1036" y2="128" stroke="#3A3834" stroke-width="1.6"/>
  <text x="1050" y="146" font-size="19" fill="#6B6860">预测误差 Surprise</text>

  <!-- Threshold line -->
  <line x1="1036" y1="208" x2="1536" y2="208" stroke="#C96442" stroke-width="1.6" stroke-dasharray="6 5"/>
  <text x="1530" y="198" text-anchor="end" font-size="19" font-weight="500" fill="#C96442">阈值 τ</text>

  <!-- Surprise wave crossing threshold -->
  <path d="M 1054 276 Q 1120 250 1180 264 T 1310 236 T 1404 208 T 1510 148"
        fill="none" stroke="#1D1C1A" stroke-width="2.8" stroke-linecap="round"/>
  <circle cx="1404" cy="208" r="8" fill="#C96442"/>
  <text x="1404" y="242" text-anchor="middle" font-size="20" font-weight="600" fill="#8F3D22">Alarm</text>

  <!-- 3-step handoff sequence below -->
  <rect x="1036" y="352" width="500" height="60" rx="12" fill="#EAF1EC" stroke="#5E8B6A" stroke-width="1.2"/>
  <text x="1286" y="389" text-anchor="middle" font-size="20" font-weight="500" fill="#2B5438">快策略高频执行 + 旁路特征预测 / Spotter</text>

  <line x1="1286" y1="412" x2="1286" y2="444" stroke="#C96442" stroke-width="1.8" marker-end="url(#arr-r)"/>

  <rect x="1036" y="448" width="500" height="60" rx="12" fill="#F6E6DF" stroke="#D97757" stroke-width="1.3"/>
  <text x="1286" y="485" text-anchor="middle" font-size="20" font-weight="500" fill="#8F3D22">越界触发热交接 → 顶层 RUA 拉回分布内</text>

  <!-- Clean whitespace at bottom -->
</svg>
</body>
</html>
"""

# ==============================================================================
# Figure 7: Node 6 - Final Restrained 4-Layer Architecture (Anthropic Academic, 1600x600)
# ==============================================================================
FIG7_ARCH = ANTHROPIC_HEAD + """
<body style="width:1600px;height:600px;">
<svg width="1600" height="600" viewBox="0 0 1600 600" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#4A4741"/>
    </marker>
    <marker id="arr-g" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#4D7C5B"/>
    </marker>
    <marker id="arr-r" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#C96442"/>
    </marker>
  </defs>

  <rect width="1600" height="600" fill="#FAF9F5"/>

  <text x="64" y="68" font-size="28" font-weight="500" fill="#1D1C1A" class="serif">面向真机的完整 Agentic Robot 四层闭环架构</text>
  <text x="1536" y="64" text-anchor="end" font-size="18" fill="#8C8980" class="mono">@yusenthebot</text>

  <!-- 4 Clean Flat Columns (width=326, gap=56 -> 64, 446, 828, 1210; end=1536) -->

  <!-- Layer 1: Top-level RUA + ICL -->
  <rect x="64" y="120" width="326" height="292" rx="16" fill="#F6E6DF" stroke="#D97757" stroke-width="1.3"/>
  <text x="227" y="168" text-anchor="middle" font-size="24" font-weight="600" fill="#8F3D22">顶层 RUA + ICL</text>
  <rect x="92" y="196" width="270" height="52" rx="10" fill="#FFFFFF" stroke="#E4C1B3" stroke-width="1"/>
  <text x="227" y="229" text-anchor="middle" font-size="20" fill="#1D1C1A">长程规划与异常接管</text>
  <rect x="92" y="264" width="270" height="52" rx="10" fill="#FFFFFF" stroke="#E4C1B3" stroke-width="1"/>
  <text x="227" y="297" text-anchor="middle" font-size="20" fill="#1D1C1A">Rollout Context 库</text>
  <rect x="92" y="332" width="270" height="52" rx="10" fill="#FFFFFF" stroke="#E4C1B3" stroke-width="1"/>
  <text x="227" y="365" text-anchor="middle" font-size="20" fill="#1D1C1A">运行时按需抽象</text>

  <!-- Arrow 1 -> 2 -->
  <line x1="390" y1="266" x2="440" y2="266" stroke="#4A4741" stroke-width="2" marker-end="url(#arr)"/>

  <!-- Layer 2: Post-trained Small Model (Key Hub) -->
  <rect x="446" y="120" width="326" height="292" rx="16" fill="#E9EFF5" stroke="#3B5978" stroke-width="2"/>
  <text x="609" y="168" text-anchor="middle" font-size="24" font-weight="600" fill="#274463">后训练小模型中枢</text>
  <rect x="474" y="196" width="270" height="52" rx="10" fill="#FFFFFF" stroke="#B7C9DC" stroke-width="1"/>
  <text x="609" y="229" text-anchor="middle" font-size="20" fill="#1D1C1A">蒸馏 + 仿真 RL 后训练</text>
  <rect x="474" y="264" width="270" height="52" rx="10" fill="#FFFFFF" stroke="#B7C9DC" stroke-width="1"/>
  <text x="609" y="297" text-anchor="middle" font-size="20" fill="#1D1C1A">精简推理 + 3D 工具</text>
  <rect x="474" y="332" width="270" height="52" rx="10" fill="#FFFFFF" stroke="#B7C9DC" stroke-width="1"/>
  <text x="609" y="365" text-anchor="middle" font-size="20" fill="#1D1C1A">直调 VLA 与快策略</text>

  <!-- Arrow 2 -> 3 -->
  <line x1="772" y1="266" x2="822" y2="266" stroke="#4A4741" stroke-width="2" marker-end="url(#arr)"/>

  <!-- Layer 3: Skill Graph + Runtime -->
  <rect x="828" y="120" width="326" height="292" rx="16" fill="#F1EFE8" stroke="#C9C4B8" stroke-width="1.3"/>
  <text x="991" y="168" text-anchor="middle" font-size="24" font-weight="600" fill="#1D1C1A">Skill Graph + Runtime</text>
  <rect x="856" y="196" width="270" height="52" rx="10" fill="#FFFFFF" stroke="#DDD8CE" stroke-width="1"/>
  <text x="991" y="229" text-anchor="middle" font-size="20" fill="#1D1C1A">沉淀高复用 Contract</text>
  <rect x="856" y="264" width="270" height="52" rx="10" fill="#FFFFFF" stroke="#DDD8CE" stroke-width="1"/>
  <text x="991" y="297" text-anchor="middle" font-size="20" fill="#1D1C1A">打通 VLA 与 IK / 导航</text>
  <rect x="856" y="332" width="270" height="52" rx="10" fill="#FFFFFF" stroke="#DDD8CE" stroke-width="1"/>
  <text x="991" y="365" text-anchor="middle" font-size="20" fill="#1D1C1A">安全限幅、超时与校验</text>

  <!-- Arrow 3 -> 4 -->
  <line x1="1154" y1="266" x2="1204" y2="266" stroke="#4A4741" stroke-width="2" marker-end="url(#arr)"/>

  <!-- Layer 4: Execution + OOD Monitor -->
  <rect x="1210" y="120" width="326" height="292" rx="16" fill="#EAF1EC" stroke="#5E8B6A" stroke-width="1.3"/>
  <text x="1373" y="168" text-anchor="middle" font-size="24" font-weight="600" fill="#2B5438">真机执行与 OOD 监测</text>
  <rect x="1238" y="196" width="270" height="52" rx="10" fill="#FFFFFF" stroke="#BED3C3" stroke-width="1"/>
  <text x="1373" y="229" text-anchor="middle" font-size="20" fill="#1D1C1A">高频运动与接触控制</text>
  <rect x="1238" y="264" width="270" height="52" rx="10" fill="#FFFFFF" stroke="#BED3C3" stroke-width="1"/>
  <text x="1373" y="297" text-anchor="middle" font-size="20" fill="#1D1C1A">Surprise / Quick Spotter</text>
  <rect x="1238" y="332" width="270" height="52" rx="10" fill="#FFFFFF" stroke="#BED3C3" stroke-width="1"/>
  <text x="1373" y="365" text-anchor="middle" font-size="20" fill="#1D1C1A">轨迹回流与异常告警</text>

  <!-- Feedback Loop 1 (Sage): Rollout Distillation -> Small Model -->
  <path d="M 1318 412 L 1318 476 L 609 476 L 609 420" fill="none" stroke="#4D7C5B" stroke-width="2.2" marker-end="url(#arr-g)"/>
  <rect x="836" y="458" width="290" height="36" rx="8" fill="#FAF9F5"/>
  <text x="981" y="483" text-anchor="middle" font-size="20" font-weight="500" fill="#2B5438">成功轨迹回流 → 蒸馏与后训练</text>

  <!-- Feedback Loop 2 (Terracotta dashed): OOD Escalation -> Top-level RUA + ICL -->
  <path d="M 1428 412 L 1428 544 L 227 544 L 227 420" fill="none" stroke="#C96442" stroke-width="2.2" stroke-dasharray="8 6" marker-end="url(#arr-r)"/>
  <rect x="650" y="526" width="356" height="36" rx="8" fill="#FAF9F5"/>
  <text x="828" y="551" text-anchor="middle" font-size="20" font-weight="500" fill="#8F3D22">OOD 越界 → 热交接并记入 Context</text>
</svg>
</body>
</html>
"""


if __name__ == "__main__":
    render("fig-astra-shift", FIG5_ASTRA, 1600, 580)
    render("fig-generalization-speed", FIG6_TRADEOFF, 1600, 620)
    render("fig-architecture", FIG7_ARCH, 1600, 600)
