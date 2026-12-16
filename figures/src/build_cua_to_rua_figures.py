#!/usr/bin/env python3
"""Render ultra-minimal Anthropic-style editorial diagrams for `from-computer-use-to-robot-use`.

Visual system:
- Pure monochrome warm editorial palette (#FAF9F5 paper, #F2EFE9 sand, #1F1E1C charcoal, #6E6A63 muted gray)
- Single subtle accent: Anthropic terracotta (#C96442 / #FBF0EC tint) used sparingly for focal points & faults
- Clean geometric sans-serif (NotoSC + PlexMono), generous negative space, minimal word count, crisp structure
"""

from __future__ import annotations

import csv
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE / "_cua_to_rua_html"
WORK.mkdir(exist_ok=True)
OUT_DIR = Path("/Users/yusenthebot/Developer/blog/src/content/posts/from-computer-use-to-robot-use")
OUT_DIR.mkdir(parents=True, exist_ok=True)
FIG_ARCHIVE = HERE.parent

SKYDIVE_BLOG = Path(
    "/Users/yusenthebot/Documents/Codex/2026-12-15/https-openai-com-index-meet-skydive/outputs/工程/Robot_Use_Blog"
)
RAW_IMAGES = SKYDIVE_BLOG / "images"
CALLS_CSV = SKYDIVE_BLOG / "data" / "calls.csv"

NOTO_REG = Path("/Users/yusenthebot/dev/zeno-design-system/fonts/NotoSansSC-Regular.ttf")
NOTO_MED = Path("/Users/yusenthebot/dev/zeno-design-system/fonts/NotoSansSC-Medium.ttf")
MONO_REG = Path("/Users/yusenthebot/dev/zeno-design-system/fonts/IBMPlexMono-Regular.ttf")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# Palette constants (Monochrome + 1 subtle terracotta accent)
BG = "#FAF9F5"
SAND = "#F2EFE9"
CARD = "#FFFFFF"
BORDER = "#D8D3C9"
BORDER_STRONG = "#9E998E"
LINE = "#7C7870"
INK = "#1F1E1C"
MUTED = "#6E6A63"
FAINT = "#9A958C"
ACCENT = "#C96442"
ACCENT_SOFT = "#FBF1ED"
ACCENT_LINE = "#DF9B84"

BASE_CSS = f"""
@font-face {{
  font-family: "Sans";
  src: url("file://{NOTO_REG}") format("truetype");
  font-weight: 400;
  font-style: normal;
  font-display: block;
}}
@font-face {{
  font-family: "Sans";
  src: url("file://{NOTO_MED}") format("truetype");
  font-weight: 500 700;
  font-style: normal;
  font-display: block;
}}
@font-face {{
  font-family: "Mono";
  src: url("file://{MONO_REG}") format("truetype");
  font-weight: 400 600;
  font-style: normal;
  font-display: block;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  background: {BG};
  color: {INK};
  font-family: "Sans", -apple-system, BlinkMacSystemFont, "Helvetica Neue", sans-serif;
  font-variant-numeric: tabular-nums;
  -webkit-font-smoothing: antialiased;
  overflow: hidden;
}}
svg text {{
  font-family: "Sans", -apple-system, BlinkMacSystemFont, sans-serif;
}}
.mono {{
  font-family: "Mono", monospace;
}}
"""


def html_doc(body: str, w: int, h: int) -> str:
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<style>
{BASE_CSS}
html, body {{ width: {w}px; height: {h}px; background: {BG}; }}
</style>
</head>
<body style="width:{w}px;height:{h}px;background:{BG};">
{body}
</body>
</html>
"""


def render_png(name: str, html_str: str, w: int, h: int, to_jpg: bool = False) -> Path:
    html_path = WORK / f"{name}.html"
    png_path = WORK / f"{name}.png"
    html_path.write_text(html_str, encoding="utf-8")
    if png_path.exists():
        png_path.unlink()
    proc = subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--virtual-time-budget=2500",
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

    if to_jpg:
        out_path = OUT_DIR / f"{name}.jpg"
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(png_path),
                "-vf",
                f"scale={w}:{h}:flags=lanczos",
                "-q:v",
                "2",
                str(out_path),
            ],
            check=True,
        )
    else:
        out_path = OUT_DIR / f"{name}.png"
        shutil.copy2(png_path, out_path)

    shutil.copy2(out_path, FIG_ARCHIVE / f"cua-to-rua-{out_path.name}")
    print(f"OK {out_path.name}: {w}x{h} ({out_path.stat().st_size // 1024} KB)")
    return out_path


# ==============================================================================
# 1. Authentic Academic Paper Cover Page (LaTeX / arXiv / NeurIPS style, 1600x900) -> cover.jpg
# ==============================================================================
def build_cover() -> str:
    dual_arm = f"file://{SKYDIVE_BLOG.parent.parent / 'Dual_Arm_R04.png'}"
    noto_serif = Path("/Users/yusenthebot/Library/Fonts/NotoSerifSC-SemiBold.ttf")
    georgia_reg = Path("/System/Library/Fonts/Supplemental/Georgia.ttf")
    georgia_it = Path("/System/Library/Fonts/Supplemental/Georgia Italic.ttf")
    georgia_bold = Path("/System/Library/Fonts/Supplemental/Georgia Bold.ttf")

    body = f"""
<style>
@font-face {{
  font-family: "PaperCN";
  src: url("file://{noto_serif}") format("truetype");
  font-weight: 400 700;
  font-style: normal;
  font-display: block;
}}
@font-face {{
  font-family: "PaperEN";
  src: url("file://{georgia_reg}") format("truetype");
  font-weight: 400;
  font-style: normal;
  font-display: block;
}}
@font-face {{
  font-family: "PaperEN";
  src: url("file://{georgia_it}") format("truetype");
  font-weight: 400;
  font-style: italic;
  font-display: block;
}}
@font-face {{
  font-family: "PaperEN";
  src: url("file://{georgia_bold}") format("truetype");
  font-weight: 700;
  font-style: normal;
  font-display: block;
}}
.p-title {{ font-family: "PaperCN", "PaperEN", "Songti SC", Georgia, serif; }}
.p-serif {{ font-family: "PaperEN", "PaperCN", Georgia, serif; }}
</style>

