#!/usr/bin/env python3
"""Render fig-roadmap.png (1920x1080) and cover.jpg (1600x900) in the exact
monochrome closed-loop matrix / spine style of 论Branding "Branding 矩阵".

Visual grammar:
- Warm paper #F7F6F2, pure charcoal-black ink #141413, muted gray #6E6C66.
- Top title + 1-line thesis + two horizontal phase bars (outlined left, solid black right).
- Bold horizontal black spine with 6 circular line-icon nodes alternating DOWN / UP.
- Monochrome tree branches with curly braces and 3-state tag taxonomy:
    [outlined white] existing / tried
    [solid black]    key inflection / core layer
    [dashed outline] bottleneck / open problem
- Bottom closed-loop return rail with hollow checkpoints looping back to start.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE / "_roadmap_matrix_work"
WORK.mkdir(exist_ok=True)
OUT_DIR = Path("/Users/yusenthebot/Developer/blog/src/content/posts/agentic-robot-evolution")
FIG_ARCHIVE = HERE.parent

ZENO_FONT = Path("/Users/yusenthebot/dev/zeno-design-system/assets/webfonts/ZenoSong.woff2")
NOTO_REG = Path("/Users/yusenthebot/dev/zeno-design-system/fonts/NotoSansSC-Regular.ttf")
NOTO_MED = Path("/Users/yusenthebot/dev/zeno-design-system/fonts/NotoSansSC-Medium.ttf")
MONO_REG = Path("/Users/yusenthebot/dev/zeno-design-system/fonts/IBMPlexMono-Regular.ttf")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def curly_brace(x: float, y1: float, y2: float) -> str:
    """Crisp left-pointing curly brace '{' spanning y1..y2 at x."""
    ym = (y1 + y2) / 2
    r = min(5.5, (y2 - y1) / 4)
    return (
        f'<path d="M {x+r:.1f} {y1:.1f} '
        f'Q {x:.1f} {y1:.1f} {x:.1f} {y1+r:.1f} '
        f'L {x:.1f} {ym-r:.1f} '
        f'Q {x:.1f} {ym:.1f} {x-r:.1f} {ym:.1f} '
        f'Q {x:.1f} {ym:.1f} {x:.1f} {ym+r:.1f} '
        f'L {x:.1f} {y2-r:.1f} '
        f'Q {x:.1f} {y2:.1f} {x+r:.1f} {y2:.1f}" '
        f'fill="none" stroke="#6E6C66" stroke-width="1.35"/>'
    )


def estimate_width(text: str, font_size: float = 17.5) -> float:
    w = 0.0
    for ch in text:
        if ord(ch) > 127:
            w += font_size * 1.0
        elif ch in " ilI1.,:/|-":
            w += font_size * 0.28
        elif ch in "MWmw":
            w += font_size * 0.72
        elif ch.isupper():
            w += font_size * 0.58
        else:
            w += font_size * 0.49
    return w


def render_branch_item(
    trunk_x: float,
    y: float,
    tag_text: str,
    tag_kind: str,  # "plain", "solid", "outline", "dashed"
    lines: list[str],
    direction: str,  # "up" or "down"
) -> str:
    """Draw one tick from trunk_x, optional tag box, curly brace, and 1-2 lines of text."""
    out: list[str] = []
    # Angled tick from trunk to item (matching Branding 矩阵 slanted connector)
    dy_tick = -8 if direction == "up" else 8
    x_start = trunk_x + 28
    out.append(
        f'<path d="M {trunk_x} {y - dy_tick} L {x_start - 4} {y}" '
        f'fill="none" stroke="#141413" stroke-width="1.45"/>'
    )

    fs = 18.0
    tw = estimate_width(tag_text, fs)
    box_pad = 10.0 if tag_kind != "plain" else 0.0
    box_w = tw + 2 * box_pad
    box_h = 30.0

    if tag_kind == "solid":
        out.append(
            f'<g class="b-item" data-x="{x_start:.1f}" data-pad="{box_pad:.1f}" data-has-box="1">'
            f'<rect class="b-rect" x="{x_start:.1f}" y="{y - box_h/2:.1f}" width="{box_w:.1f}" height="{box_h:.1f}" '
            f'fill="#141413"/>'
            f'<text class="b-tag" x="{x_start + box_pad:.1f}" y="{y + 6.5:.1f}" font-size="{fs}" '
            f'font-weight="500" fill="#FAF9F5">{tag_text}</text>'
        )
    elif tag_kind == "outline":
        out.append(
            f'<g class="b-item" data-x="{x_start:.1f}" data-pad="{box_pad:.1f}" data-has-box="1">'
            f'<rect class="b-rect" x="{x_start:.1f}" y="{y - box_h/2:.1f}" width="{box_w:.1f}" height="{box_h:.1f}" '
            f'fill="#FFFFFF" stroke="#141413" stroke-width="1.5"/>'
            f'<text class="b-tag" x="{x_start + box_pad:.1f}" y="{y + 6.5:.1f}" font-size="{fs}" '
            f'font-weight="500" fill="#141413">{tag_text}</text>'
        )
    elif tag_kind == "dashed":
        out.append(
            f'<g class="b-item" data-x="{x_start:.1f}" data-pad="{box_pad:.1f}" data-has-box="1">'
            f'<rect class="b-rect" x="{x_start:.1f}" y="{y - box_h/2:.1f}" width="{box_w:.1f}" height="{box_h:.1f}" '
            f'fill="#F7F6F2" stroke="#141413" stroke-width="1.5" stroke-dasharray="5 3.5"/>'
            f'<text class="b-tag" x="{x_start + box_pad:.1f}" y="{y + 6.5:.1f}" font-size="{fs}" '
            f'font-weight="500" fill="#141413">{tag_text}</text>'
        )
    else:
        out.append(
            f'<g class="b-item" data-x="{x_start:.1f}" data-pad="0" data-has-box="0">'
            f'<text class="b-tag" x="{x_start:.1f}" y="{y + 6.5:.1f}" font-size="{fs}" '
            f'font-weight="500" fill="#141413">{tag_text}</text>'
        )

    # Brace + right detail lines wrapped in a translatable <g class="b-right">
    bx = x_start + box_w + 14
    tx = bx + 11
    out.append(f'<g class="b-right" data-base-bx="{bx:.1f}">')
    if len(lines) == 1:
        out.append(curly_brace(bx, y - 12, y + 12))
        out.append(
            f'<text x="{tx:.1f}" y="{y + 5.5:.1f}" font-size="15.5" fill="#464540">{lines[0]}</text>'
        )
    else:
        out.append(curly_brace(bx, y - 19, y + 19))
        out.append(
            f'<text x="{tx:.1f}" y="{y - 5.5:.1f}" font-size="15.5" fill="#464540">{lines[0]}</text>'
        )
        out.append(
            f'<text x="{tx:.1f}" y="{y + 15.5:.1f}" font-size="15.5" fill="#464540">{lines[1]}</text>'
        )
    out.append("</g></g>")

    return "\n".join(out)


def build_tree(
    trunk_x: float,
    spine_y: float,
    direction: str,
    date_label: str,
    node_title: str,
    items: list[tuple[str, str, list[str]]],
) -> str:
    """Build vertical trunk, node label, and stacked items above or below spine."""
    parts: list[str] = []
    # Calculate item y positions
    if direction == "up":
        # Node label sits just above spine, to the left of trunk
        parts.append(
            f'<text x="{trunk_x - 14}" y="{spine_y - 74}" text-anchor="end" '
            f'font-size="14.5" fill="#6E6C66" class="mono">{date_label}</text>'
        )
        parts.append(
            f'<text x="{trunk_x - 14}" y="{spine_y - 44}" text-anchor="end" '
            f'font-size="25" font-weight="600" fill="#141413">{node_title}</text>'
        )
        # Items spaced from bottom-most up to top-most
        ys = [spine_y - 110 - i * 66 for i in range(len(items))]
        top_y = min(ys) - 8
        parts.append(
            f'<line x1="{trunk_x}" y1="{spine_y - 28}" x2="{trunk_x}" y2="{top_y}" '
            f'stroke="#141413" stroke-width="1.6"/>'
        )
        for y, (tag, kind, lines) in zip(reversed(ys), items):
            parts.append(render_branch_item(trunk_x, y, tag, kind, lines, "up"))
    else:
        # Node label sits just below spine, to the left of trunk (or right if leftmost)
        if trunk_x < 220:
            parts.append(
                f'<text x="{trunk_x + 14}" y="{spine_y + 56}" text-anchor="start" '
                f'font-size="25" font-weight="600" fill="#141413">{node_title}</text>'
            )
            parts.append(
                f'<text x="{trunk_x + 14}" y="{spine_y + 79}" text-anchor="start" '
                f'font-size="14.5" fill="#6E6C66" class="mono">{date_label}</text>'
            )
            start_y = spine_y + 124
        else:
            parts.append(
                f'<text x="{trunk_x - 14}" y="{spine_y + 62}" text-anchor="end" '
                f'font-size="25" font-weight="600" fill="#141413">{node_title}</text>'
            )
            parts.append(
                f'<text x="{trunk_x - 14}" y="{spine_y + 86}" text-anchor="end" '
                f'font-size="14.5" fill="#6E6C66" class="mono">{date_label}</text>'
            )
            start_y = spine_y + 104

        ys = [start_y + i * 66 for i in range(len(items))]
        bot_y = max(ys) + 8
        parts.append(
            f'<line x1="{trunk_x}" y1="{spine_y + 28}" x2="{trunk_x}" y2="{bot_y}" '
            f'stroke="#141413" stroke-width="1.6"/>'
        )
        for y, (tag, kind, lines) in zip(ys, items):
            parts.append(render_branch_item(trunk_x, y, tag, kind, lines, "down"))

    return "\n".join(parts)


def node_circle(cx: float, cy: float, icon_svg: str) -> str:
    return (
        f'<g transform="translate({cx},{cy})">'
        f'<circle cx="0" cy="0" r="27" fill="#F7F6F2" stroke="#141413" stroke-width="3.2"/>'
        f'{icon_svg}'
        f'</g>'
    )


# Minimal geometric monochrome icons (24x24 centered at 0,0)
ICON_RULES = '<path d="M-9 -6 H9 M-9 0 H9 M-9 6 H2" stroke="#141413" stroke-width="2" stroke-linecap="round"/><circle cx="7" cy="6" r="2.5" fill="#141413"/>'
ICON_GRAPH = '<circle cx="-7" cy="-6" r="3" fill="none" stroke="#141413" stroke-width="1.9"/><circle cx="7" cy="-6" r="3" fill="none" stroke="#141413" stroke-width="1.9"/><circle cx="0" cy="7" r="3" fill="#141413"/><path d="M-4 -4 L-1 4 M4 -4 L1 4 M-4 -6 H4" stroke="#141413" stroke-width="1.7"/>'
ICON_CHIP = '<rect x="-7" y="-7" width="14" height="14" rx="2" fill="none" stroke="#141413" stroke-width="2"/><rect x="-3" y="-3" width="6" height="6" fill="#141413"/><path d="M-11 -3 H-7 M-11 3 H-7 M7 -3 H11 M7 3 H11 M-3 -11 V-7 M3 -11 V-7 M-3 7 V11 M3 7 V11" stroke="#141413" stroke-width="1.7"/>'
ICON_SPARK = '<path d="M0 -11 L2.8 -2.8 L11 0 L2.8 2.8 L0 11 L-2.8 2.8 L-11 0 L-2.8 -2.8 Z" fill="none" stroke="#141413" stroke-width="2" stroke-linejoin="round"/>'
ICON_BOLT = '<path d="M2 -11 L-8 1 H0 L-2 11 L8 -1 H0 Z" fill="none" stroke="#141413" stroke-width="2" stroke-linejoin="round"/>'
ICON_LAYERS = '<path d="M0 -10 L10 -5 L0 0 L-10 -5 Z M-10 1 L0 6 L10 1 M-10 6 L0 11 L10 6" fill="none" stroke="#141413" stroke-width="1.9" stroke-linejoin="round"/>'

SPINE_Y = 582

# 6 Alternating Nodes: DOWN (1, 3, 5) and UP (2, 4, 6)
# Carefully spaced so zero horizontal overlap occurs in UP or DOWN bands
TREES = "\n".join(
    [
        build_tree(
            136,
            SPINE_Y,
            "down",
            "2025.12 - 2026.02",
            "起点与 Opus 4.6",
            [
                ("VLM 规则拼接", "outline", ["我最早做细粒度小模型 · 规则硬拼", "现场稍变即脆断"]),
                ("同期早期试错", "plain", ["自动训 VLA 缺重置 · 状态机脆", "ENPIRE 补齐真机闭环达 99%"]),
                ("Opus 4.6", "solid", ["不再写海量规则 · 读描述自主推理", "短 CoT 可用 · 长链乘法衰减"]),
                ("Code as Policies", "dashed", ["我也试过现写代码 · 太慢且试错贵"]),
            ],
        ),
        build_tree(
            330,
            SPINE_Y,
            "up",
            "2026.04 - 05",
            "Skill Graph 撞墙",
            [
                ("我的 Skill Graph", "outline", ["不现写代码 · Runtime 写技能图", "SubGoal → SkillGraph → Contract"]),
                ("同期显式技能库", "plain", ["Playful（LIBERO-PRO +20.6pp）", "ASPIRE（LIBERO-Pro 99%）"]),
                ("Skill 粒度困境", "dashed", ["简单省不了推理 · 复杂绑死场景", "库膨胀靠超长 Prompt 附录维护"]),
                ("传统接口断口", "dashed", ["原子技能费人力 · 未通 VLA / WAM"]),
            ],
        ),
        build_tree(
            690,
            SPINE_Y,
            "down",
            "2026.06 - 07",
            "小模型后训练",
            [
                ("6-7 月萌生想法", "plain", ["我想拿 Qwen 3.5 类小模型补物理", "当时受算力与基座所限先保留"]),
                ("Gemini On-Device", "outline", ["基于 Gemma 端侧低延迟离线操作", "ER 2 负责视频跟踪与多机编排"]),
                ("RynnBrain 1.1", "solid", ["2B / 9B 原生 3D 定位与接触点", "RynnBrain-VLA 跨本体实机部署"]),
                ("RoboBrain 2.0", "outline", ["7B / 32B 可供性、轨迹与场景图"]),
            ],
        ),
        build_tree(
            890,
            SPINE_Y,
            "up",
            "2026 秋",
            "GPT-6 Astra 爆点",
            [
                ("旧路线集体碰壁", "dashed", ["WAM 根本不 work · WM 难上真机", "VLA 这一年缺乏实质泛化突破"]),
                ("GPT-6 Astra", "solid", ["直接输出机器人位姿 / 关节动作", "不限时复杂基准反超 VLA 与 WAM"]),
                ("Astranomy 对照", "outline", ["RoboDojo Hybrid 48% 对比 26%", "RoboLab 单臂 Direct 98% 反超"]),
                ("核心短板：极慢", "dashed", ["我们实测 Astra 跑 Push-T 花了 1 小时"]),
            ],
        ),
        build_tree(
            1250,
            SPINE_Y,
            "down",
            "2026 秋末 - 底",
            "ICL 与 RUA 爆发",
            [
                ("Rollout Context", "solid", ["原始轨迹进上下文 · 运行时再抽象", "RLM 启发上下文检索新问题"]),
                ("OpenRUA", "outline", ["ROS 2 零抽象 · CaP-Bench 99.0%", "96.8% 回合自写度量感知代码"]),
                ("PEAR / Fast-RUA", "solid", ["仿真 RL 后训练 · 真机零样本 60%", "Qwen + 3D 工具调用低于 1 秒"]),
                ("FlashRUA / FastOPD", "outline", ["Spotter 队列唤醒 82 → 5 次", "策略蒸馏 2 步降延迟 78.1%"]),
            ],
        ),
        build_tree(
            1420,
            SPINE_Y,
            "up",
            "我的终局方案",
            "四层编排闭环",
            [
                ("顶层 RUA + ICL", "solid", ["长程规划 · 陌生场景与异常接管"]),
                ("后训练小模型中枢", "solid", ["蒸馏前沿 + 仿真 RL · 直调 VLA"]),
                ("Skill + Runtime", "outline", ["高复用契约 · 打通 VLA 与 IK / 导航", "安全限幅、ACK 超时与原生验证"]),
                ("2027 开放硬题", "dashed", ["Context 检索 · OOD 校准 · 无人复位"]),
            ],
        ),
    ]
)

NODES = "\n".join(
    [
        node_circle(136, SPINE_Y, ICON_RULES),
        node_circle(330, SPINE_Y, ICON_GRAPH),
        node_circle(690, SPINE_Y, ICON_CHIP),
        node_circle(890, SPINE_Y, ICON_SPARK),
        node_circle(1250, SPINE_Y, ICON_BOLT),
        node_circle(1420, SPINE_Y, ICON_LAYERS),
    ]
)

HTML = f"""<!DOCTYPE html>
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
  width: 1920px;
  height: 1080px;
  overflow: hidden;
  background: #F7F6F2;
  color: #141413;
  font-family: "NotoSC", -apple-system, sans-serif;
  font-variant-numeric: tabular-nums;
  -webkit-font-smoothing: antialiased;
}}
svg text {{
  font-family: "NotoSC", -apple-system, sans-serif;
}}
.mono {{
  font-family: "PlexMono", "NotoSC", monospace;
}}
</style>
</head>
<body>
<svg width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">
  <rect width="1920" height="1080" fill="#F7F6F2"/>

  <!-- Main Header (exact Branding 矩阵 hierarchy + yusenthebot personal path framing) -->
  <text x="68" y="96" font-size="56" font-weight="500" letter-spacing="-1.2" fill="#141413">Agentic Robot：我的 2026 演进路径</text>
  <text x="1852" y="90" text-anchor="end" font-size="22" font-weight="500" fill="#141413" class="mono">@yusenthebot</text>
  <text x="68" y="142" font-size="22" fill="#3A3935">yusenthebot 的一线实践路径：从规则拼接与 Skill Graph 撞墙，到小模型后训练与 GPT-6 Astra 破局，走向 ICL 与 RUA 四层闭环。</text>

  <!-- Two Top Phase Bars (left outlined, right solid black) -->
  <rect x="68" y="168" width="600" height="32" fill="#F7F6F2" stroke="#141413" stroke-width="1.6"/>
  <text x="368" y="190" text-anchor="middle" font-size="16.5" font-weight="500" fill="#141413">我的上半场：规则拼接、Skill Graph 与粒度撞墙</text>

  <rect x="692" y="168" width="1160" height="32" fill="#141413"/>
  <text x="1272" y="190" text-anchor="middle" font-size="16.5" font-weight="500" fill="#FAF9F5">我的下半场：小模型后训练、GPT-6 Astra 爆点与我最看好的四层编排闭环</text>

  <!-- Thick Horizontal Black Spine + Right Turn Down -->
  <path d="M 136 {SPINE_Y} L 1812 {SPINE_Y} Q 1844 {SPINE_Y} 1844 {SPINE_Y + 32} L 1844 {SPINE_Y + 120}"
        fill="none" stroke="#141413" stroke-width="10" stroke-linecap="round"/>
  <!-- Bold downward arrowhead on right -->
  <polygon points="1844,724 1831,696 1857,696" fill="#141413"/>

  <!-- Closed-loop Return Rail (bottom -> curves back into Node 1 on left) -->
  <path d="M 1844 720 L 1844 976 Q 1844 1004 1816 1004 L 96 1004 Q 68 1004 68 976 L 68 {SPINE_Y + 28} Q 68 {SPINE_Y} 96 {SPINE_Y} L 104 {SPINE_Y}"
        fill="none" stroke="#141413" stroke-width="2.6"/>
  <!-- Return arrow entering Node 1 -->
  <polygon points="108,{SPINE_Y} 94,{SPINE_Y - 7} 94,{SPINE_Y + 7}" fill="#141413"/>

  <!-- Tree Branches (drawn under circular nodes) -->
  {TREES}

  <!-- Circular Icon Nodes on Spine -->
  {NODES}

  <!-- Bottom Return Rail Checkpoints -->
  <circle cx="760" cy="1004" r="7" fill="#F7F6F2" stroke="#141413" stroke-width="2.4"/>
  <text x="760" y="1036" text-anchor="middle" font-size="16" font-weight="500" fill="#3A3935">成功轨迹回流蒸馏（ACT / FastOPD）</text>

  <circle cx="1210" cy="1004" r="7" fill="#F7F6F2" stroke="#141413" stroke-width="2.4"/>
  <text x="1210" y="1036" text-anchor="middle" font-size="16" font-weight="500" fill="#3A3935">OOD 预测编码 / Spotter 热交接</text>

  <circle cx="1640" cy="1004" r="7" fill="#F7F6F2" stroke="#141413" stroke-width="2.4"/>
  <text x="1640" y="1036" text-anchor="middle" font-size="16" font-weight="500" fill="#3A3935">异常与恢复沉淀进 Context</text>

  <text x="1822" y="984" text-anchor="end" font-size="18" font-weight="500" fill="#141413">持续真机进化</text>

  <!-- Monochrome 3-State Legend (bottom left, exact Branding 矩阵 style) -->
  <rect x="136" y="950" width="22" height="15" fill="#FFFFFF" stroke="#141413" stroke-width="1.5"/>
  <text x="166" y="963" font-size="15" fill="#464540">已有路径 / 代表工作</text>

  <rect x="330" y="950" width="22" height="15" fill="#141413"/>
  <text x="360" y="963" font-size="15" fill="#464540">关键转折 / 核心发力</text>

  <rect x="524" y="950" width="22" height="15" fill="#F7F6F2" stroke="#141413" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="554" y="963" font-size="15" fill="#464540">瓶颈 / 开放问题</text>

  <text x="68" y="1036" font-size="14.5" fill="#6E6C66">真机运行留下的数据与异常，成为下一轮迭代输入</text>
