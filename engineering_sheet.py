"""Two-sheet engineering drawing set (concept): detonation-pressure-gain core turbofan.
Sheet 1: general arrangement — plan view w/ cutting plane, front view, Section A-A with
         item balloons, per-material hatching, flagnotes, ISO-7200-style title block.
Sheet 2: combustor detail — developed (unrolled) channel, Section C-C through the wave,
         injector port detail.
Conventions per ASME Y14.1/Y14.5 & ISO 128/7200 (see engineering-drawing references).
Output: engine_concept_engineering_sheet.png/.pdf/.svg  +  _sheet2.png/.pdf/.svg
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon

INK, THIN, DIM, HATCH = "#111418", "#2b2f36", "#8a1f1f", "#7d8894"
LIGHT, BLUE, ACCENT = "#e6e9ee", "#1a5fb4", "#b4690e"
W, H = 22.0, 17.0

# ------------------------------------------------------------------ helpers
def new_sheet():
    fig = plt.figure(figsize=(W, H), dpi=150)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H)
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), W, H, fc="white", ec="none"))
    return fig, ax

def frame(ax, title, sheet_no, sheets=2):
    rect(ax, 0.45, 0.45, W - 0.9, H - 0.9, c=INK, lw=1.6)
    rect(ax, 0.62, 0.62, W - 1.24, H - 1.24, c=INK, lw=0.6)
    for i in range(1, 8):
        x = 0.62 + i * (W - 1.24) / 8
        text(ax, x, H - 0.55, str(8 - i), size=7, ha="center")
        text(ax, x, 0.55, str(8 - i), size=7, ha="center")
    for i, L in enumerate("DCBA"):
        y = 0.62 + (i + 0.5) * (H - 1.24) / 4
        text(ax, 0.55, y, L, size=7, ha="center")
        text(ax, W - 0.55, y, L, size=7, ha="center")
    text(ax, W / 2, H - 0.55, title, size=9, ha="center", weight="bold")
    text(ax, W - 1.05, 0.55, f"SHEET {sheet_no} OF {sheets}", size=7, ha="right")

def rect(ax, x, y, w, h, c=INK, lw=0.9, fc="none", hatch=None, z=3, ls="-"):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=c, lw=lw, hatch=hatch, zorder=z, ls=ls))

def text(ax, x, y, s, size=8, c=INK, ha="left", va="center", weight="normal",
         rot=0, z=6, style="normal", family="DejaVu Sans"):
    ax.text(x, y, s, fontsize=size, color=c, ha=ha, va=va, weight=weight,
            rotation=rot, zorder=z, style=style, family=family)

def line(ax, x0, y0, x1, y1, c=INK, lw=0.9, ls="-", z=3, cap="butt"):
    ax.plot([x0, x1], [y0, y1], color=c, lw=lw, ls=ls, zorder=z, solid_capstyle=cap)

def vline(ax, x, y0, y1, **kw): line(ax, x, y0, x, y1, **kw)
def hline(ax, y, x0, x1, **kw): line(ax, x0, y, x1, y, **kw)

def arrow(ax, x0, y0, x1, y1, c=DIM, lw=0.8, ms=7, z=5):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=c, lw=lw,
                                mutation_scale=ms, shrinkA=0, shrinkB=0), zorder=z)

def dot(ax, x, y, r=0.022, c=INK, z=6): ax.add_patch(Circle((x, y), r, fc=c, ec="none", zorder=z))

def centerline(ax, x0, y0, x1, y1, c="#5a5f6a", z=2):
    line(ax, x0, y0, x1, y1, c=c, lw=0.55, ls=(0, (10, 3, 2, 3)), z=z)

def balloon(ax, bx, by, num, px, py, r=0.155, size=7.0, z=7):
    line(ax, px, py, bx, by, c=THIN, lw=0.6, z=z)
    ax.add_patch(Circle((bx, by), r, fc="white", ec=INK, lw=0.9, zorder=z))
    text(ax, bx, by, str(num), size=size, ha="center", va="center", z=z + 1)

def flag(ax, px, py, tx, ty, num, s, size=7.2):
    line(ax, px, py, tx, ty, c=THIN, lw=0.6, z=5)
    dot(ax, px, py)
    tri = Polygon([[tx, ty + 0.16], [tx + 0.26, ty + 0.16], [tx + 0.13, ty]], closed=True,
                  fc="white", ec=INK, lw=0.8, zorder=6)
    ax.add_patch(tri)
    text(ax, tx + 0.13, ty + 0.08, f"Δ{num}", size=6.2, ha="center", va="center", z=7)
    text(ax, tx + 0.30, ty + 0.08, s, size=size, va="center", z=6)

def dim_h(ax, x0, x1, y, lab, size=7.5, ext_y=None, va="bottom"):
    if ext_y is not None:
        for xx in (x0, x1): line(ax, xx, ext_y, xx, y + (0.1 if va == "bottom" else -0.1), c=THIN, lw=0.5, z=4)
    line(ax, x0, y, x1, y, c=DIM, lw=0.8, z=5)
    arrow(ax, x0, y, x0 + (0.09 if x1 > x0 else -0.09), y)
    arrow(ax, x1, y, x1 + (-0.09 if x1 > x0 else 0.09), y)
    text(ax, (x0 + x1) / 2, y + (0.13 if va == "bottom" else -0.15), lab, size=size, c=DIM,
         ha="center", va=va, z=6)

def dim_v(ax, y0, y1, x, lab, size=7.5, side="left"):
    line(ax, x, y0, x, y1, c=DIM, lw=0.8, z=5)
    arrow(ax, x, y0, x, y0 + (0.09 if y1 > y0 else -0.09))
    arrow(ax, x, y1, x, y1 + (-0.09 if y1 > y0 else 0.09))
    text(ax, x + (-0.15 if side == "left" else 0.15), (y0 + y1) / 2, lab, size=size, c=DIM,
         ha="right" if side == "left" else "left", va="center", rot=90, z=6)

def table(ax, x, y, colw, rowh, cells, size=7.0, header=True):
    for i, row in enumerate(cells):
        yy = y - (i + 1) * rowh
        fc = "#dfe4ea" if (header and i == 0) else ("white" if i % 2 else LIGHT)
        ax.add_patch(Rectangle((x, yy), sum(colw), rowh, fc=fc, ec=INK, lw=0.6, zorder=4))
        xx = x
        for j, cell in enumerate(row):
            text(ax, xx + 0.04, yy + rowh / 2, cell, size=size, va="center", z=6,
                 weight="bold" if (header and i == 0) else "normal")
            xx += colw[j]
    return y - rowh * len(cells)

def cut_band(ax, xs, y_outer, y_inner, hatch, fc="#f4f6f9", z=3, ec=INK, lw=1.0):
    poly = list(zip(xs, y_outer)) + list(zip(xs[::-1], y_inner[::-1]))
    ax.add_patch(Polygon(poly, closed=True, fc=fc, ec=ec, lw=lw, hatch=hatch, zorder=z, joinstyle="miter"))

def third_angle_symbol(ax, cx, cy):
    """truncated cone + circles on right = third-angle projection (ASME Y14.3)."""
    t = [[cx - 0.34, cy - 0.15], [cx - 0.12, cy - 0.075], [cx - 0.12, cy + 0.075], [cx - 0.34, cy + 0.15]]
    ax.add_patch(Polygon(t, closed=True, fc="none", ec=INK, lw=0.8, zorder=6))
    ax.add_patch(Circle((cx + 0.16, cy), 0.11, fc="none", ec=INK, lw=0.8, zorder=6))
    ax.add_patch(Circle((cx + 0.16, cy), 0.055, fc="none", ec=INK, lw=0.8, zorder=6))
    text(ax, cx - 0.06, cy - 0.26, "THIRD ANGLE", size=5.5, ha="center", z=6)

def title_block(ax, sheet_no, sheet_title, rev_note="A"):
    X, Y, TW_, TH_ = 12.95, 0.70, 8.60, 2.30
    rect(ax, X, Y, TW_, TH_, c=INK, lw=1.3)
    hline(ax, Y + 1.05, X, X + TW_, c=INK, lw=0.9)
    hline(ax, Y + 1.55, X, X + TW_, c=INK, lw=0.9)
    vline(ax, X + 5.35, Y, Y + 1.05, c=INK, lw=0.9)
    text(ax, X + 0.12, Y + 1.83, sheet_title, size=10, weight="bold")
    text(ax, X + 0.12, Y + 1.30, "CONCEPT GENERAL ARRANGEMENT — STUDY SCENARIO A (STATIC, SEA LEVEL)",
         size=8.0)
    text(ax, X + 0.12, Y + 0.80, "PROGRAM: FIRST-PRINCIPLES MAX-THRUST PROPULSION STUDY (ANALYTICAL)",
         size=6.6)
    text(ax, X + 0.12, Y + 0.58, "DATUM = ENGINE AXIS · UNITS: SI/mm · STATIONS S1…S9", size=6.6)
    text(ax, X + 0.12, Y + 0.36, "DO NOT SCALE DRAWING. INTERPRET PER ASME Y14.5-2018.", size=6.6)
    text(ax, X + 0.12, Y + 0.14, "STATUS: CONCEPTUAL — NOT FOR MANUFACTURE, NOT FOR FLIGHT, NO SAFETY CASE.",
         size=6.6, weight="bold", c=DIM)
    third_angle_symbol(ax, X + 4.55, Y + 0.68)
    rows = [("DWG NO.", "MX-T-DE-0001"), ("REV", rev_note), ("SCALE", "NTS"),
            ("SHEET", f"{sheet_no} OF 2"), ("MASS", "SEE SPEC TABLE"), ("SIZE", "D")]
    yy = Y + 1.05
    for k, v in rows:
        text(ax, X + 5.48, yy - 0.11, f"{k}: {v}", size=6.5)
        yy -= 0.175
    return X, Y, TW_

def rev_block(ax, x=17.95, y=5.55):
    text(ax, x, y + 0.30, "REVISIONS", size=8.5, weight="bold")
    cells = [["REV", "DESCRIPTION", "DATE", "BY"],
             ["A", "INITIAL ISSUE, CONCEPT ARCHITECTURE", "2026-11-29", "PROP STUDY"]]
    b = table(ax, x, y, [0.42, 1.55, 0.85, 0.78], 0.235, cells, size=6.8)
    return x, b

# ════════════════════════════════════════════════════════════ SHEET 1
def sheet1():
    fig, ax = new_sheet()
    frame(ax, "DETONATION-PRESSURE-GAIN CORE — MAX-THRUST AIRBREATHING ENGINE, CONCEPT — "
              "GENERAL ARRANGEMENT", 1)
    ax.text(11.0, 9.2, "CONCEPTUAL RESEARCH ARTIFACT — NOT FOR MANUFACTURE",
            fontsize=44, color="#c2c8d2", ha="center", va="center", rotation=24,
            weight="bold", zorder=1, alpha=0.34)

    # ---------------- PLAN VIEW + cutting plane A-A
    PX0, PY = 1.15, 14.30
    rect(ax, PX0, PY - 1.02, 9.2, 2.04, c=INK, lw=1.0)
    stas = [(0, "S1"), (900, "S2"), (1450, "S3"), (2000, "S4"), (3060, "S5"),
            (3210, "S6"), (3620, "S7"), (4250, "S8"), (5050, "S9")]
    for s, nm in stas:
        x = PX0 + s / 5600.0 * 9.2
        vline(ax, x, PY - 1.02, PY - 1.16, c=THIN, lw=0.6, z=4)
        text(ax, x, PY - 1.30, nm, size=6.2, ha="center")
    text(ax, PX0 + 4.6, PY + 1.52, "PLAN VIEW (SCALE: NTS) — STATION PROGRESSION S1…S9",
         size=8.5, ha="center", weight="bold")
    centerline(ax, PX0, PY, PX0 + 9.2, PY)
    text(ax, PX0, PY - 0.72, "ENGINE DATUM AXIS", size=6.2, c=DIM)
    # cutting plane line (thick, long–double–short dash) with direction arrows
    xA, yA = PX0 + 0.2, PY - 2.35
    vline(ax, xA, PY - 0.85, PY + 0.85, c="#000000", lw=1.7, z=5, cap="butt")
    line(ax, xA - 0.25, PY + 0.85, xA + 0.25, PY + 0.85, c="#000000", lw=1.7)
    line(ax, xA - 0.25, PY - 0.85, xA + 0.25, PY - 0.85, c="#000000", lw=1.7)
    arrow(ax, xA, PY + 0.85, xA, PY + 1.25, c=INK, lw=1.0, ms=8)
    text(ax, xA - 0.12, PY + 1.35, "A", size=9, weight="bold")
    text(ax, xA + 0.35, PY - 1.55, "SECTION A-A\n(CUTTING PLANE, VIEW DIRECTION ↕)",
         size=6.4, va="center")

    # ---------------- FRONT VIEW
    CX, CY = 17.55, 14.30
    for d, ls, lab in [(3910, "-", "⌀3,910 CAPTURE"), (2100, (0, (6, 2)), "⌀2,100 BYPASS DUCT"),
                       (1920, (0, (4, 2)), "⌀1,920 CHANNEL"), (1320, (0, (3, 2)), "⌀1,320 HUB")]:
        rr = d / 3910.0 * 1.95
        ax.add_patch(Circle((CX, CY), rr, fc="none", ec=INK, lw=1.0, ls=ls, zorder=3))
        text(ax, CX + rr * 0.74, CY + rr * 0.74, lab, size=6.4)
    for a in np.linspace(0, 2 * np.pi, 24, endpoint=False):
        ax.add_patch(Circle((CX + (960 / 3910.0 * 1.95) * np.cos(a),
                             CY + (960 / 3910.0 * 1.95) * np.sin(a)),
                            0.033, fc=BLUE, ec="none", zorder=5))
    centerline(ax, CX - 2.2, CY, CX + 2.2, CY)
    centerline(ax, CX, CY - 2.2, CX, CY + 2.2)
    dim_v(ax, CY - 1.95, CY + 1.95, CX - 2.30, "⌀3,910")
    text(ax, CX, CY + 2.40, "FRONT VIEW — CAPTURE ENVELOPE 12.0 m² (ENVELOPE CAP)",
         size=8.5, ha="center", weight="bold")

    # ---------------- SECTION A-A
    X0, X1, AY = 1.15, 19.4, 9.55
    def X(s): return X0 + s / 5600.0 * (X1 - X0)
    def R(r): return r / (3900 / 2) * 2.30 * 1.55
    xc = np.linspace(0, 5600, 220)
    def r_out(s):
        s = np.asarray(s, float)
        r = np.where(s < 300, 1050 * (np.clip(s, 0, 300) / 300) ** 0.6 + 60, 1050.0)
        tail = np.clip(s - 4400, 0, 1200)
        return np.where(s > 4400, 1050 - 830 * (tail / 1200.0) ** 1.2, r)
    xs, ro = X(xc), r_out(xc)
    # cut casing bands (hatch per material: outer = steel)
    cut_band(ax, xs, AY + R(ro), AY + R(ro) - 0.10, "//", fc="#dfe4ea")            # top steel
    cut_band(ax, xs, AY - R(ro) + 0.10, AY - R(ro), "//", fc="#dfe4ea")           # bottom steel
    ax.plot(xs, AY + R(ro), color=INK, lw=1.1)
    ax.plot(xs, AY - R(ro), color=INK, lw=1.1)
    # nose bullet
    xb = np.linspace(0, 900, 90)
    rb = 160 + 300 * (xb / 900.0) ** 1.6
    ax.fill_between(X(xb), AY - R(rb), AY + R(rb), fc="#e7ebf0", ec=INK, lw=1.0, zorder=3)
    for s0, rr in [(250, 200), (450, 260), (650, 300)]:
        dot(ax, X(s0), AY, 0.05)
    # hub/shaft band (titanium hatch)
    hx = np.linspace(500, 3800, 60)
    cut_band(ax, X(hx), AY + R(np.full_like(hx, 200)), AY - R(np.full_like(hx, 200)),
             "\\\\", fc="#eef1f6", z=3, ec=INK, lw=0.9)
    # hidden-line representation of rear shaft beyond cut (phantom style not required)
    line(ax, X(3800), AY, X(5200), AY, c=THIN, lw=1.0, ls=(0, (6, 2)), z=3)
    # fan blades
    for a in np.linspace(-0.35, 0.35, 5):
        for s0 in (860, 890):
            line(ax, X(s0), AY + R(420) * np.cos(a), X(s0) + 0.13, AY + R(1340) * np.cos(a + 0.55))
            line(ax, X(s0), AY - R(420) * np.cos(a), X(s0) + 0.13, AY - R(1340) * np.cos(a + 0.55))
    # HPC stages
    for s0 in np.linspace(1480, 1860, 5):
        line(ax, X(s0), AY + R(300), X(s0) + 0.10, AY + R(640))
        line(ax, X(s0), AY - R(300), X(s0) + 0.10, AY - R(640))
    # RDE channel liners (CMC hatch) + walls
    xch = np.linspace(2000, 3060, 80)
    cut_band(ax, X(xch), AY + R(np.full_like(xch, 960)), AY + R(np.full_like(xch, 660)),
             "xx", fc="#f3ece4", z=4, lw=0.9)
    cut_band(ax, X(xch), AY - R(np.full_like(xch, 660)), AY - R(np.full_like(xch, 960)),
             "xx", fc="#f3ece4", z=4, lw=0.9)
    for rr in (660, 960):
        yv = R(np.full_like(xch, rr))
        ax.plot(X(xch), AY + yv, color=INK, lw=1.0, zorder=5)
        ax.plot(X(xch), AY - yv, color=INK, lw=1.0, zorder=5)
    # injector ports
    for s0 in (2200, 2800):
        for a in np.linspace(-0.30, 0.30, 3):
            line(ax, X(s0), AY + R(660) * np.cos(a), X(s0), AY + R(760) * np.cos(a), c=BLUE, lw=1.3, z=5)
            line(ax, X(s0), AY - R(660) * np.cos(a), X(s0), AY - R(760) * np.cos(a), c=BLUE, lw=1.3, z=5)
    # CJ front + reaction wake
    f0, f1 = X(2200) + 0.35, X(2200) + 0.35 + (X(3060) - X(2200)) * 0.093
    ax.plot([f0, f1], [AY + R(966), AY + R(660)], color="#e8a33d", lw=2.6, zorder=6)
    ax.plot([f0, f1], [AY - R(966), AY - R(660)], color="#e8a33d", lw=2.6, zorder=6)
    ax.plot([f0 + 0.10, f1 + 0.10], [AY + R(966), AY + R(660)], color="#c98a2b", lw=1.4,
            ls=(0, (3, 2)), zorder=6)
    ax.plot([f0 + 0.10, f1 + 0.10], [AY - R(966), AY - R(660)], color="#c98a2b", lw=1.4,
            ls=(0, (3, 2)), zorder=6)
    # turbines
    for s0, tilt in [(3210, -0.5), (3260, -0.4), (3420, -0.35), (3470, -0.3), (3620, 0.45), (3670, 0.5)]:
        for a in np.linspace(-0.32, 0.32, 3):
            line(ax, X(s0), AY + R(660) * np.cos(a), X(s0) + 0.08, AY + R(940) * np.cos(a + tilt))
            line(ax, X(s0), AY - R(660) * np.cos(a), X(s0) + 0.08, AY - R(940) * np.cos(a + tilt))
    # nozzle
    ns = np.linspace(3800, 5050, 120)
    nr = np.where(ns < 4250, 420 - 300 * (np.clip(ns, 3800, 4250) - 3800) / 450,
                  300 + 320 * (np.clip(ns - 4250, 0, 800) / 800) ** 1.1)
    ax.plot(X(ns), AY + R(nr), color=INK, lw=1.2, zorder=4)
    ax.plot(X(ns), AY - R(nr), color=INK, lw=1.2, zorder=4)
    vline(ax, X(4250), AY + R(300), AY - R(300), c=INK, lw=0.9, z=4)
    # datum axis + station marks
    centerline(ax, X(-150), AY, X(5250), AY, c=DIM)
    text(ax, X(4450), AY + 0.10, "ENGINE DATUM AXIS", size=6.2, c=DIM, rot=90, ha="right")
    for s, nm in stas:
        vline(ax, X(s), AY - 3.05, AY - 2.85, c=THIN, lw=0.6, z=5)
        text(ax, X(s), AY - 3.45, f"{nm}\n({s})", size=6.2, ha="center", va="top")
    # flow arrows
    for xa, yr in [(X(1150), AY + R(700) * 0.6), (X(1850), AY + R(560) * 0.6),
                   (X(2000), AY + R(806) * 0.4), (X(3100), AY + R(806) * 0.4),
                   (X(3400), AY + R(880) * 0.5), (X(4200), AY + R(330))]:
        arrow(ax, xa, yr, xa + 0.34, yr, c=BLUE, lw=0.9, ms=6)
    arrow(ax, X(2450), AY + R(810), X(2660), AY + R(810), c="#e6801a", lw=1.3, ms=8)
    text(ax, X(2550), AY + R(810) + 0.11, "WAVE PROPAGATION", size=6.0, c="#c26a10", ha="center")
    # item balloons tied to parts list (zone refs approximate)
    balloon(ax, X(320), AY + 2.75, 1, X(300), AY + R(140))
    balloon(ax, X(900), AY - 2.55, 2, X(900), AY - R(900))
    balloon(ax, X(1650), AY + 2.80, 3, X(1650), AY + R(600))
    balloon(ax, X(2400), AY - 2.90, 4, X(2400), AY - R(810))
    balloon(ax, X(2820), AY + 2.60, 5, X(2800), AY + R(700))
    balloon(ax, X(3260), AY - 2.55, 6, X(3260), AY - R(800))
    balloon(ax, X(3720), AY + 2.20, 7, X(3700), AY + R(880))
    balloon(ax, X(4650), AY + 1.95, 8, X(4600), AY + R(380))
    # dimensions
    dim_h(ax, X(0), X(5600), 5.95, "5600 (OVERALL LENGTH)", ext_y=AY - 3.05)
    dim_h(ax, X(900), X(3260), 5.42, "2360 (COLD/AUGMENT SECTION, DATUM S2–S6)", ext_y=AY - 3.05)
    dim_h(ax, X(2000), X(3060), 12.35, "1060 (RDE CHANNEL LENGTH)", ext_y=AY + R(960))
    dim_h(ax, X(4250), X(5050), 12.35, "800 (DIVERGENT SECTION)", ext_y=AY + R(320))
    dim_v(ax, AY - R(1050), AY + R(1050), X(-300), "⌀2,100")
    dim_v(ax, AY - R(966), AY + R(966), X(5450), "⌀1,920", side="right")
    dim_v(ax, AY - R(620), AY + R(620), X(5150), "⌀620", side="right")
    text(ax, X0, 6.62, "SECTION A-A (CUTAWAY) — SCALE: NTS, VERTICAL EXAGGERATED ×1.55 — "
                       "DIMS IN mm — FLAGNOTES Δ1…Δ4 PER NOTE LIST", size=8.5, weight="bold")
    # component callouts
    text(ax, X(950), AY + 2.45, "FAN, ⌀3,910, CFRP ×16", size=7.0, ha="center")
    text(ax, X(1650), AY + 2.10, "HP COMPRESSOR, EPR 28:1", size=7.0, ha="center")
    text(ax, X(2530), AY + 2.55, "ROTATING-DETONATION COMBUSTOR (ANNULAR CHANNEL) · "
         "2 INJECTOR ROWS × 24 PORTS", size=7.0, ha="center")
    text(ax, X(2530), AY - 2.45, "CJ FRONT + REACTION ZONE (CONSTANT-VOLUME) · WAVE ≈120 Hz, PROJECTED",
         size=7.0, ha="center")
    text(ax, X(800) - 0.95, AY + 2.20, "BYPASS DUCT, ⌀2,100, BPR 0.5:1", size=7.0, ha="left")
    text(ax, X(1600) - 0.55, AY - 1.95, "NOSE BULLET", size=7.0)
    text(ax, X(3320) - 0.40, AY + 1.85, "HP TURBINE (COOLED), TIT 2 200 K", size=7.0)
    text(ax, X(3900) + 0.30, AY + 1.55, "CD NOZZLE, EXIT ⌀620", size=7.0)
    # flagnotes
    flag(ax, X(2500), AY + R(880), X(2530) + 3.2, AY + 1.35, 1, "PRESSURE-GAIN CORE")
    flag(ax, X(2200), AY + R(700), X(2150) - 0.4, AY - 1.55, 2, "INJECTOR PITCH 15°")
    flag(ax, X(3260), AY + R(860), X(3300) + 2.2, AY + 0.95, 3, "COOLING BUDGET 22 %")
    flag(ax, X(1000), AY + R(700), X(900) - 1.2, AY + 1.05, 4, "NO PRECOOLER (STATIC DUTY)")

    # ---------------- blocks
    NX, NY = 0.75, 5.10
    text(ax, NX, NY + 0.30, "NOTES", size=9, weight="bold")
    notes = [
     "1. INTERPRET PER ASME Y14.5-2018. UNITS mm UNLESS NOTED. THIRD-ANGLE PROJECTION PER",
     "   ASME Y14.3. DO NOT SCALE DRAWING.",
     "2. CONCEPTUAL RESEARCH ARTIFACT OF AN ANALYTICAL STUDY. NOT MANUFACTURABLE. NOTHING HERE",
     "   IS A SAFETY CASE. NO HARDWARE MAY BE BUILT FROM THIS SHEET.",
     "3. DESIGN INTENT: MAXIMISE SUSTAINED NET STATIC SEA-LEVEL THRUST WITHIN ENVELOPE CAPS:",
     "   CAPTURE AREA ≤12.0 m²; PROPULSION-SYSTEM DRY MASS ≤60 t; FULL-POWER DURATION 120 s;",
     "   ALL ENERGY ONBOARD; ATMOSPHERIC AIR IS THE PRINCIPAL WORKING FLUID (SCENARIO A).",
     "   FUEL MASS ACCOUNTED SEPARATELY (≈16.8 t AT 120 s).",
     "4. ARCHITECTURE: TWO-SPOOL LOW-BYPASS AUGMENTED TURBOFAN WITH ROTATING-DETONATION COMBUSTOR",
     "   REPLACING THE ANNULAR DEFLAGRATIVE COMBUSTOR. MECHANISM IS PRIOR ART (1950s–PRESENT).",
     "   THIS SHEET CLAIMS INTEGRATION ARCHITECTURE ONLY, NOT NEW PHYSICS.",
     "5. PERFORMANCE: (P) PROJECTION FROM SIMPLIFIED CYCLE MODEL; (D) DERIVED FROM DEMONSTRATED",
     "   HARDWARE; (A) ANALOGY ESTIMATE. NO CFD OR TEST DATA UNDERLIES ANY (P) ENTRY.",
     "6. CEILING: GAS-SIDE TEMPERATURE 2.2–2.6 ×10³ K LIMITS IDEAL EXIT VELOCITY TO ≈2.0–2.3 km/s.",
     "   DEMONSTRATED LOW-BYPASS AUGMENTED ACHIEVE ≈1.55 km/s PER (kg/s) AIR AND 205 kN/m² — THE",
     "   FRONTAL-AREA TARGET THIS DESIGN ATTEMPTS TO MATCH, NOT EXCEED BY A STEP CHANGE.",
     "7. IF COOLANT FRACTION EXCEEDS 35 % OF COMPRESSOR FLOW THE PRESSURE-GAIN BENEFIT IS VOID.",
     "8. START: SPOOL-UP → IGNITER → DDT RUN-UP TO SELF-SUSTAINED WAVE → THROTTLE ALONG THE",
     "   WAVE-CAPTURE BOUNDARY ONLY.",
     "9. NOISE, VIBRATION, OVERPRESSURE AND FRAGMENTATION ARE OUT OF SCOPE HERE AND MUST BE",
     "   ASSESSED BEFORE ANY PHYSICAL TEST PROGRAM IS PROPOSED.",
     "10. FLAGNOTES: Δ1 PRESSURE-GAIN CORE · Δ2 INJECTOR GEOMETRY · Δ3 THERMAL BUDGET ·",
     "    Δ4 NO PRECOOLER. SEE SHEET 2 FOR COMBUSTOR DETAIL.",
    ]
    yy = NY - 0.05
    for n in notes:
        text(ax, NX, yy, n, size=6.5, va="top"); yy -= 0.196

    SX, SY = 7.55, 5.55
    text(ax, SX, SY + 0.30, "PRINCIPAL SPECIFICATIONS", size=8.5, weight="bold")
    spec = [["PARAMETER", "VALUE", "STATUS"],
            ["STATIC NET THRUST (S.L.)", "2.4–3.0 MN", "(P/A)"],
            ["THRUST / CAPTURE AREA", "205 kN/m²", "(D)"],
            ["SPECIFIC THRUST (STATIC)", "1 550 N per (kg/s)", "(D)"],
            ["THRUST / DRY MASS", "≈6.6 : 1", "(A)"],
            ["PROPULSION DRY MASS", "≤60 t (≈37 t)", "(A)"],
            ["TURBINE INLET TEMPERATURE", "2 200 K (metal 1 350 K)", "(D)"],
            ["RDE EXIT TOTAL TEMP.", "≈2 600 K", "(P)"],
            ["ENGINE PRESSURE RATIO", "28 : 1", "(D)"],
            ["BYPASS RATIO", "0.5 : 1", "(P)"],
            ["WAVE FREQUENCY (MEAN ⌀1 920)", "≈120 Hz, 1 WAVE", "(P)"],
            ["PRESSURE-GAIN CYCLE BENEFIT", "15–25 % vs DEFLAG.", "(A)"],
            ["INJECTOR PORTS", "2 ROWS × 24 = 48", "(P)"],
            ["COOLANT BUDGET (COMP. BLEED)", "22 % OF FLOW", "(P)"],
            ["FUEL FLOW AT FULL POWER", "≈140 kg/s (JET-A-1)", "(A)"],
            ["FULL-POWER LIFE TARGET", "120 s, 10 STARTS", "(P)"]]
    table(ax, SX, SY, [2.95, 1.55, 0.70], 0.235, spec, size=6.8)

    BX, BY = 13.05, 5.55
    text(ax, BX, BY + 0.30, "PARTS LIST (MAJOR ITEMS) — BALLOONED ON SECTION A-A",
         size=8.5, weight="bold")
    bom = [["ITEM", "COMPONENT", "MATERIAL / NOTE", "QTY"],
           ["1", "INTAKE + NOSE BULLET", "Ti-6Al-4V SKIN", "1"],
           ["2", "FAN ⌀3,910", "CFRP BLADES, Ti BLISK", "1"],
           ["3", "HP COMPRESSOR, 6-STAGE", "Ti-6Al-4V / Inco 718", "1"],
           ["4", "RDE CHANNEL LINERS", "SiC/SiC CMC (PROJ.)", "2"],
           ["5", "INJECTOR PORTS", "HASTELLOY-X", "48"],
           ["6", "HP TURBINE, COOLED", "SINGLE-CRYSTAL + TBC", "1"],
           ["7", "LP TURBINE", "TiAl / Inco 718", "1"],
           ["8", "CD NOZZLE", "Inco 718 + FILM COOL", "1"],
           ["9", "FUEL + CONTROL SYSTEM", "FADEC, ISOLATED", "1"]]
    table(ax, BX, BY, [0.50, 1.95, 1.90, 0.40], 0.235, bom, size=6.8)

    rev_x, rev_bot = rev_block(ax)
    text(ax, rev_x, rev_bot - 0.12, "UNLESS OTHERWISE NOTED:", size=7.4, weight="bold", va="top")
    tol = [["LINEAR, mm", "±0.5"], ["CHANNEL WALL ANGULARITY", "±0.05 mm/m (P)"],
           ["INJECTOR PITCH", "15° ±0.2°"], ["THERMAL CLEARANCE, HPT", "PER MAT. REVIEW"]]
    table(ax, rev_x, rev_bot - 0.25, [1.85, 1.75], 0.235, tol, size=6.8, header=False)
    text(ax, rev_x, rev_bot - 1.42, "APPROVALS: DRAWN ______ CHK ______ ENG ______ DATE ______",
         size=6.6, va="top")
    text(ax, rev_x, rev_bot - 1.62, "THIS DOCUMENT IS THE PROPERTY OF THE RESEARCH PROGRAM ABOVE.",
         size=6.2, va="top", c="#5a5f6a")

    title_block(ax, 1, "DETONATION-PRESSURE-GAIN CORE, MAX-THRUST AIRBREATHING ENGINE")
    fig.savefig("engine_concept_engineering_sheet.png", dpi=150, facecolor="white")
    fig.savefig("engine_concept_engineering_sheet.pdf", facecolor="white")
    fig.savefig("engine_concept_engineering_sheet.svg", facecolor="white")
    plt.close(fig)
    print("sheet 1 saved")

# ════════════════════════════════════════════════════════════ SHEET 2
def sheet2():
    fig, ax = new_sheet()
    frame(ax, "DETONATION-PRESSURE-GAIN CORE — COMBUSTOR DETAIL (MODULES 4 & 5) — "
              "SHEET 2 OF 2", 2)
    ax.text(11.0, 9.0, "CONCEPTUAL RESEARCH ARTIFACT — NOT FOR MANUFACTURE",
            fontsize=44, color="#c2c8d2", ha="center", va="center", rotation=24,
            weight="bold", zorder=1, alpha=0.34)

    # ---------------- DETAIL B: developed (unrolled) channel
    # developed length = mean circumference per wave = π × 1,920 = 6,028 mm (ONE DOMINANT WAVE)
    DEV = 6028.0
    DX0, DY0, DW, DH = 1.15, 9.30, 15.4, 3.1     # channel flow height 150 mm
    def BX(s): return DX0 + (s / DEV) * DW
    rect(ax, DX0, DY0, DW, DH, c=INK, lw=1.3)                      # channel outline
    # liners (walls 60 thick)
    rect(ax, DX0, DY0 + DH - 0.26, DW, 0.26, c=INK, lw=1.0, hatch="xx", fc="#f3ece4")
    rect(ax, DX0, DY0, DW, 0.26, c=INK, lw=1.0, hatch="xx", fc="#f3ece4")
    # injector rows: 24 ports per row, 15° pitch = 251 mm developed pitch
    for i in range(25):
        x = DX0 + i * (DW / 24)
        vline(ax, x, DY0 + 0.26, DY0 + 0.44, c=BLUE, lw=1.6, z=5)
        vline(ax, x, DY0 + DH - 0.44, DY0 + DH - 0.26, c=BLUE, lw=1.6, z=5)
    # CJ front (leaning line across the channel)
    fx = [BX(3070), BX(3900)]
    fy = [DY0 + DH - 0.26, DY0 + 0.26]
    line(ax, fx[0], fy[0], fx[1], fy[1], c="#e8a33d", lw=3.0, z=6)
    line(ax, fx[0] + 0.12, fy[0], fx[1] + 0.12, fy[1], c="#c98a2b", lw=1.6, ls=(0, (4, 2)), z=6)
    # zones: fresh charge ≈ half circumference, reaction ≈ quarter, products ≈ quarter
    ax.add_patch(Polygon([[BX(0), DY0 + 0.26], [BX(3070), DY0 + 0.26], [BX(3070), DY0 + DH - 0.26],
                          [BX(0), DY0 + DH - 0.26]], closed=True, fc=BLUE, alpha=0.10, zorder=2))
    ax.add_patch(Polygon([[BX(3070), DY0 + 0.26], [BX(4520), DY0 + 0.26], [BX(4520), DY0 + DH - 0.26],
                          [BX(3070), DY0 + DH - 0.26]], closed=True, fc="#e8a33d", alpha=0.12, zorder=2))
    ax.add_patch(Polygon([[BX(4520), DY0 + 0.26], [BX(6028), DY0 + 0.26], [BX(6028), DY0 + DH - 0.26],
                          [BX(4520), DY0 + DH - 0.26]], closed=True, fc="#8a8f98", alpha=0.12, zorder=2))
    text(ax, BX(1530), DY0 + DH / 2, "FRESH CHARGE\n(INDUCTION ZONE)", size=7.0, ha="center", c=BLUE)
    text(ax, BX(3795), DY0 + DH / 2, "REACTION ZONE\n(CONSTANT-VOLUME)", size=7.0, ha="center", c="#b4690e")
    text(ax, BX(5274), DY0 + DH / 2, "PRODUCTS", size=7.0, ha="center", c="#5a5f6a")
    # dimension rows
    dim_h(ax, DX0, DX0 + DW, DY0 - 0.55, "6028 (DEVELOPED LENGTH = π × ⌀1,920, ONE WAVE)")
    dim_h(ax, BX(0), BX(3070), DY0 - 1.10, "≈3,070 (FRESH CHARGE, HALF CIRCUMFERENCE)")
    dim_h(ax, DX0, DX0 + DW / 24, DY0 - 1.65, "251 (INJECTOR PITCH, 24 PORTS PER ROW)", size=6.8)
    dim_v(ax, DY0, DY0 + DH, DX0 - 0.55, "150 (CHANNEL HEIGHT)")
    dim_v(ax, DY0 + 0.26, DY0 + DH - 0.26, DX0 + DW + 0.55, "150 FLOW", side="right")
    # velocity arrows
    for xx in (BX(900), BX(3900), BX(5400)):
        arrow(ax, xx - 0.5, DY0 + DH / 2, xx + 0.3, DY0 + DH / 2, c=BLUE, lw=1.0, ms=6)
    text(ax, BX(900) - 0.15, DY0 + DH / 2 + 0.22, "FLOW →", size=6.4, c=BLUE, ha="center")
    # wave propagation arrow along the unrolled circumferential direction
    arrow(ax, BX(2500), DY0 + 1.05, BX(3100), DY0 + 1.05, c="#e8a33d", lw=1.8, ms=8)
    text(ax, BX(2800), DY0 + 1.28, "WAVE (CJ) — CIRCUMFERENTIAL PROPAGATION", size=6.6,
         c="#b4690e", ha="center")
    text(ax, DX0, DY0 + DH + 1.05, "DETAIL B — DEVELOPED (UNROLLED) ANNULAR CHANNEL AT MEAN ⌀1,920 — "
         "SCALE: NTS — WAVE SPEED SHOWN SLOWED", size=8.5, weight="bold")
    text(ax, DX0 + DW + 0.7, DY0 + DH + 0.72,
         "MODULE 4 SEE SHEET 2\nNEXT: SECTION C-C", size=6.6)

    # ---------------- SECTION C-C through the channel (cross-section)
    CCx, CCy = 6.2, 4.35
    cw, chh = 3.4, 1.55
    rect(ax, CCx, CCy, cw, chh, c=INK, lw=1.4)                      # outer channel band
    rect(ax, CCx, CCy, cw, 0.24, c=INK, lw=1.0, hatch="xx", fc="#f3ece4")
    rect(ax, CCx, CCy + chh - 0.24, cw, 0.24, c=INK, lw=1.0, hatch="xx", fc="#f3ece4")
    # wave front through the section
    line(ax, CCx + 0.9, CCy + 0.24, CCx + 1.35, CCy + chh - 0.24, c="#e8a33d", lw=2.6, z=6)
    # injector ports visible on both walls
    for xx in (CCx + 0.55, CCx + 1.7, CCx + 2.6):
        rect(ax, xx, CCy + 0.02, 0.16, 0.22, c=BLUE, lw=1.4)
        rect(ax, xx, CCy + chh - 0.24, 0.16, 0.22, c=BLUE, lw=1.4)
    centerline(ax, CCx - 0.4, CCy + chh / 2, CCx + cw + 0.4, CCy + chh / 2)
    centerline(ax, CCx + 1.9, CCy - 0.35, CCx + 1.9, CCy + chh + 0.35)
    dim_v(ax, CCy + 0.24, CCy + chh - 0.24, CCx - 0.75, "150 (FLOW HEIGHT)")
    dim_h(ax, CCx, CCx + cw, CCy - 0.75, "CHANNEL SECTION (SHEET UNITS NTS)")
    text(ax, CCx, CCy + chh + 0.95, "SECTION C-C — CHANNEL WALLS SiC/SiC CMC (PROJECTED)",
         size=7.0, ha="left")
    text(ax, CCx + cw + 0.55, CCy + chh - 0.1, "⌀6 INJECTOR PORT (48 OFF)\nΔ2", size=6.6)

    # ---------------- DETAIL D: injector port
    DX, DY = 11.6, 2.9
    rect(ax, DX, DY, 2.2, 1.5, c=INK, lw=1.2, hatch="xx", fc="#f3ece4")
    ax.add_patch(Circle((DX + 1.1, DY + 0.75), 0.30, fc="white", ec=INK, lw=1.3, zorder=5))
    ax.add_patch(Circle((DX + 1.1, DY + 0.75), 0.22, fc=BLUE, ec=BLUE, lw=1.0, zorder=5))
    # injector feed
    rect(ax, DX + 0.95, DY - 0.35, 0.30, 0.35, c=INK, lw=1.0, fc="#e7ebf0")
    dim_h(ax, DX + 0.80, DX + 1.40, DY + 1.75, "⌀6.0")
    text(ax, DX, DY + 2.15, "DETAIL D — INJECTOR PORT (NOMINAL, PROJECTED) — SCALE: NTS",
         size=7.4, weight="bold")
    text(ax, DX, DY - 0.62, "FUEL/AIR PREMIX THROUGH WALL; BACK-FLOW PROTECTED BY Δ2 PITCH RULE",
         size=6.6)

    # ---------------- sheet-2 notes
    NBX = 1.15
    text(ax, NBX, 6.55, "COMBUSTOR MODULE NOTES", size=9, weight="bold")
    n2 = [
     "C1. CHANNEL IS AN ANNULUS, UNROLLED HERE AT MEAN DIAMETER ⌀1,920. DEVELOPED LENGTH IS THE",
     "     MEAN CIRCUMFERENCE PER WAVE: π × 1,920 = 6,028 mm FOR ONE DOMINANT WAVE. CHANNEL AXIAL",
     "     LENGTH 1,060 AND CHANNEL FLOW HEIGHT 150 ARE SEPARATE DIMENSIONS (SEE SHEET 1, SEC A-A).",
     "C2. INJECTORS: TWO AXIALLY STAGGERED ROWS, 24 PORTS EACH, 15° CIRCUMFERENTIAL PITCH = 251 mm",
     "     ON THE DEVELOPMENT. ⌀6 PORTS ARE A PLACEHOLDER FOR MIXING TRADE, NOT A SIZED MANIFOLD.",
     "C3. WAVE FRONT DRAWN AS A SINGLE-DOMINANT-WAVE CJ CROSSING THE CHANNEL; REAL WAVE STRUCTURE,",
     "     INJECTION INTERACTION AND PRE-DETONATION TUBES ARE OUT OF SCOPE OF THIS CONCEPT PACKAGE.",
     "C4. ALL COMBUSTOR ENTRIES ARE (P). THE DETONATION MECHANISM IS PRIOR ART (1950s–PRESENT);",
     "     TURBINE-INTEGRATED DETONATION COMBUSTORS HAVE RUN ONLY AT SUBSCALE/SECOND DURATIONS",
     "     (E.G., NASA RDRE, 2023; KIT-ITES TURBINE RUN 60 s, 2025). NO CYCLIC OR FATIGUE DATA",
     "     UNDERLIES ANY DIMENSION OF THIS SHEET.",
     "C5. NOTHING ON EITHER SHEET CONSTITUTES A SAFETY CASE OR A MANUFACTURE RELEASE.",
    ]
    yy = 6.25
    for n in n2:
        text(ax, NBX, yy, n, size=6.6, va="top"); yy -= 0.215

    title_block(ax, 2, "DETONATION-PRESSURE-GAIN CORE — COMBUSTOR DETAIL")
    fig.savefig("engine_concept_engineering_sheet2.png", dpi=150, facecolor="white")
    fig.savefig("engine_concept_engineering_sheet2.pdf", facecolor="white")
    fig.savefig("engine_concept_engineering_sheet2.svg", facecolor="white")
    plt.close(fig)
    print("sheet 2 saved")

if __name__ == "__main__":
    sheet1()
    sheet2()
    print("done")