<div style="position:relative;width:1600px;height:900px;background:#FFFFFF;padding:30px 72px 26px 72px;overflow:hidden;color:#111111;">

  <!-- Running Academic Paper Header -->
  <div style="display:flex;justify-content:space-between;align-items:center;font-size:12.5px;letter-spacing:0.10em;color:#666666;text-transform:uppercase;margin-bottom:12px;">
    <span class="mono">Technical Note · Robot Use Agent</span>
    <span class="mono">December 2026 &nbsp;·&nbsp; @yusenthebot</span>
  </div>

  <!-- Classic Booktabs / NeurIPS Thick Top Rule -->
  <div style="height:2.2px;background:#111111;width:100%;"></div>

  <!-- Centered Paper Title Block -->
  <div style="text-align:center;padding:18px 0 16px 0;">
    <div class="p-title" style="font-size:44px;font-weight:600;line-height:1.18;letter-spacing:-0.015em;color:#111111;">
      从 Computer Use 到 Robot Use
    </div>
    <div class="p-serif" style="margin-top:8px;font-size:18px;font-style:italic;color:#444444;letter-spacing:0.005em;">
      From Computer Use to Robot Use: Streaming Vision, Multi-Camera Verification, and Layered Agentic Control
    </div>
  </div>

  <!-- Classic Thin Bottom Title Rule -->
  <div style="height:0.9px;background:#111111;width:100%;"></div>

  <!-- Centered Author Row -->
  <div class="p-serif" style="text-align:center;margin-top:11px;margin-bottom:18px;font-size:15px;color:#222222;letter-spacing:0.01em;">
    <span style="font-weight:700;">Yusen Xie</span>
    <span class="mono" style="font-size:13px;color:#666666;margin-left:8px;">(@yusenthebot)</span>
    <span style="color:#BBBBBB;margin:0 14px;">|</span>
    <span class="mono" style="font-size:13px;color:#666666;">yusenthebot.github.io/blog</span>
  </div>

  <!-- ================= FIGURE 1 MAIN PLATE (width 1456 x height 552) ================= -->
  <div style="display:flex;align-items:stretch;gap:34px;height:552px;">

    <!-- Left: Crisp 4K Blender Hardware Photography (884 x 552, exact 16:10 ratio) -->
    <div style="position:relative;width:884px;height:552px;border:1px solid #D4D4D4;overflow:hidden;background:#111111;flex-shrink:0;">
      <img src="{dual_arm}" style="width:100%;height:100%;object-fit:cover;display:block;" />

      <!-- Crisp Paper-Style Vector Hardware Callout Overlay -->
      <svg width="884" height="552" viewBox="0 0 884 552" style="position:absolute;inset:0;pointer-events:none;">
        <!-- Subtle top-left badge (a) -->
        <rect x="14" y="14" width="32" height="24" rx="2" fill="rgba(255,255,255,0.92)"/>
        <text x="30" y="30" font-size="13.5" font-weight="700" fill="#111111" text-anchor="middle" class="p-serif">(a)</text>

        <!-- Callout 1: Head Stereo Camera (C2) -->
        <circle cx="268" cy="112" r="4.5" fill="#FFFFFF" stroke="#111111" stroke-width="1.5"/>
        <polyline points="268,112 224,62 192,62" fill="none" stroke="#FFFFFF" stroke-width="1.6"/>
        <rect x="44" y="48" width="148" height="28" rx="3" fill="rgba(17,17,17,0.84)" stroke="rgba(255,255,255,0.35)" stroke-width="1"/>
        <text x="118" y="66" font-size="12.5" fill="#FFFFFF" text-anchor="middle" class="mono">C2 Head Stereo</text>

        <!-- Callout 2: Left Wrist Camera (C3) -->
        <circle cx="408" cy="176" r="4.5" fill="#FFFFFF" stroke="#111111" stroke-width="1.5"/>
        <polyline points="408,176 446,72 470,72" fill="none" stroke="#FFFFFF" stroke-width="1.6"/>
        <rect x="470" y="58" width="138" height="28" rx="3" fill="rgba(17,17,17,0.84)" stroke="rgba(255,255,255,0.35)" stroke-width="1"/>
        <text x="539" y="76" font-size="12.5" fill="#FFFFFF" text-anchor="middle" class="mono">C3 Left Wrist</text>

        <!-- Callout 3: Right Wrist Camera (C4) -->
        <circle cx="548" cy="272" r="4.5" fill="#C96442" stroke="#FFFFFF" stroke-width="1.6"/>
        <polyline points="548,272 642,468 672,468" fill="none" stroke="#FFFFFF" stroke-width="1.6"/>
        <rect x="672" y="454" width="150" height="28" rx="3" fill="rgba(17,17,17,0.86)" stroke="#C96442" stroke-width="1.2"/>
        <text x="747" y="472" font-size="12.5" fill="#FFFFFF" text-anchor="middle" class="mono">C4 Right Wrist</text>

        <!-- Bottom-left quiet hardware spec strip -->
        <rect x="14" y="508" width="328" height="30" rx="3" fill="rgba(255,255,255,0.92)"/>
        <text x="26" y="527" font-size="12" fill="#222222" class="mono">Node 07 → R04/U18-19 · +C1 Room View</text>
      </svg>
    </div>

    <!-- Right: Pure White LaTeX / Academic Monochrome Vector Schematic (538 x 552) -->
    <div style="width:538px;height:552px;flex-shrink:0;">
      <svg width="538" height="552" viewBox="0 0 538 552" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <marker id="p-arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#1A1A1A"/>
          </marker>
          <marker id="p-arr-a" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#C96442"/>
          </marker>
        </defs>

        <!-- Outer pure-white thin frame -->
        <rect x="0.5" y="0.5" width="537" height="551" fill="#FFFFFF" stroke="#D4D4D4" stroke-width="1"/>

        <!-- Panel (b) label -->
        <text x="20" y="30" font-size="13.5" font-weight="700" fill="#111111" class="p-serif">(b)</text>
        <text x="48" y="30" font-size="14" font-weight="600" fill="#111111">Agentic Robot System</text>
        <text x="516" y="30" font-size="11.5" fill="#777777" text-anchor="end" class="mono">Time-Sync · Round-ID</text>
        <line x1="20" y1="42" x2="518" y2="42" stroke="#E5E5E5" stroke-width="1"/>

        <!-- Top Input Row: 4 Cameras + Device Telemetry -->
        <rect x="24" y="58" width="212" height="54" rx="4" fill="#FAFAFA" stroke="#222222" stroke-width="1.2"/>
        <text x="130" y="81" font-size="13.5" font-weight="600" fill="#111111" text-anchor="middle">4× Live Camera Feeds</text>
        <text x="130" y="100" font-size="11.5" fill="#666666" text-anchor="middle">远端 · 头部 · 左右腕</text>

        <rect x="252" y="58" width="212" height="54" rx="4" fill="#FDF5F2" stroke="#C96442" stroke-width="1.3"/>
        <text x="358" y="81" font-size="13.5" font-weight="600" fill="#A64628" text-anchor="middle">BMC / PLC Telemetry</text>
        <text x="358" y="100" font-size="11.5" fill="#A64628" text-anchor="middle">BIOS 认盘 · 非视觉真值</text>

        <!-- Converging Arrows into System 2 -->
        <line x1="130" y1="112" x2="130" y2="144" stroke="#1A1A1A" stroke-width="1.3" marker-end="url(#p-arr)"/>
        <line x1="358" y1="112" x2="358" y2="144" stroke="#C96442" stroke-width="1.3" marker-end="url(#p-arr-a)"/>

        <!-- System 2: Robot Use Agent -->
        <rect x="24" y="150" width="440" height="114" rx="4" fill="#FFFFFF" stroke="#111111" stroke-width="1.8"/>
        <rect x="28" y="154" width="432" height="106" rx="2" fill="none" stroke="#E6E6E6" stroke-width="0.9"/>
        <text x="42" y="179" font-size="16" font-weight="700" fill="#111111" class="p-serif">System 2 · Robot Use Agent</text>
        <text x="448" y="179" font-size="11.5" font-weight="600" fill="#C96442" text-anchor="end" class="mono">~1 Hz · RL Small Model</text>
        <line x1="42" y1="191" x2="448" y2="191" stroke="#EAEAEA" stroke-width="1"/>
        <text x="42" y="216" font-size="13" fill="#333333">全局进度监控 · 任务级 Verifier · 异常动态改计划</text>
        <text x="42" y="244" font-size="14.5" font-style="italic" fill="#111111" class="p-serif">a<tspan dy="3" font-size="10">t</tspan><tspan dy="-3"> ~ π</tspan><tspan dy="3" font-size="10">2</tspan><tspan dy="-3">( · | g, h</tspan><tspan dy="3" font-size="10">t</tspan><tspan dy="-3"> ),</tspan></text>
        <text x="236" y="244" font-size="14.5" font-style="italic" font-weight="700" fill="#C96442" class="p-serif">V = B ∧ L ∧ D ∧ C</text>

        <!-- Connector S2 -> S1 -->
        <line x1="156" y1="264" x2="156" y2="300" stroke="#1A1A1A" stroke-width="1.4" marker-end="url(#p-arr)"/>
        <text x="168" y="286" font-size="11.5" fill="#555555" class="mono">Skill Contract</text>
        <line x1="364" y1="306" x2="364" y2="270" stroke="#1A1A1A" stroke-width="1.2" stroke-dasharray="3 3" marker-end="url(#p-arr)"/>
        <text x="352" y="286" font-size="11.5" fill="#777777" text-anchor="end">证据</text>

        <!-- System 1: Pluggable Manipulation Layer -->
        <rect x="24" y="306" width="440" height="94" rx="4" fill="#FFFFFF" stroke="#222222" stroke-width="1.4"/>
        <text x="42" y="332" font-size="15" font-weight="700" fill="#111111" class="p-serif">System 1 · Manipulation Policy</text>
        <text x="448" y="332" font-size="11.5" fill="#666666" text-anchor="end" class="mono">~30 Hz · Pluggable</text>
        <line x1="42" y1="344" x2="448" y2="344" stroke="#EAEAEA" stroke-width="1"/>
        <!-- 3 clean text columns separated by vertical hairlines -->
        <text x="108" y="375" font-size="13" font-weight="600" fill="#111111" text-anchor="middle">Real2Sim2Real</text>
        <line x1="180" y1="354" x2="180" y2="388" stroke="#DDDDDD" stroke-width="1"/>
        <text x="244" y="375" font-size="13" font-weight="600" fill="#111111" text-anchor="middle">端到端 VLA</text>
        <line x1="308" y1="354" x2="308" y2="388" stroke="#DDDDDD" stroke-width="1"/>
        <text x="380" y="375" font-size="13" font-weight="600" fill="#111111" text-anchor="middle">传统分层规划</text>

        <!-- Connector S1 -> S0 -->
        <line x1="156" y1="400" x2="156" y2="434" stroke="#1A1A1A" stroke-width="1.4" marker-end="url(#p-arr)"/>
        <text x="168" y="421" font-size="11.5" fill="#555555" class="mono">Pose &amp; Force</text>
        <line x1="364" y1="440" x2="364" y2="406" stroke="#1A1A1A" stroke-width="1.2" stroke-dasharray="3 3" marker-end="url(#p-arr)"/>
        <text x="352" y="421" font-size="11.5" fill="#777777" text-anchor="end">接触</text>

        <!-- System 0: Low-Level Control -->
        <rect x="24" y="440" width="440" height="86" rx="4" fill="#FAFAFA" stroke="#222222" stroke-width="1.4"/>
        <text x="42" y="467" font-size="15" font-weight="700" fill="#111111" class="p-serif">System 0 · Low-Level Control</text>
        <text x="448" y="467" font-size="11.5" fill="#666666" text-anchor="end" class="mono">1 kHz</text>
        <text x="42" y="501" font-size="13" fill="#444444">关节伺服跟踪  ·  夹爪阻抗力控  ·  <tspan fill="#C96442" font-weight="600">本地安全急停</tspan></text>

        <!-- Clean Right-Edge Closed-Loop Feedback Line -->
        <path d="M 464 483 L 504 483 L 504 85 L 470 85" fill="none" stroke="#444444" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#p-arr)"/>
        <text x="518" y="294" font-size="11" fill="#666666" text-anchor="middle" transform="rotate(90 518 294)" class="mono">CONTINUOUS FEEDBACK LOOP</text>
      </svg>
    </div>
  </div>

  <!-- Classic Paper Figure 1 Caption at Bottom -->
  <div class="p-serif" style="margin-top:14px;font-size:13.5px;line-height:1.48;color:#333333;display:flex;justify-content:space-between;align-items:baseline;">
    <div>
      <span style="font-weight:700;color:#111111;">Figure 1.</span>
      <span style="font-style:italic;">(a)</span> Mobile dual-arm server deployment at R04 (39 skill calls; 16 calls / 36.6% remain after flush seating due to undetected drive D04).
      <span style="font-style:italic;margin-left:6px;">(b)</span> Layered Agentic Robot System combining four real-time camera streams with hardware telemetry under brute-force RL post-training.
    </div>
  </div>