</svg>
<script>
document.fonts.ready.then(() => {{
  document.querySelectorAll('.b-item').forEach((g) => {{
    const x0 = parseFloat(g.dataset.x);
    const pad = parseFloat(g.dataset.pad);
    const hasBox = g.dataset.hasBox === '1';
    const tag = g.querySelector('.b-tag');
    const rect = g.querySelector('.b-rect');
    const right = g.querySelector('.b-right');
    const tw = tag.getComputedTextLength();
    const bw = hasBox ? tw + 2 * pad : tw;
    if (rect) rect.setAttribute('width', bw.toFixed(1));
    const targetBx = x0 + bw + 14;
    const baseBx = parseFloat(right.dataset.baseBx);
    right.setAttribute('transform', `translate(${{(targetBx - baseBx).toFixed(1)}}, 0)`);
  }});
}});
</script>
</body>
</html>
"""

html_path = WORK / "fig-roadmap-matrix.html"
png_path = OUT_DIR / "fig-roadmap.png"
cover_jpg = OUT_DIR / "cover.jpg"

html_path.write_text(HTML, encoding="utf-8")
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
        "--window-size=1920,1080",
        f"--screenshot={png_path}",
        f"file://{html_path}",
    ],
    check=False,
    capture_output=True,
)
if not png_path.is_file() or png_path.stat().st_size == 0:
    raise RuntimeError(f"Failed to render fig-roadmap: rc={proc.returncode} {proc.stderr.decode()}")

shutil.copy2(png_path, FIG_ARCHIVE / "agentic-evo-fig-roadmap.png")

subprocess.run(
    [
        "ffmpeg", "-y", "-v", "error", "-i", str(png_path),
        "-vf", "scale=1600:900:flags=lanczos", "-q:v", "2", str(cover_jpg),
    ],
    check=True,
)
print(f"OK fig-roadmap (matrix): {png_path.stat().st_size // 1024} KB, cover.jpg: {cover_jpg.stat().st_size // 1024} KB")
