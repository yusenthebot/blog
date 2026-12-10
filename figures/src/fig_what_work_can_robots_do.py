"""Anthropic "What work can robots do?" (2026) overview figure:
exposure assessment pipeline, capability vs. cost-parity gap, and adoption barriers.

All numbers come directly from Legate-Yang and Massenkoff (2026),
https://www.anthropic.com/research/what-work-can-robots-do.
"""

from pathlib import Path

from figkit import HAIR, INK, MUTED, PAL, WIRE, Fig

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "what-work-can-robots-do-figure.svg"

f = Fig(1400, 500)
LABEL, MODULE = f.fs("label"), f.fs("module")
B, P, G, A, O, R = PAL["blue"], PAL["purple"], PAL["green"], PAL["amber"], PAL["orange"], PAL["red"]

TOP_Y, BOT_Y = 8, 492
WA, WB, WC = 340, 640, 332
PA, PB, PC = f.place(8, 1392, (WA, WB, WC), gap=36)


def name(x, y, s, color=INK, box=None, anchor="start"):
    f.text(x, y, s, size=MODULE, weight=500, color=color, box=box, anchor=anchor)


def note(x, y, s, box=None, anchor="start", color=MUTED):
    f.text(x, y, s, size=LABEL, color=color, box=box, anchor=anchor, family="serif", italic=True)


# ------------------------------------------------------------ (a) Exposure
top = f.panel(PA, TOP_Y, WA, BOT_Y - TOP_Y, "blue", "(a) Exposure", "O*NET + BLS")
ROW1_Y = top + 10
CONTENT_BOT = BOT_Y - 10
FULL_H = CONTENT_BOT - ROW1_Y

src_h = 132
gap_v = 26
rater_y = ROW1_Y + src_h + gap_v
rater_h = CONTENT_BOT - rater_y

src = f.card(PA + 12, ROW1_Y, WA - 24, src_h, "gray")
sx, sw = PA + 26, WA - 52
name(sx, ROW1_Y + 34, "O*NET", box=src)
f.text(sx + sw, ROW1_Y + 34, "900 jobs", size=LABEL, color=MUTED, anchor="end", box=src)
f.cylinder(sx + 14, ROW1_Y + 48, sw - 28, 70, "gray", "19k tasks", size=LABEL)

rater = f.card(PA + 12, rater_y, WA - 24, rater_h, "blue")
name(sx, rater_y + 36, "Claude", color=B.deep, box=rater)
f.text(sx + sw, rater_y + 36, "$e_i \\in \\{0..3\\}$", size=LABEL, color=B.deep, anchor="end", box=rater)
for k, label_text in enumerate(("7,594 physical", "Search + quotes", "Majority")):
    f.chip(sx, rater_y + 64 + k * 64, sw, 48, label_text, "blue", fill="#FFFFFF", stroke=B.accent, color=INK)

f.connect(src, rater, sides=("bottom", "top"), color=B.accent, sw=2)

# ------------------------------------------------------------ (b) Capability vs. cost
f.panel(PB, TOP_Y, WB, BOT_Y - TOP_Y, "amber", "(b) Capability vs. cost", "US hours")
cols_b = f.cols(PB + 12, PB + WB - 12, 2, gap=56)

cx0, cw0 = cols_b[0]
cap = f.card(cx0, ROW1_Y, cw0, FULL_H, "gray", fill="#FFFFFF", stroke=HAIR)
ix0, iw0 = cx0 + 14, cw0 - 28
name(ix0, ROW1_Y + 34, "Physical", box=cap)
f.text(ix0 + iw0, ROW1_Y + 34, "46%", size=MODULE, weight=700, color=INK, anchor="end", box=cap)

tiers = (
    ("E0  none     12%", "gray", "#FFFFFF", HAIR, INK),
    ("E1  factory  23%", "orange", "#FFFFFF", O.accent, INK),
    ("E2  facility 10%", "orange", "#FFFFFF", O.accent, INK),
    ("E3  open      1%", "red", "#FFFFFF", R.accent, INK),
    ("Doable 34%", "amber", A.tint, A.accent, A.deep),
)
for k, (txt, role, fl, st, col) in enumerate(tiers):
    fam = "mono" if k < 4 else "sans"
    f.chip(ix0, ROW1_Y + 56 + k * 58, iw0, 44, txt, role, fill=fl, stroke=st, color=col, family=fam)

note(ix0, CONTENT_BOT - 14, "+ LLM: 81%", box=cap)

cx1, cw1 = cols_b[1]
cost = f.card(cx1, ROW1_Y, cw1, FULL_H, "amber", key=True)
ix1, iw1 = cx1 + 14, cw1 - 28
name(ix1, ROW1_Y + 34, "Cost parity", color=A.deep, box=cost)
f.text(ix1, ROW1_Y + 76, "$C_j(1-d) < s_j L_j$", size=MODULE, color=INK, box=cost)

cost_rows = (
    ("Today: 0.3%", "red", R.tint, R.accent, R.deep),
    ("-70% → 10%", "amber", "#FFFFFF", A.accent, INK),
    ("40 yr (3%/yr)", "gray", "#FFFFFF", HAIR, INK),
    ("2085 → 50%", "gray", "#FFFFFF", HAIR, MUTED),
)
for k, (txt, role, fl, st, col) in enumerate(cost_rows):
    f.chip(ix1, ROW1_Y + 110 + k * 72, iw1, 52, txt, role, fill=fl, stroke=st, color=col, family="mono")

f.connect(cap, cost, color=A.accent, sw=2, label="cost", label_color=A.deep)

# ------------------------------------------------------------ (c) Barriers
f.panel(PC, TOP_Y, WC, BOT_Y - TOP_Y, "purple", "(c) Barriers", "physical")
bar_h = (FULL_H - 26) // 2
bar2_y = ROW1_Y + bar_h + 26
bar2_h = CONTENT_BOT - bar2_y

b_cap = f.card(PC + 12, ROW1_Y, WC - 24, bar_h, "purple")
bx, bw = PC + 26, WC - 52
name(bx, ROW1_Y + 34, "Capabilities", color=P.deep, box=b_cap)
f.text(bx + bw, ROW1_Y + 34, "70%", size=MODULE, weight=700, color=P.deep, anchor="end", box=b_cap)
f.chip(bx, ROW1_Y + 58, bw, 48, "Manipulation 50%", "red", fill=R.tint, stroke=R.accent, color=R.deep, family="mono")
f.chip(bx, ROW1_Y + 122, bw, 48, "Planning      8%", "purple", fill="#FFFFFF", stroke=P.accent, color=INK, family="mono")

b_soc = f.card(PC + 12, bar2_y, WC - 24, bar2_h, "gray")
name(bx, bar2_y + 34, "Social & legal", box=b_soc)
f.text(bx + bw, bar2_y + 34, "30%", size=MODULE, weight=700, color=INK, anchor="end", box=b_soc)
f.chip(bx, bar2_y + 58, bw, 48, "Preferences  25%", "gray", fill="#FFFFFF", stroke=HAIR, color=INK, family="mono")
f.chip(bx, bar2_y + 122, bw, 48, "Regulation   14%", "gray", fill="#FFFFFF", stroke=HAIR, color=INK, family="mono")

# cross-panel arrows drawn after panels so arrowheads sit on top
f.connect(rater, cap, color=WIRE, sw=1.8, tb=None)
f.connect(cost, b_cap, color=WIRE, sw=1.8, ta=None)

f.save(str(OUT))
print(OUT)