</div>
"""
    return html_doc(body, 1600, 900)


# ==============================================================================
# 2. CUA vs RUA Dual Control Loops (1600x660) -> fig-cua-to-rua.png
# ==============================================================================
def build_cua_to_rua() -> str:
    body = f"""
<svg width="1600" height="660" viewBox="0 0 1600 660" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{LINE}"/>
    </marker>
    <marker id="arr-a" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{ACCENT}"/>
    </marker>
  </defs>

  <rect width="1600" height="660" fill="{BG}"/>

  <!-- Header -->
  <text x="64" y="68" font-size="28" font-weight="500" fill="{INK}">从 CUA 到 RUA：控制闭环对比</text>
  <text x="1536" y="64" font-size="15" fill="{FAINT}" text-anchor="end" class="mono">@yusenthebot</text>

  <!-- ================= ROW 1: CUA (Skydive) ================= -->
  <rect x="64" y="102" width="1472" height="206" rx="16" fill="{SAND}" stroke="{BORDER}" stroke-width="1.2"/>
  <text x="96" y="138" font-size="17" font-weight="600" fill="{INK}">CUA（Skydive）</text>
  <text x="242" y="138" font-size="15" fill="{MUTED}">数字桌面 · 面板已标出文字提示</text>

  <!-- Node 1: Desktop stream -->
  <rect x="96" y="160" width="268" height="96" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.4"/>
  <!-- 3 tiny filmstrip frames -->
  <rect x="118" y="182" width="32" height="24" rx="4" fill="{SAND}" stroke="{BORDER}" stroke-width="1"/>
  <rect x="156" y="182" width="32" height="24" rx="4" fill="{SAND}" stroke="{BORDER}" stroke-width="1"/>
  <rect x="194" y="182" width="36" height="24" rx="4" fill="{INK}"/>
  <text x="212" y="198" font-size="10" fill="{CARD}" text-anchor="middle" class="mono">LIVE</text>
  <text x="118" y="232" font-size="16" font-weight="500" fill="{INK}">单路桌面视频流</text>

  <line x1="364" y1="208" x2="438" y2="208" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>

  <!-- Node 2: Streaming CUA -->
  <rect x="448" y="160" width="300" height="96" rx="12" fill="{CARD}" stroke="{BORDER_STRONG}" stroke-width="1.6"/>
  <text x="598" y="200" font-size="18" font-weight="600" fill="{INK}" text-anchor="middle">实时流式决策模型</text>
  <text x="598" y="228" font-size="14" fill="{MUTED}" text-anchor="middle">进度监控 · 选项判断</text>

  <line x1="748" y1="208" x2="822" y2="208" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>

  <!-- Node 3: UI Click -->
  <rect x="832" y="160" width="268" height="96" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.4"/>
  <text x="966" y="200" font-size="17" font-weight="500" fill="{INK}" text-anchor="middle">离散键鼠点击</text>
  <text x="966" y="228" font-size="14" fill="{MUTED}" text-anchor="middle" class="mono">click(option)</text>

  <line x1="1100" y1="208" x2="1174" y2="208" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>

  <!-- Node 4: UI State -->
  <rect x="1184" y="160" width="316" height="96" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.4"/>
  <text x="1342" y="200" font-size="17" font-weight="500" fill="{INK}" text-anchor="middle">界面文字回显</text>
  <text x="1342" y="228" font-size="14" fill="{MUTED}" text-anchor="middle">零接触风险 · 状态全可见</text>

  <!-- Clean dashed return loop for Row 1 -->
  <path d="M 1342 256 L 1342 284 Q 1342 290 1334 290 L 238 290 Q 230 290 230 284 L 230 264" fill="none" stroke="{BORDER_STRONG}" stroke-width="1.4" stroke-dasharray="5 5" marker-end="url(#arr)"/>

  <!-- ================= BRIDGE PILL ================= -->
  <line x1="598" y1="308" x2="598" y2="380" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#arr-a)"/>
  <rect x="424" y="330" width="348" height="34" rx="17" fill="{ACCENT_SOFT}" stroke="{ACCENT_LINE}" stroke-width="1.2"/>
  <text x="598" y="352" font-size="14.5" font-weight="600" fill="{ACCENT}" text-anchor="middle">同源底座：连续视频流 × 暴力 RL</text>

  <!-- ================= ROW 2: RUA (Physical World) ================= -->
  <rect x="64" y="388" width="1472" height="226" rx="16" fill="{SAND}" stroke="{BORDER_STRONG}" stroke-width="1.4"/>
  <text x="96" y="424" font-size="17" font-weight="600" fill="{INK}">RUA（Robot Use Agent）</text>
  <text x="316" y="424" font-size="15" fill="{MUTED}">物理工位 · 无屏幕提示，需多路实证</text>

  <!-- Node 1: 4 Cameras + Device IO -->
  <rect x="96" y="446" width="268" height="106" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.4"/>
  <text x="230" y="486" font-size="17" font-weight="600" fill="{INK}" text-anchor="middle">4 路相机 + 设备 IO</text>
  <text x="230" y="514" font-size="13.5" fill="{MUTED}" text-anchor="middle">远端 · 头部 · 双腕 · BMC/PLC</text>

  <line x1="364" y1="499" x2="438" y2="499" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#arr-a)"/>

  <!-- Node 2: Distilled Small-Model RUA (Single Focal Highlight) -->
  <rect x="448" y="446" width="300" height="106" rx="12" fill="{ACCENT_SOFT}" stroke="{ACCENT}" stroke-width="2"/>
  <text x="598" y="486" font-size="18" font-weight="600" fill="{INK}" text-anchor="middle">蒸馏小模型 RUA</text>
  <text x="598" y="514" font-size="14" fill="{ACCENT}" text-anchor="middle">全局进度 · 独立 Verifier · 改计划</text>

  <line x1="748" y1="499" x2="822" y2="499" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>

  <!-- Node 3: System 1 + System 0 -->
  <rect x="832" y="446" width="268" height="106" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.4"/>
  <text x="966" y="486" font-size="17" font-weight="500" fill="{INK}" text-anchor="middle">System 1 / 0 执行</text>
  <text x="966" y="514" font-size="13.5" fill="{MUTED}" text-anchor="middle">原子技能 / VLA / 运控</text>

  <line x1="1100" y1="499" x2="1174" y2="499" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>

  <!-- Node 4: Physical Station -->
  <rect x="1184" y="446" width="316" height="106" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.4"/>
  <text x="1342" y="486" font-size="17" font-weight="500" fill="{INK}" text-anchor="middle">物理工位状态</text>
  <text x="1342" y="514" font-size="13.5" fill="{MUTED}" text-anchor="middle">真实接触 · 视觉与设备交叉核验</text>

  <!-- Clean return loop for Row 2 -->
  <path d="M 1342 552 L 1342 586 Q 1342 592 1334 592 L 238 592 Q 230 592 230 586 L 230 560" fill="none" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#arr-a)"/>
