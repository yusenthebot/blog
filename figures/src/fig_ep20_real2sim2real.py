"""EP20. Probe displacements, greedy force policy and paired slider simulation results.

data.json records the episode's 22-bin policy and the held-out comparison.
The fixed-force sweep reuses the same 4096 settings, including the initial probe.
"""

import bisect
import json
from pathlib import Path

from figkit import HAIR, INK, MUTED, PAL, Fig

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets" / "ep20-real2sim2real"
DATA = json.loads((ASSETS / "data.json").read_text())
f = Fig(1400, 512)
label, module, title = (f.fs(k) for k in ("label", "module", "title"))
blue, orange = PAL["blue"].deep, PAL["amber"].deep
a, b, c = f.place(8, 1392, (358, 540, 466), gap=10)


def text(box, x, y, value, *, color=INK, size=module, bold=False, anchor="start"):
    f.text(
        x,
        y,
        value,
        box=box,
        anchor=anchor,
        color=color,
        size=size,
        weight=700 if bold else 500,
    )


def rect(x, y, w, h, color):
    f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')


def xmap(d):
    return b + 62 + d * 12


def ymap(u):
    return 403 - (u - 2) * 35


f.panel(a, 8, 358, 496, "gray", "(a) Trial pull", sub="4.7 N · 180 ms")
for i, (name, displacement) in enumerate(zip(("Empty", "Loaded"), DATA["probe_mm"])):
    y = 69 + i * 215
    box = f.card(a + 12, y, 334, 207, fill="#fff", stroke=HAIR)
    f.image(ASSETS / f"drawer{i}.jpg", a + 20, y + 8, 318, 145)
    text(box, a + 26, y + 188, name, bold=True)
    text(
        box,
        a + 332,
        y + 188,
        f"{displacement:.2f} mm",
        anchor="end",
        color=blue,
        bold=True,
    )

f.panel(b, 8, 540, 496, "blue", "(b) Shared policy", sub="22 bins × 30 forces")
box = f.card(b + 12, 69, 516, 422, fill="#fff", stroke=HAIR)
text(box, b + 34, 106, "Follow-up force (N)", color=blue, bold=True)
for n in (2, 4, 6, 8, 10):
    f.line(f"M{b + 62} {ymap(n)} h432", sw=1.2)
    text(box, b + 48, ymap(n) + 6, str(n), anchor="end", color=MUTED, size=label)
for n in range(0, 37, 6):
    text(box, xmap(n), 431, str(n), anchor="middle", color=MUTED, size=label)
text(box, b + 275, 471, "Probe displacement (mm)", anchor="middle")
edges = DATA["edges_mm"]
steps = DATA["policy"]
path = f"M{xmap(0)} {ymap(steps[0])}"
for d, u in zip(edges, steps[1:]):
    path += f" H{xmap(d)} V{ymap(u)}"
f.line(path + f" H{xmap(36)}", color=blue, sw=4.5)
for i, d in enumerate(DATA["probe_mm"]):
    u = steps[bisect.bisect_right(edges, d)]
    x, y = xmap(d), ymap(u)
    if i == 0:
        f.line(f"M{x} {y - 12} v-47 h-9", color=orange, sw=1.5, dashed=True)
    f.add(
        f'<circle cx="{x}" cy="{y}" r="8" fill="{orange}" stroke="white" stroke-width="2"/>'
    )
    text(
        box,
        x + (-15 if i == 0 else 18),
        y - (65 if i == 0 else 18),
        ("Empty" if i == 0 else "Loaded") + f" · {u:.1f} N",
        color=orange,
        bold=True,
        anchor="end" if i == 0 else "start",
    )

f.panel(c, 8, 466, 496, "amber", "(c) Held-out trials", sub=f"$n$ = {DATA['n']:,}")
cb = f.card(c + 12, 69, 442, 422, fill="#fff", stroke=HAIR)
text(cb, c + 32, 106, "Success rate", bold=True)
fixed = next(r for r in DATA["sweep"] if r["force"] == 4.7)
best = max(DATA["sweep"], key=lambda r: r["within_band"])
for i, (name, row, col) in enumerate(
    [
        (f"Fixed · {fixed['force']:.1f} N", fixed, MUTED),
        (f"Best fixed · {best['force']:.1f} N", best, MUTED),
        ("Probe policy", DATA["learned"], blue),
    ]
):
    y = 157 + 117 * i
    p = row["within_band"] / DATA["n"]
    text(cb, c + 32, y, name, bold=True, color=col)
    text(
        cb,
        c + 434,
        y,
        f"{100 * p:.2f}%",
        bold=True,
        color=col,
        anchor="end",
        size=title,
    )
    rect(c + 32, y + 15, 402, 20, "#E9EBF0")
    rect(c + 32, y + 15, 402 * p, 20, col)
    text(
        cb, c + 32, y + 65, f"{row['within_band']:,} successes", size=label, color=MUTED
    )
    text(
        cb,
        c + 434,
        y + 65,
        f"{row['hits']:,} collisions",
        size=label,
        color=MUTED,
        anchor="end",
    )
f.save(str(HERE.parent / "ep20-real2sim2real-figure.svg"))
