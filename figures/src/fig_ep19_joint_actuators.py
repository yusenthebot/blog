"""EP19 figure: the two N^2 gear-ratio laws, four joint actuator architectures, MuJoCo impact/force
results, and static holding heat driving humanoid upper/lower joint allocation.

Numbers are from the episode's own verified MuJoCo 4.0.1 experiments (策划/实验/结果.md) and
primary literature (策划/事实核查.md):
(a) Motor-gearbox-joint scaling: reflected inertia I_ref = N^2 I_m (Wensing et al., IEEE T-RO 2017)
    and static copper loss P_heat = (tau / (N K_m))^2 (Seok et al., T-MECH 2015).
(b) Four architectures rendered in Blender Cycles: Harmonic Drive (100:1, <1 arcmin),
    SEA (gearbox + titanium torsion spring), QDD (6:1 planetary, transparent),
    and inverted planetary roller screw (IPRS, 8,000 N + load cell).
(c) MuJoCo Go2 0.80 m drop peak ground force (1,767 N QDD vs 5,558 N Harmonic) and
    25 N current-only force estimation (24.2 N vs 0.01 N blind zone).
(d) 80 N·m knee squat RK4 copper loss (3,929 W / 1.66 s to +60°C vs 19.9 W / +35.9°C steady)
    and humanoid upper/lower joint allocation.
"""

from pathlib import Path

from figkit import HAIR, INK, MUTED, PAL, WIRE, Fig

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets" / "ep19-joint-actuators"
OUT = HERE.parent / "ep19-joint-actuators-figure.svg"

f = Fig(1400, 520)
LABEL, MODULE, MIN = f.fs("label"), f.fs("module"), f.fs("min")
TOP_Y, BOT_Y = 8, 512

# Four panels spanning x=8..1392 (sum of widths = 1360, 3 gutters x 8 = 24)
W_A, W_B, W_C, W_D = 304, 464, 336, 256
PA, PB, PC, PD = f.place(8, 1392, (W_A, W_B, W_C, W_D), gap=8)

QDD_ROLE, HARM_ROLE, SEA_ROLE, IPRS_ROLE = "blue", "red", "purple", "amber"


def name(x, y, s, box=None, anchor="start", color=INK):
    f.text(x, y, s, size=MODULE, weight=500, color=color, box=box, anchor=anchor)


def note(x, y, s, box=None, anchor="start", color=MUTED):
    f.text(x, y, s, size=LABEL, color=color, box=box, anchor=anchor, family="serif", italic=True)


def hbar(x, y, w, h, role, value, box):
    p = PAL[role]
    bw = max(w, 3.0)
    f.add(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{h}" '
        f'fill="{p.mid}" stroke="{p.accent}" stroke-width="1"/>'
    )
    f.text(x + bw + 8, y + h / 2 + LABEL * 0.36, value, size=LABEL, weight=700, color=p.deep, box=box)


# ---------------------------------------------------------------- (a) Scaling laws
top = f.panel(PA, TOP_Y, W_A, BOT_Y - TOP_Y, IPRS_ROLE, "(a) Scaling", sub="$N$:1")
ca = f.card(PA + 10, top + 4, W_A - 20, BOT_Y - 10 - top - 4, fill="#FFFFFF", stroke=HAIR)

ix, iw = PA + 20, W_A - 40
cx0, cx1, cx2 = f.place(ix, ix + iw, (76, 62, 76), gap=25)
cy_chain = top + 20
c_mot = f.chip(cx0, cy_chain, 76, 40, "Motor", "gray", size=MIN, fill="#FFFFFF", stroke=PAL["gray"].accent)
c_gb = f.chip(cx1, cy_chain, 62, 40, "$N$:1", IPRS_ROLE, size=LABEL, weight=700)
c_jnt = f.chip(cx2, cy_chain, 76, 40, "Joint", "gray", size=MIN, fill="#FFFFFF", stroke=PAL["gray"].accent)
f.connect(c_mot, c_gb, color=WIRE, sw=1.4)
f.connect(c_gb, c_jnt, color=WIRE, sw=1.4)
note(cx0 + 38, cy_chain + 64, "$\\omega_m, I_m$", box=ca, anchor="middle")
note(cx2 + 38, cy_chain + 64, "$\\omega_j, \\tau$", box=ca, anchor="middle")