</svg>
"""
    return html_doc(body, 1600, 660)


# ==============================================================================
# 3. Clean Mission Action Flow + Fault Recovery Branches + 39-Call Barcode (1600x760) -> fig-trace.png
# ==============================================================================
def build_trace() -> str:
    rows = []
    with CALLS_CSV.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows.append(
                {
                    "id": int(row["id"]),
                    "group": row["group"],
                    "start": float(row["start_s"]),
                    "end": float(row["end_s"]),
                    "status": row["status"],
                }
            )

    lanes = [
        ("AGV", "底盘", 514),
        ("LR", "双臂", 554),
        ("L", "左臂", 594),
        ("R", "右臂", 634),
        ("SYS", "系统", 674),
    ]
    lane_y = {k: y for k, _, y in lanes}

    x0 = 148.0
    x1 = 1528.0
    t_max = 101.5

    def tx(t: float) -> float:
        return x0 + (t / t_max) * (x1 - x0)

    seat_x = tx(63.865)
    end_x = tx(100.791)

    bars_svg = []
    for r in rows:
        y = lane_y[r["group"]]
        bx = tx(r["start"])
        bw = max(6.0, tx(r["end"]) - bx)
        if r["status"] in ("BLOCKED", "FAULT"):
            bars_svg.append(
                f'<rect x="{bx:.1f}" y="{y - 10}" width="{bw:.1f}" height="20" rx="3" fill="{ACCENT_SOFT}" stroke="{ACCENT}" stroke-width="2.2"/>'
            )
        else:
            fill = INK if r["id"] > 23 else "#6E6A63"
            bars_svg.append(
                f'<rect x="{bx:.1f}" y="{y - 9}" width="{bw:.1f}" height="18" rx="3" fill="{fill}" opacity="0.88"/>'
            )

    grid_svg = []
    for t in (0, 20, 40, 60, 80, 100):
        gx = tx(t)
        grid_svg.append(f'<line x1="{gx:.1f}" y1="490" x2="{gx:.1f}" y2="696" stroke="#E8E4DC" stroke-width="1"/>')
        grid_svg.append(f'<text x="{gx:.1f}" y="718" font-size="13.5" fill="{FAINT}" text-anchor="middle" class="mono">{t}s</text>')

    lane_svg = []
    for _, label, y in lanes:
        lane_svg.append(f'<line x1="{x0:.1f}" y1="{y}" x2="{x1:.1f}" y2="{y}" stroke="#E6E2D9" stroke-width="1"/>')
        lane_svg.append(f'<text x="128" y="{y + 5}" font-size="15" fill="{MUTED}" text-anchor="end">{label}</text>')

    f15 = next(r for r in rows if r["id"] == 15)
    f15_cx = tx((f15["start"] + f15["end"]) / 2)
    f28 = next(r for r in rows if r["id"] == 28)
    f28_cx = tx((f28["start"] + f28["end"]) / 2)

    body = f"""