# Two opposing N^2 law cards computed via f.rows to sit cleanly inside ca (bottom = BOT_Y - 10)
law_rows = f.rows(top + 104, BOT_Y - 22, 2, gap=14)
(y_law1, h_law1), (y_law2, h_law2) = law_rows

c_inert = f.card(ix, y_law1, iw, h_law1, HARM_ROLE)
name(ix + 12, y_law1 + 34, "Reflected inertia", color=PAL[HARM_ROLE].deep, box=c_inert)
f.chip(ix + 12, y_law1 + 52, iw - 24, 46, "$I_{\\mathrm{ref}} = N^2 I_m$", HARM_ROLE,
       size=MODULE, fill="#FFFFFF", stroke=PAL[HARM_ROLE].accent, color=INK)
note(ix + 12, y_law1 + h_law1 - 20, "impact: $N^2$", box=c_inert)

c_heat = f.card(ix, y_law2, iw, h_law2, "orange")
name(ix + 12, y_law2 + 34, "Copper heat", color=PAL["orange"].deep, box=c_heat)
f.chip(ix + 12, y_law2 + 52, iw - 24, 46, "$P_{\\mathrm{heat}} = (\\tau / N K_m)^2$", "orange",
       size=LABEL, fill="#FFFFFF", stroke=PAL["orange"].accent, color=INK)
note(ix + 12, y_law2 + h_law2 - 20, "holding: $1/N^2$", box=c_heat)


# ---------------------------------------------------------------- (b) Architectures
top = f.panel(PB, TOP_Y, W_B, BOT_Y - TOP_Y, QDD_ROLE, "(b) Architectures")
bx0, bx1 = PB + 10, PB + W_B - 10
grid_cols = f.cols(bx0, bx1, 2, gap=10)
grid_rows = f.rows(top + 4, BOT_Y - 10, 2, gap=10)

archs = (
    (0, 0, "Harmonic", HARM_ROLE, False, "harmonic.jpg", "100:1, <1'"),
    (1, 0, "SEA", SEA_ROLE, False, "sea.jpg", "gear, spring"),
    (0, 1, "QDD", QDD_ROLE, True, "qdd.jpg", "6:1, transparent"),
    (1, 1, "IPRS", IPRS_ROLE, False, "iprs.jpg", "8kN, sensor"),
)

for ci, ri, title, role, is_key, img_name, spec in archs:
    x, w = grid_cols[ci]
    y, h = grid_rows[ri]
    cid = f.card(x, y, w, h, role, key=is_key)
    name(x + 12, y + 28, title, color=PAL[role].deep, box=cid)
    f.image(ASSETS / img_name, x + 12, y + 38, w - 24, 126)
    f.chip(x + 12, y + h - 46, w - 24, 36, spec, role, size=MIN,
           fill="#FFFFFF", stroke=PAL[role].accent, color=INK, family="mono")


# ---------------------------------------------------------------- (c) MuJoCo tests
top = f.panel(PC, TOP_Y, W_C, BOT_Y - TOP_Y, "green", "(c) MuJoCo", sub="Go2")
cc = f.card(PC + 10, top + 4, W_C - 20, BOT_Y - 10 - top - 4, fill="#FFFFFF", stroke=HAIR)
cx, cw = PC + 22, W_C - 44

f.image(ASSETS / "drop.jpg", cx, top + 16, cw, 120)

# Section 1: 0.80 m drop peak ground force
y_s1 = top + 168
name(cx, y_s1, "Drop $F_z$", box=cc)
note(cx + cw, y_s1, "0.80m", box=cc, anchor="end")
blx = cx + 96
bh = 28
bar_max = 112.0
for i, (lab, val_n, txt, role) in enumerate((
    ("QDD", 1767.0, "1,767 N", QDD_ROLE),
    ("Harmonic", 5558.0, "5,558 N", HARM_ROLE),
)):
    y = y_s1 + 20 + i * 44
    f.text(cx, y + bh / 2 + MIN * 0.36, lab, size=MIN, family="mono", box=cc)
    hbar(blx, y, val_n / 5558.0 * bar_max, bh, role, txt, cc)

# Section 2: 25 N push current-only force estimate (with dashed 25 N reference line)
y_s2 = top + 324
name(cx, y_s2, "Current est.", box=cc)
note(cx + cw, y_s2, "25N", box=cc, anchor="end")
ref_x = blx + bar_max
f.add(
    f'<line data-qa="ignore" x1="{ref_x:.1f}" y1="{y_s2 + 16}" x2="{ref_x:.1f}" y2="{y_s2 + 96}" '
    f'stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="4 3"/>'
)
for i, (lab, val_n, txt, role) in enumerate((
    ("QDD", 24.2, "24.2 N", QDD_ROLE),
    ("Harmonic", 0.01, "0.01 N", HARM_ROLE),
)):
    y = y_s2 + 20 + i * 44
    f.text(cx, y + bh / 2 + MIN * 0.36, lab, size=MIN, family="mono", box=cc)
    hbar(blx, y, val_n / 25.0 * bar_max, bh, role, txt, cc)


# ---------------------------------------------------------------- (d) Heat & split
top = f.panel(PD, TOP_Y, W_D, BOT_Y - TOP_Y, SEA_ROLE, "(d) Heat, split")
cd = f.card(PD + 10, top + 4, W_D - 20, BOT_Y - 10 - top - 4, fill="#FFFFFF", stroke=HAIR)
dx, dw = PD + 20, W_D - 40

# Top section: 80 N·m static squat
name(dx, top + 32, "80N·m hold", box=cd)
f.chip(dx, top + 46, dw, 42, "QDD 3,929W (1.66s)", HARM_ROLE, size=MIN,
       weight=700, fill=None, stroke=PAL[HARM_ROLE].accent, color=PAL[HARM_ROLE].deep)
f.chip(dx, top + 98, dw, 42, "Harmonic 19.9W", QDD_ROLE, size=MIN,
       weight=700, fill=None, stroke=PAL[QDD_ROLE].accent, color=PAL[QDD_ROLE].deep)

# Bottom section: Humanoid split with real G1 render + aligned upper/lower cards
y_hum = top + 174
name(dx, y_hum, "Humanoid", box=cd)
img_y = y_hum + 16
img_h = BOT_Y - 22 - img_y
img_w = 92
f.image(ASSETS / "g1_anatomy.jpg", dx, img_y, img_w, img_h)

rx = dx + img_w + 10
rw = dw - img_w - 10
(ay, ah), (ly, lh) = f.rows(img_y, img_y + img_h, 2, gap=14)
c_arm = f.card(rx, ay, rw, ah, HARM_ROLE)
name(rx + 8, ay + 30, "Arms", color=PAL[HARM_ROLE].deep, box=c_arm)
f.text(rx + 8, ay + 62, "Harmonic", size=MIN, family="mono", box=c_arm)
note(rx + 8, ay + ah - 18, "static", box=c_arm)

c_leg = f.card(rx, ly, rw, lh, QDD_ROLE)
name(rx + 8, ly + 30, "Legs", color=PAL[QDD_ROLE].deep, box=c_leg)
f.text(rx + 8, ly + 62, "QDD, IPRS", size=MIN, family="mono", box=c_leg)
note(rx + 8, ly + lh - 18, "impact", box=c_leg)

f.save(str(OUT))
print(OUT)