<svg width="1600" height="760" viewBox="0 0 1600 760" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{LINE}"/>
    </marker>
    <marker id="arr-a" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{ACCENT}"/>
    </marker>
  </defs>

  <rect width="1600" height="760" fill="{BG}"/>

  <!-- Header -->
  <text x="64" y="64" font-size="28" font-weight="500" fill="{INK}">Node 07 装机动作流、双故障恢复与 39 次调用时序</text>
  <text x="1536" y="60" font-size="15" fill="{FAINT}" text-anchor="end" class="mono">@yusenthebot</text>

  <!-- ================= UPPER: Minimal Sculptural Action & Recovery Spine ================= -->
  <rect x="64" y="94" width="1472" height="332" rx="16" fill="{SAND}" stroke="{BORDER}" stroke-width="1.2"/>

  <!-- Post-seating subtle tint zone on right half -->
  <rect x="876" y="106" width="648" height="308" rx="12" fill="{BG}" stroke="{BORDER}" stroke-width="1" stroke-dasharray="5 5"/>
  <text x="900" y="136" font-size="14" font-weight="600" fill="{ACCENT}">外观已齐平 · 仍剩 16 次调用（36.6%）</text>
  <text x="96" y="136" font-size="14" font-weight="500" fill="{MUTED}">机箱就位前 · 前 23 次调用（63.4%）</text>

  <!-- 5 Main Spine Nodes (Y = 162..240) -->
  <!-- Node 1 -->
  <rect x="96" y="162" width="204" height="78" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>
  <text x="198" y="196" font-size="17" font-weight="600" fill="{INK}" text-anchor="middle">取料与转运</text>
  <text x="198" y="220" font-size="13" fill="{MUTED}" text-anchor="middle" class="mono">#1-14 · 对接 R04</text>

  <line x1="300" y1="201" x2="362" y2="201" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>

  <!-- Node 2 (Fault 1 trigger) -->
  <rect x="372" y="162" width="196" height="78" rx="12" fill="{ACCENT_SOFT}" stroke="{ACCENT}" stroke-width="1.8"/>
  <text x="470" y="196" font-size="17" font-weight="600" fill="{INK}" text-anchor="middle">导轨推入</text>
  <text x="470" y="220" font-size="13" font-weight="600" fill="{ACCENT}" text-anchor="middle" class="mono">#15 受阻 · 43.1s</text>

  <line x1="568" y1="201" x2="630" y2="201" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>

  <!-- Node 3 (Seat #23 Milestone) -->
  <rect x="640" y="162" width="196" height="78" rx="12" fill="{CARD}" stroke="{INK}" stroke-width="1.8"/>
  <text x="738" y="196" font-size="17" font-weight="600" fill="{INK}" text-anchor="middle">机箱就位</text>
  <text x="738" y="220" font-size="13" fill="{MUTED}" text-anchor="middle" class="mono">#23 · 63.9s</text>

  <line x1="836" y1="201" x2="914" y2="201" stroke="{INK}" stroke-width="2" marker-end="url(#arr)"/>

  <!-- Node 4 (Fault 2 trigger) -->
  <rect x="924" y="162" width="224" height="78" rx="12" fill="{ACCENT_SOFT}" stroke="{ACCENT}" stroke-width="1.8"/>
  <text x="1036" y="196" font-size="17" font-weight="600" fill="{INK}" text-anchor="middle">锁紧与自检</text>
  <text x="1036" y="220" font-size="13" font-weight="600" fill="{ACCENT}" text-anchor="middle" class="mono">#28 缺盘 D04 · 76.5s</text>

  <line x1="1148" y1="201" x2="1280" y2="201" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>

  <!-- Node 5 (Final Verified Undock) -->
  <rect x="1290" y="162" width="206" height="78" rx="12" fill="{INK}"/>
  <text x="1393" y="196" font-size="17" font-weight="600" fill="{CARD}" text-anchor="middle">复检撤离</text>
  <text x="1393" y="220" font-size="13" fill="#D5D0C6" text-anchor="middle" class="mono">#38-39 · 100.8s</text>

  <!-- ===== Clean Stepped Fault Recovery Loop A (Under Node 2 -> Node 3) ===== -->
  <path d="M 470 240 L 470 268 L 233 268 L 233 288" fill="none" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#arr-a)"/>

  <rect x="150" y="294" width="166" height="62" rx="10" fill="{CARD}" stroke="{ACCENT_LINE}" stroke-width="1.3"/>
  <text x="233" y="321" font-size="14.5" font-weight="500" fill="{INK}" text-anchor="middle">回撤 18 mm</text>
  <text x="233" y="342" font-size="12" fill="{MUTED}" text-anchor="middle" class="mono">#16 retract</text>

  <line x1="316" y1="325" x2="330" y2="325" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#arr-a)"/>

  <rect x="336" y="294" width="194" height="62" rx="10" fill="{CARD}" stroke="{ACCENT_LINE}" stroke-width="1.3"/>
  <text x="433" y="321" font-size="14.5" font-weight="500" fill="{INK}" text-anchor="middle">左稳 · 右臂复位限位</text>
  <text x="433" y="342" font-size="12" fill="{MUTED}" text-anchor="middle" class="mono">#17-19 reset</text>

  <line x1="530" y1="325" x2="544" y2="325" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#arr-a)"/>

  <rect x="550" y="294" width="160" height="62" rx="10" fill="{CARD}" stroke="{ACCENT_LINE}" stroke-width="1.3"/>
  <text x="630" y="321" font-size="14.5" font-weight="500" fill="{INK}" text-anchor="middle">重抓再推入</text>
  <text x="630" y="342" font-size="12" fill="{MUTED}" text-anchor="middle" class="mono">#20-22 align</text>

  <path d="M 710 325 L 738 325 L 738 248" fill="none" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#arr-a)"/>

  <!-- ===== Crisp Loop B (Under Node 4 -> Node 5) ===== -->
  <path d="M 1036 240 L 1036 268 L 972 268 L 972 288" fill="none" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#arr-a)"/>

  <rect x="898" y="294" width="148" height="62" rx="10" fill="{CARD}" stroke="{ACCENT_LINE}" stroke-width="1.3"/>
  <text x="972" y="321" font-size="14.5" font-weight="500" fill="{INK}" text-anchor="middle">左臂支撑</text>
  <text x="972" y="342" font-size="12" fill="{MUTED}" text-anchor="middle" class="mono">#29-30 hold</text>

  <line x1="1046" y1="325" x2="1062" y2="325" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#arr-a)"/>

  <rect x="1068" y="294" width="176" height="62" rx="10" fill="{CARD}" stroke="{ACCENT_LINE}" stroke-width="1.3"/>
  <text x="1156" y="321" font-size="14.5" font-weight="500" fill="{INK}" text-anchor="middle">抽出 94 mm 核码</text>
  <text x="1156" y="342" font-size="12" fill="{MUTED}" text-anchor="middle" class="mono">#31-34 extract</text>

  <line x1="1244" y1="325" x2="1260" y2="325" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#arr-a)"/>

  <rect x="1266" y="294" width="150" height="62" rx="10" fill="{CARD}" stroke="{ACCENT_LINE}" stroke-width="1.3"/>
  <text x="1341" y="321" font-size="14.5" font-weight="500" fill="{INK}" text-anchor="middle">重插回位</text>
  <text x="1341" y="342" font-size="12" fill="{MUTED}" text-anchor="middle" class="mono">#35-37 reseat</text>

  <path d="M 1416 325 L 1446 325 L 1446 248" fill="none" stroke="{ACCENT}" stroke-width="1.6" marker-end="url(#arr-a)"/>

  <!-- ================= LOWER: Minimal 5-Lane Barcode (calls.csv) ================= -->
  <rect x="64" y="450" width="1472" height="284" rx="16" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>

  <!-- Subtle post-seating sand wash -->
  <rect x="{seat_x:.1f}" y="486" width="{end_x - seat_x + 8:.1f}" height="212" rx="6" fill="{SAND}"/>
  <line x1="{seat_x:.1f}" y1="472" x2="{seat_x:.1f}" y2="700" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 4"/>
  <text x="{seat_x - 10:.1f}" y="478" font-size="13" fill="{MUTED}" text-anchor="end" class="mono">63.9s 机箱就位</text>
  <text x="{seat_x + 10:.1f}" y="478" font-size="13" font-weight="600" fill="{ACCENT}" class="mono">剩余 16 次 · 36.9s</text>

  {''.join(grid_svg)}
  {''.join(lane_svg)}
  {''.join(bars_svg)}

  <!-- Minimal Fault Callout Labels -->
  <text x="{f15_cx:.1f}" y="536" font-size="12.5" font-weight="600" fill="{ACCENT}" text-anchor="middle">#15 受阻</text>
  <text x="{f28_cx:.1f}" y="656" font-size="12.5" font-weight="600" fill="{ACCENT}" text-anchor="middle">#28 缺盘</text>
</svg>
"""
    return html_doc(body, 1600, 760)


# ==============================================================================
# 4. Minimal Floorplan + Verification Strip + 4 Renders (1600x1140) -> fig-views.jpg
# ==============================================================================
def build_views() -> str:
    wide = f"file://{RAW_IMAGES / 'wide634.jpg'}"
    head = f"file://{RAW_IMAGES / 'head634.jpg'}"
    left = f"file://{RAW_IMAGES / 'Left634.jpg'}"
    right = f"file://{RAW_IMAGES / 'Right634.jpg'}"

    def cam_card(img_uri: str, code: str, title: str, sub: str, highlight: bool = False) -> str:
        border = ACCENT if highlight else BORDER
        code_bg = ACCENT if highlight else INK
        return f"""
        <div style="border:1.4px solid {border};border-radius:14px;background:{CARD};overflow:hidden;">
          <div style="padding:12px 18px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid {BORDER};">
            <div style="display:flex;align-items:center;gap:10px;">
              <span class="mono" style="padding:2px 8px;border-radius:5px;background:{code_bg};color:{CARD};font-size:12.5px;font-weight:600;">{code}</span>
              <span style="font-size:17px;font-weight:600;color:{INK};">{title}</span>
            </div>
            <span style="font-size:14px;color:{MUTED};">{sub}</span>
          </div>
          <div style="width:100%;height:316px;overflow:hidden;background:{INK};">
            <img src="{img_uri}" style="width:100%;height:100%;object-fit:cover;display:block;" />
          </div>
        </div>
        """

    top_svg = f"""
<svg width="1472" height="252" viewBox="0 0 1472 252" xmlns="http://www.w3.org/2000/svg" style="display:block;">
  <!-- Left: Clean Minimal Floorplan (840 x 252) -->
  <rect x="0" y="0" width="840" height="252" rx="14" fill="{SAND}" stroke="{BORDER}" stroke-width="1.2"/>

  <!-- Racks right side -->
  <rect x="742" y="28" width="72" height="58" rx="6" fill="#D5D0C6"/>
  <text x="778" y="62" font-size="13" fill="{MUTED}" text-anchor="middle" class="mono">R03</text>
  <rect x="742" y="96" width="72" height="66" rx="6" fill="{INK}"/>
  <text x="778" y="134" font-size="14" font-weight="600" fill="{CARD}" text-anchor="middle" class="mono">R04</text>
  <rect x="742" y="172" width="72" height="54" rx="6" fill="#D5D0C6"/>
  <text x="778" y="204" font-size="13" fill="{MUTED}" text-anchor="middle" class="mono">R05</text>

  <!-- Cart 01 -->
  <rect x="180" y="34" width="94" height="48" rx="8" fill="{CARD}" stroke="{BORDER_STRONG}" stroke-width="1.4"/>
  <text x="227" y="63" font-size="13.5" font-weight="500" fill="{INK}" text-anchor="middle" class="mono">Cart 01</text>

  <!-- Clean dashed L-path -->
  <path d="M 227 82 L 227 130 L 560 130" fill="none" stroke="{BORDER_STRONG}" stroke-width="1.6" stroke-dasharray="5 5"/>
  <text x="394" y="120" font-size="12.5" fill="{MUTED}" text-anchor="middle">转 90° 后 C2 丢失料车，C1 仍锁定</text>

  <!-- C1 wide terracotta FOV cone -->
  <polygon points="46,216 146,26 736,26 736,220" fill="{ACCENT}" opacity="0.09"/>
  <line x1="46" y1="216" x2="146" y2="26" stroke="{ACCENT}" stroke-width="1.3" stroke-dasharray="4 4"/>
  <line x1="46" y1="216" x2="736" y2="216" stroke="{ACCENT}" stroke-width="1.3" stroke-dasharray="4 4"/>
  <rect x="30" y="202" width="32" height="26" rx="6" fill="{ACCENT}"/>
  <text x="46" y="220" font-size="12" font-weight="600" fill="{CARD}" text-anchor="middle" class="mono">C1</text>
  <rect x="68" y="202" width="102" height="26" rx="5" fill="{SAND}"/>
  <text x="74" y="220" font-size="13.5" font-weight="500" fill="{ACCENT}">远端固定相机</text>

  <!-- C2 head cone -->
  <polygon points="622,130 742,84 742,176" fill="{INK}" opacity="0.09"/>
  <!-- C3/C4 wrist cones -->
  <polygon points="670,108 742,96 742,122" fill="{INK}" opacity="0.16"/>
  <polygon points="670,152 742,136 742,166" fill="{INK}" opacity="0.16"/>

  <!-- Robot box -->
  <rect x="562" y="98" width="68" height="64" rx="10" fill="{CARD}" stroke="{INK}" stroke-width="1.8"/>
  <text x="590" y="135" font-size="12.5" font-weight="600" fill="{INK}" text-anchor="middle">双臂</text>
  <circle cx="628" cy="130" r="11" fill="{INK}"/>
  <text x="628" y="134" font-size="10.5" font-weight="600" fill="{CARD}" text-anchor="middle" class="mono">C2</text>
  <line x1="630" y1="110" x2="668" y2="108" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>
  <line x1="630" y1="150" x2="668" y2="152" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>
  <circle cx="670" cy="108" r="10.5" fill="#5A5751"/>
  <text x="670" y="112" font-size="10" font-weight="600" fill="{CARD}" text-anchor="middle" class="mono">C3</text>
  <circle cx="670" cy="152" r="10.5" fill="#5A5751"/>
  <text x="670" y="156" font-size="10" font-weight="600" fill="{CARD}" text-anchor="middle" class="mono">C4</text>

  <!-- Right: Ultra-Clean Verification Formula Card (608 x 252) -->
  <rect x="864" y="0" width="608" height="252" rx="14" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>
  <text x="894" y="42" font-size="17" font-weight="600" fill="{INK}">验收条件</text>
  <text x="1442" y="42" font-size="18" font-weight="600" fill="{INK}" text-anchor="end" class="mono">V = B ∧ L ∧ D ∧ C</text>
  <line x1="894" y1="58" x2="1442" y2="58" stroke="{BORDER}" stroke-width="1"/>

  <!-- 4 crisp horizontal evidence pills -->
  <rect x="894" y="74" width="264" height="68" rx="10" fill="{SAND}"/>
  <text x="914" y="103" font-size="15.5" font-weight="600" fill="{INK}">B · 机位匹配</text>
  <text x="914" y="127" font-size="13" fill="{MUTED}">C2 头部读取 R04</text>

  <rect x="1178" y="74" width="264" height="68" rx="10" fill="{SAND}"/>
  <text x="1198" y="103" font-size="15.5" font-weight="600" fill="{INK}">L · 双侧锁扣</text>
  <text x="1198" y="127" font-size="13" fill="{MUTED}">C3 / C4 双腕核对</text>

  <rect x="894" y="158" width="264" height="68" rx="10" fill="{ACCENT_SOFT}" stroke="{ACCENT}" stroke-width="1.5"/>
  <text x="914" y="187" font-size="15.5" font-weight="600" fill="{ACCENT}">D · BIOS 认盘</text>
  <text x="914" y="211" font-size="13" fill="{ACCENT}">视觉不可见 · 需设备 IO</text>

  <rect x="1178" y="158" width="264" height="68" rx="10" fill="{SAND}"/>
  <text x="1198" y="187" font-size="15.5" font-weight="600" fill="{INK}">C · 撤离净空</text>
  <text x="1198" y="211" font-size="13" fill="{MUTED}">C1 远端全景确认</text>
</svg>
"""

    body = f"""
<div style="position:relative;width:1600px;height:1140px;background:{BG};padding:34px 64px;">
  <!-- Header -->
  <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:22px;">
    <div style="font-size:28px;font-weight:500;color:{INK};">四路实时相机视角与多模态验收</div>
    <div class="mono" style="font-size:15px;color:{FAINT};">@yusenthebot</div>
  </div>

  <!-- Top Floorplan + Verification Strip -->
  <div style="margin-bottom:22px;">
    {top_svg}
  </div>

  <!-- 2x2 Real Blender Renders -->
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;">
    {cam_card(wide, "C1", "远端固定相机", "全局进度 · 撤离净空", highlight=True)}
    {cam_card(head, "C2", "头部双目相机", "第一人称导航 · R04 机位")}
    {cam_card(left, "C3", "左腕手眼相机", "把手夹持 · 左侧锁扣")}
    {cam_card(right, "C4", "右腕手眼相机", "D04 94mm 托盘 · 条码")}
  </div>
</div>
"""
    return html_doc(body, 1600, 1140)


# ==============================================================================
# 5. Ultra-Clean Nested Anthropic-Style Architecture (1600x740) -> fig-architecture.png
# ==============================================================================
def build_architecture() -> str:
    body = f"""
<svg width="1600" height="740" viewBox="0 0 1600 740" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{LINE}"/>
    </marker>
    <marker id="arr-a" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{ACCENT}"/>
    </marker>
  </defs>

  <rect width="1600" height="740" fill="{BG}"/>

  <!-- Header -->
  <text x="64" y="64" font-size="28" font-weight="500" fill="{INK}">Agentic Robot System 三层架构</text>
  <text x="1536" y="60" font-size="15" fill="{FAINT}" text-anchor="end" class="mono">@yusenthebot</text>

  <!-- Outer Rounded Runtime Shell -->
  <rect x="64" y="92" width="1472" height="608" rx="20" fill="{SAND}" stroke="{BORDER_STRONG}" stroke-width="1.5"/>
  <text x="98" y="130" font-size="16" font-weight="600" fill="{INK}">外层 Agentic Runtime</text>
  <text x="290" y="130" font-size="14.5" fill="{MUTED}">通信 · 对时校验 · 技能库与策略调度</text>

  <!-- Left minimal frequency column -->
  <text x="116" y="230" font-size="13" font-weight="600" fill="{ACCENT}" text-anchor="middle" class="mono">~1 Hz</text>
  <text x="116" y="422" font-size="13" fill="{MUTED}" text-anchor="middle" class="mono">~30 Hz</text>
  <text x="116" y="598" font-size="13" fill="{MUTED}" text-anchor="middle" class="mono">1 kHz</text>

  <!-- ==================== SYSTEM 2 (Focal Terracotta Border) ==================== -->
  <rect x="164" y="156" width="1044" height="148" rx="14" fill="{CARD}" stroke="{ACCENT}" stroke-width="2"/>
  <text x="196" y="208" font-size="22" font-weight="600" fill="{INK}">System 2</text>
  <text x="196" y="236" font-size="15" font-weight="500" fill="{ACCENT}">Robot Use Agent</text>
  <text x="196" y="262" font-size="13" fill="{MUTED}">蒸馏后训练小模型</text>

  <line x1="366" y1="180" x2="366" y2="280" stroke="{BORDER}" stroke-width="1.2"/>

  <!-- 3 clean connected stages inside System 2 -->
  <rect x="396" y="186" width="222" height="88" rx="10" fill="{SAND}"/>
  <text x="507" y="224" font-size="16" font-weight="600" fill="{INK}" text-anchor="middle">多路流式感知</text>
  <text x="507" y="248" font-size="13" fill="{MUTED}" text-anchor="middle">4 路相机 + 遥测</text>

  <line x1="618" y1="230" x2="660" y2="230" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#arr-a)"/>

  <rect x="670" y="186" width="242" height="88" rx="10" fill="{ACCENT_SOFT}" stroke="{ACCENT_LINE}" stroke-width="1.3"/>
  <text x="791" y="224" font-size="16" font-weight="600" fill="{INK}" text-anchor="middle">进度监控 &amp; Verifier</text>
  <text x="791" y="248" font-size="13.5" font-weight="600" fill="{ACCENT}" text-anchor="middle" class="mono">V = B ∧ L ∧ D ∧ C</text>

  <line x1="912" y1="230" x2="954" y2="230" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#arr-a)"/>

  <rect x="964" y="186" width="214" height="88" rx="10" fill="{SAND}"/>
  <text x="1071" y="224" font-size="16" font-weight="600" fill="{INK}" text-anchor="middle">动态改计划</text>
  <text x="1071" y="248" font-size="13" fill="{MUTED}" text-anchor="middle">选技能 · 复查 · 接管</text>

  <!-- Connectors S2 <-> S1 -->
  <line x1="480" y1="304" x2="480" y2="346" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>
  <text x="496" y="330" font-size="13.5" fill="{MUTED}">统一 Skill Contract ↓</text>
  <line x1="930" y1="354" x2="930" y2="312" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>
  <text x="914" y="330" font-size="13.5" fill="{MUTED}" text-anchor="end">↑ 执行结果与证据</text>

  <!-- ==================== SYSTEM 1 (Pluggable) ==================== -->
  <rect x="164" y="354" width="1044" height="134" rx="14" fill="{CARD}" stroke="{BORDER_STRONG}" stroke-width="1.5"/>
  <text x="196" y="406" font-size="22" font-weight="600" fill="{INK}">System 1</text>
  <text x="196" y="434" font-size="15" fill="{MUTED}">可插拔操作层</text>
  <text x="196" y="458" font-size="13" fill="{FAINT}">共用同一技能契约</text>

  <line x1="366" y1="378" x2="366" y2="464" stroke="{BORDER}" stroke-width="1.2"/>

  <!-- 3 symmetrical pluggable option cards -->
  <rect x="396" y="380" width="244" height="82" rx="10" fill="{SAND}"/>
  <text x="518" y="416" font-size="16" font-weight="600" fill="{INK}" text-anchor="middle">Real2Sim2Real 技能</text>
  <text x="518" y="440" font-size="13" fill="{MUTED}" text-anchor="middle">仿真 RL 练接触与回撤</text>

  <rect x="664" y="380" width="244" height="82" rx="10" fill="{SAND}"/>
  <text x="786" y="416" font-size="16" font-weight="600" fill="{INK}" text-anchor="middle">端到端 VLA</text>
  <text x="786" y="440" font-size="13" fill="{MUTED}" text-anchor="middle">泛化多形态把手托盘</text>

  <rect x="932" y="380" width="246" height="82" rx="10" fill="{SAND}"/>
  <text x="1055" y="416" font-size="16" font-weight="600" fill="{INK}" text-anchor="middle">传统分层控制</text>
  <text x="1055" y="440" font-size="13" fill="{MUTED}" text-anchor="middle">视觉定位 + 轨迹规划</text>

  <!-- Connectors S1 <-> S0 -->
  <line x1="480" y1="488" x2="480" y2="530" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>
  <text x="496" y="514" font-size="13.5" fill="{MUTED}">末端轨迹与夹爪目标 ↓</text>
  <line x1="930" y1="538" x2="930" y2="496" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>
  <text x="914" y="514" font-size="13.5" fill="{MUTED}" text-anchor="end">↑ 关节位姿与力矩</text>

  <!-- ==================== SYSTEM 0 ==================== -->
  <rect x="164" y="538" width="1044" height="122" rx="14" fill="{CARD}" stroke="{BORDER_STRONG}" stroke-width="1.5"/>
  <text x="196" y="592" font-size="22" font-weight="600" fill="{INK}">System 0</text>
  <text x="196" y="620" font-size="15" fill="{MUTED}">底层运动控制</text>

  <line x1="366" y1="560" x2="366" y2="638" stroke="{BORDER}" stroke-width="1.2"/>

  <rect x="396" y="562" width="244" height="74" rx="10" fill="{SAND}"/>
  <text x="518" y="605" font-size="16" font-weight="500" fill="{INK}" text-anchor="middle">双臂与底盘伺服</text>

  <rect x="664" y="562" width="244" height="74" rx="10" fill="{SAND}"/>
  <text x="786" y="605" font-size="16" font-weight="500" fill="{INK}" text-anchor="middle">夹爪力控与柔顺</text>

  <rect x="932" y="562" width="246" height="74" rx="10" fill="{ACCENT_SOFT}" stroke="{ACCENT_LINE}" stroke-width="1.2"/>
  <text x="1055" y="605" font-size="16" font-weight="600" fill="{ACCENT}" text-anchor="middle">本地接触急停反射</text>

  <!-- ==================== RIGHT OBSERVATION RAIL ==================== -->
  <rect x="1254" y="156" width="246" height="504" rx="14" fill="{CARD}" stroke="{BORDER}" stroke-width="1.4"/>
  <text x="1377" y="198" font-size="17" font-weight="600" fill="{INK}" text-anchor="middle">实时观测输入</text>

  <!-- Round-ID sync gate -->
  <rect x="1276" y="218" width="202" height="52" rx="10" fill="{ACCENT_SOFT}" stroke="{ACCENT}" stroke-width="1.3"/>
  <text x="1377" y="249" font-size="14" font-weight="600" fill="{ACCENT}" text-anchor="middle">轮次 ID 对时校验</text>

  <rect x="1276" y="290" width="202" height="56" rx="10" fill="{SAND}"/>
  <text x="1377" y="324" font-size="15" font-weight="500" fill="{INK}" text-anchor="middle">C1 远端固定相机</text>

  <rect x="1276" y="362" width="202" height="56" rx="10" fill="{SAND}"/>
  <text x="1377" y="396" font-size="15" font-weight="500" fill="{INK}" text-anchor="middle">C2 头部双目相机</text>

  <rect x="1276" y="434" width="202" height="56" rx="10" fill="{SAND}"/>
  <text x="1377" y="468" font-size="15" font-weight="500" fill="{INK}" text-anchor="middle">C3 / C4 双腕手眼</text>

  <rect x="1276" y="506" width="202" height="56" rx="10" fill="{SAND}"/>
  <text x="1377" y="540" font-size="15" font-weight="500" fill="{INK}" text-anchor="middle">BMC / 机床 PLC</text>

  <text x="1377" y="616" font-size="13" fill="{MUTED}" text-anchor="middle">防旧日志误判新画面</text>

  <!-- Clean return arrows from Right Rail into S2 & S1 -->
  <line x1="1254" y1="230" x2="1216" y2="230" stroke="{ACCENT}" stroke-width="2" marker-end="url(#arr-a)"/>
  <line x1="1254" y1="421" x2="1216" y2="421" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>
</svg>
"""
    return html_doc(body, 1600, 740)


# ==============================================================================
# 6. Minimal Closed-Loop RL + 3-Way Counterfactual Split (1600x560) -> fig-rl-verify.png
# ==============================================================================
def build_rl_verify() -> str:
    body = f"""
<svg width="1600" height="560" viewBox="0 0 1600 560" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{LINE}"/>
    </marker>
    <marker id="arr-a" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{ACCENT}"/>
    </marker>
  </defs>

  <rect width="1600" height="560" fill="{BG}"/>

  <!-- Header -->
  <text x="64" y="64" font-size="28" font-weight="500" fill="{INK}">暴力 RL 蒸馏闭环与“外观-结果解耦”训练</text>
  <text x="1536" y="60" font-size="15" fill="{FAINT}" text-anchor="end" class="mono">@yusenthebot</text>

  <!-- ================= LEFT HALF: Sculptural 4-Node RL Closed Loop ================= -->
  <rect x="64" y="96" width="716" height="422" rx="16" fill="{SAND}" stroke="{BORDER}" stroke-width="1.2"/>
  <text x="96" y="136" font-size="17" font-weight="600" fill="{INK}">训练闭环</text>
  <text x="184" y="136" font-size="14" fill="{MUTED}">PEAR · Fast-RUA · FlashRUA 同源路径</text>

  <!-- Top-Left: Fault Sim -->
  <rect x="96" y="168" width="286" height="114" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>
  <text x="239" y="216" font-size="18" font-weight="600" fill="{INK}" text-anchor="middle">故障仿真集群</text>
  <text x="239" y="244" font-size="13.5" fill="{MUTED}" text-anchor="middle">卡阻 · 缺盘 · 遮挡 · 延迟</text>

  <!-- Arrow TL -> TR -->
  <line x1="382" y1="225" x2="452" y2="225" stroke="{LINE}" stroke-width="1.8" marker-end="url(#arr)"/>

  <!-- Top-Right: Ground-Truth Verifier -->
  <rect x="462" y="168" width="286" height="114" rx="12" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>
  <text x="605" y="216" font-size="18" font-weight="600" fill="{INK}" text-anchor="middle">独立真值判分</text>
  <text x="605" y="244" font-size="13.5" fill="{MUTED}" text-anchor="middle">脱离 UI · 奖励恢复与暂停</text>

  <!-- Arrow TR -> BR -->
  <line x1="605" y1="282" x2="605" y2="354" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#arr-a)"/>

  <!-- Bottom-Right: Distillation + Online RL -->
  <rect x="462" y="364" width="286" height="114" rx="12" fill="{ACCENT_SOFT}" stroke="{ACCENT}" stroke-width="1.8"/>
  <text x="605" y="412" font-size="18" font-weight="600" fill="{INK}" text-anchor="middle">蒸馏 + 交互式 RL</text>
  <text x="605" y="440" font-size="13.5" fill="{ACCENT}" text-anchor="middle">强模型探索 → 小模型后训练</text>

  <!-- Arrow BR -> BL -->
  <line x1="462" y1="421" x2="392" y2="421" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#arr-a)"/>

  <!-- Bottom-Left: Local Small RUA -->
  <rect x="96" y="364" width="286" height="114" rx="12" fill="{INK}"/>
  <text x="239" y="412" font-size="18" font-weight="600" fill="{CARD}" text-anchor="middle">常驻小模型 RUA</text>
  <text x="239" y="440" font-size="13.5" fill="#D5D0C6" text-anchor="middle">持续吃 4 路流 · 亚秒决策</text>

  <!-- Arrow BL -> TL (Online RL Loop Back) -->
  <line x1="239" y1="364" x2="239" y2="292" stroke="{LINE}" stroke-width="1.8" stroke-dasharray="5 5" marker-end="url(#arr)"/>

  <!-- ================= RIGHT HALF: Minimal 1-to-3 Counterfactual Split ================= -->
  <rect x="820" y="96" width="716" height="422" rx="16" fill="{CARD}" stroke="{BORDER}" stroke-width="1.2"/>
  <text x="852" y="136" font-size="17" font-weight="600" fill="{INK}">外观与结果解耦</text>
  <text x="992" y="136" font-size="14" fill="{MUTED}">防“看一眼齐平就撒手”</text>

  <!-- Premise Pill -->
  <rect x="852" y="164" width="652" height="58" rx="12" fill="{SAND}" stroke="{BORDER}" stroke-width="1.2"/>
  <text x="1178" y="199" font-size="17" font-weight="600" fill="{INK}" text-anchor="middle">同一张“机箱已齐平”画面</text>

  <!-- Clean 3-way branching tree -->
  <path d="M 1178 222 L 1178 248 L 952 248 L 952 270" fill="none" stroke="{LINE}" stroke-width="1.6" marker-end="url(#arr)"/>
  <line x1="1178" y1="222" x2="1178" y2="270" stroke="{ACCENT}" stroke-width="1.8" marker-end="url(#arr-a)"/>
  <path d="M 1178 248 L 1404 248 L 1404 270" fill="none" stroke="{LINE}" stroke-width="1.6" marker-end="url(#arr)"/>

  <!-- Leaf 1 -->
  <rect x="852" y="278" width="200" height="114" rx="12" fill="{SAND}"/>
  <text x="952" y="318" font-size="15.5" font-weight="600" fill="{INK}" text-anchor="middle">本轮识别 D04</text>
  <line x1="884" y1="336" x2="1020" y2="336" stroke="{BORDER}" stroke-width="1"/>
  <text x="952" y="368" font-size="15" font-weight="500" fill="{MUTED}" text-anchor="middle">核验撤离</text>

  <!-- Leaf 2 (Focal Terracotta) -->
  <rect x="1078" y="278" width="200" height="114" rx="12" fill="{ACCENT_SOFT}" stroke="{ACCENT}" stroke-width="1.8"/>
  <text x="1178" y="318" font-size="15.5" font-weight="600" fill="{ACCENT}" text-anchor="middle">本轮未识别</text>
  <line x1="1110" y1="336" x2="1246" y2="336" stroke="{ACCENT_LINE}" stroke-width="1"/>
  <text x="1178" y="368" font-size="15" font-weight="600" fill="{ACCENT}" text-anchor="middle">原位检修</text>

  <!-- Leaf 3 -->
  <rect x="1304" y="278" width="200" height="114" rx="12" fill="{SAND}"/>
  <text x="1404" y="318" font-size="15.5" font-weight="600" fill="{INK}" text-anchor="middle">上轮残留记录</text>
  <line x1="1336" y1="336" x2="1472" y2="336" stroke="{BORDER}" stroke-width="1"/>
  <text x="1404" y="368" font-size="15" font-weight="500" fill="{MUTED}" text-anchor="middle">等待本轮</text>

  <!-- Minimal metric strip -->
  <rect x="852" y="420" width="652" height="62" rx="12" fill="{SAND}"/>
  <text x="880" y="457" font-size="15.5" font-weight="600" fill="{INK}">核心红线 · 误报完成率</text>
  <text x="1476" y="458" font-size="18" font-weight="600" fill="{ACCENT}" text-anchor="end">p<tspan dy="4" font-size="12">false</tspan><tspan dy="-4"> = N</tspan><tspan dy="4" font-size="12">false</tspan><tspan dy="-4"> / N</tspan><tspan dy="4" font-size="12">declared</tspan></text>
</svg>
"""
    return html_doc(body, 1600, 560)


def main() -> None:
    src_post = SKYDIVE_BLOG / "from-computer-use-to-robot-use"
    for fname in ("still-run.jpg", "still-recovery.jpg"):
        shutil.copy2(src_post / fname, OUT_DIR / fname)
        print(f"COPIED {fname} ({(OUT_DIR / fname).stat().st_size // 1024} KB)")

    render_png("cover", build_cover(), 1600, 900, to_jpg=True)
    render_png("fig-cua-to-rua", build_cua_to_rua(), 1600, 660)
    render_png("fig-trace", build_trace(), 1600, 760)
    render_png("fig-views", build_views(), 1600, 1140, to_jpg=True)
    render_png("fig-architecture", build_architecture(), 1600, 740)
    render_png("fig-rl-verify", build_rl_verify(), 1600, 560)


if __name__ == "__main__":
    main()
