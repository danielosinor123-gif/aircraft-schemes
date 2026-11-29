"""Apple-style product blueprint (concept): detonation-pressure-gain core turbofan.

Design intent: a single dominant exploded 3D cutaway with individual parts
floating in generous whitespace, thin leader-line callouts on alternating
sides, only the few dimensions that matter, white background, light ink.
Deliberately NOT a dense dimensioned sheet — Apple accessory drawings show
the product, not a ruler.

Everything here is a CONCEPTUAL research artifact.  Status flags (P)/(D)/(A)
trace to the study; nothing is a manufacture release.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

INK      = "#171a21"   # near-black ink (Apple dark)
PAPER    = "#ffffff"
GRAY     = "#8a94a6"   # secondary lines / dims
MUTED    = "#b7c1d0"
STEEL    = "#c7cfd8"   # casing / titanium
LINER    = "#eef2f6"   # SiC/SiC CMC liner
BLADE    = "#a9bccf"   # fan/compressor blade
HOT      = "#ff9f43"   # hot section / detonation
FRESH    = "#8fd0ff"   # cold air / fresh charge
TEXT     = "#171a21"
GREEN    = "#10b981"

FIG_W, FIG_H, DPI = 18.0, 11.0, 150
OUT = "engine_apple_blueprint.png"


def new_fig():
    fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=DPI, facecolor=PAPER)
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0, FIG_W); ax.set_ylim(0, FIG_H)
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), FIG_W, FIG_H, fc=PAPER, ec="none", zorder=0))
    return fig, ax


def annular(ax, x, r_in, r_out, color=STEEL, fc=LINER, lw=1.3, z=5):
    """half annulus at axial station x (right side visible cutaway)."""
    ph = np.linspace(-np.pi / 2, np.pi / 2, 64)
    xo = x + r_out * np.cos(ph); yo = FIG_H / 2 + r_out * np.sin(ph)
    xi = x + r_in  * np.cos(ph); yi = FIG_H / 2 + r_in  * np.sin(ph)
    ax.plot(np.concatenate([xo, xi[::-1]]),
            np.concatenate([yo, yi[::-1]]), color=color, lw=lw, zorder=z)
    ax.fill(np.concatenate([xo, xi[::-1]]),
            np.concatenate([yo, yi[::-1]]), fc=fc, ec="none", zorder=z - 0.5,
            alpha=0.95)


def blades(ax, x, r_in, r_out, n=6, color=BLADE, lw=1.4, z=6, skew=0.5):
    for a in np.linspace(-0.85, 0.85, n):
        ax.plot([x, x + 0.22],
                [FIG_H / 2 + r_in * np.cos(a),
                 FIG_H / 2 + r_out * np.cos(a + skew)],
                color=color, lw=lw, zorder=z)
        ax.plot([x, x + 0.22],
                [FIG_H / 2 - r_in * np.cos(a),
                 FIG_H / 2 - r_out * np.cos(a + skew)],
                color=color, lw=lw, zorder=z)


def label_callout(ax, anchor, x_text, y_text, text, badge, side="left",
                  size=8.2, z=9):
    """thin short leader from anchor to a clean callout block placed near it."""
    if side == "left":
        tx = x_text
        ax.plot([anchor[0], tx], [anchor[1], y_text],
                color=GRAY, lw=0.7, zorder=z - 1, solid_capstyle="round")
        ax.text(tx - 0.12, y_text, text, fontsize=size, color=TEXT,
                ha="right", va="center", zorder=z + 1, family="DejaVu Sans")
    else:
        tx = x_text
        ax.plot([anchor[0], tx], [anchor[1], y_text],
                color=GRAY, lw=0.7, zorder=z - 1, solid_capstyle="round")
        ax.text(tx + 0.12, y_text, text, fontsize=size, color=TEXT,
                ha="left", va="center", zorder=z + 1, family="DejaVu Sans")
    ax.add_patch(Circle((tx, y_text), 0.14, fc=INK, ec="none", zorder=z))
    ax.text(tx, y_text, str(badge), color="white", fontsize=7.4,
            ha="center", va="center", zorder=z + 2, weight="bold",
            family="DejaVu Sans")


def dim_h(ax, x0, x1, y, text, size=7.6, color=GRAY, offset=0.35):
    ax.plot([x0, x1], [y, y], color=color, lw=0.8, zorder=4,
            solid_capstyle="round")
    ax.plot([x0, x0], [y - 0.08, y + 0.08], color=color, lw=0.8, zorder=4)
    ax.plot([x1, x1], [y - 0.08, y + 0.08], color=color, lw=0.8, zorder=4)
    ax.text((x0 + x1) / 2, y + offset, text, fontsize=size, color=color,
            ha="center", va="bottom", zorder=5, family="DejaVu Sans")


def dim_v(ax, y0, y1, x, text, size=7.6, color=GRAY, side="right",
          offset=0.25):
    ax.plot([x, x], [y0, y1], color=color, lw=0.8, zorder=4,
            solid_capstyle="round")
    ax.plot([x - 0.08, x + 0.08], [y0, y0], color=color, lw=0.8, zorder=4)
    ax.plot([x - 0.08, x + 0.08], [y1, y1], color=color, lw=0.8, zorder=4)
    xa = x + offset if side == "right" else x - offset
    ha = "left" if side == "right" else "right"
    ax.text(xa, (y0 + y1) / 2, text, fontsize=size, color=color, ha=ha,
            va="center", rotation=90, zorder=5, family="DejaVu Sans")


def draw():
    fig, ax = new_fig()
    cx = FIG_W / 2
    cy = FIG_H / 2

    X = lambda s: 1.10 + s / 5600.0 * 11.6      # axial map
    R = lambda d: d / 3910.0 * 1.75             # radius map

    # datum axis (thin, muted)
    ax.plot([0.55, FIG_W - 0.55], [cy, cy], color=MUTED, lw=0.5,
            zorder=1, ls=(0, (3, 4)))
    ax.text(0.62, cy + 0.26, "ENGINE DATUM AXIS", fontsize=6.2, color=MUTED,
            ha="left", va="bottom")

    # ---------------------------------------------------------------- parts
    # Each part drawn as a half-annulus at its axial station, vertically
    # offset so parts read as separated individuals (exploded). Alternating
    # callout sides keep leaders from colliding.

    # 1 intake + nose bullet (leftmost)
    x1 = X(450)
    t = np.linspace(0, 1, 44)
    rr = R(160) + (R(520) - R(160)) * t ** 0.7
    ax.plot(X(0) + t * 0.9 * (X(900) - X(0)), cy + rr, color=INK, lw=1.3,
            zorder=5)
    ax.plot(X(0) + t * 0.9 * (X(900) - X(0)), cy - rr, color=INK, lw=1.3,
            zorder=5)
    ax.fill_between(X(0) + t * 0.9 * (X(900) - X(0)), cy - rr, cy + rr,
                    fc="#f4f7fa", ec=INK, lw=1.1, zorder=4, alpha=0.95)
    label_callout(ax, (x1, cy), x1 - 2.6, cy + 3.55,
                  "1  INTAKE + NOSE BULLET\nTi-6Al-4V skin · ram capture",
                  1, side="left", size=8.0)

    # 2 fan (offset up)
    x2 = X(1000)
    annular(ax, x2, R(520), R(1955), color=STEEL, fc="#f4f7fa")
    blades(ax, x2, R(520), R(1500), n=6)
    label_callout(ax, (x2, cy), x2 - 2.6, cy - 1.05,
                  "2  FAN ⌀3,910\nCFRP blades · Ti blisk ·\nbypass 0.5:1", 2,
                  side="left", size=8.0)

    # 3 bypass duct (offset up)
    x3 = X(2300)
    annular(ax, x3, R(1050), R(1955), color=STEEL, fc="#f4f7fa")
    label_callout(ax, (x3, cy), x3 + 2.6, cy + 3.55,
                  "3  BYPASS DUCT ⌀2,100\ncold outer stream", 3,
                  side="right", size=8.0)

    # 4 HP compressor (offset down)
    x4 = X(1650)
    annular(ax, x4, R(260), R(640), color=INK, fc="#e7ebf0")
    blades(ax, x4, R(260), R(560), n=6)
    label_callout(ax, (x4, cy), x4 - 2.6, cy - 4.55,
                  "4  HP COMPRESSOR\nEPR 28:1 · Ti-6Al-4V /\nInco 718", 4,
                  side="left", size=8.0)

    # 5 RDE combustor (hero, offset up)
    x5 = X(2530)
    annular(ax, x5, R(660), R(720), color=INK, fc=LINER)   # inner liner
    annular(ax, x5, R(900), R(960), color=INK, fc=LINER)   # outer liner
    for a in np.linspace(-0.55, 0.55, 5):
        ax.plot([x5 - 0.14, x5],
                [cy + R(720) * np.cos(a), cy + R(800) * np.cos(a)],
                color=FRESH, lw=1.4, zorder=7)
        ax.plot([x5 - 0.14, x5],
                [cy - R(720) * np.cos(a), cy - R(800) * np.cos(a)],
                color=FRESH, lw=1.4, zorder=7)
    front = np.linspace(0.35, 1.05, 30)
    ax.plot(x5 + 0.30 * np.cos(front), cy + R(820) * np.sin(front),
            color=HOT, lw=4.0, alpha=0.95, zorder=8)
    label_callout(ax, (x5, cy), x5 + 2.6, cy + 0.55,
                  "5  ROTATING-DETONATION\nCOMBUSTOR\nannular channel · CJ front\n"
                  "constant-volume pressure-gain ·\n2 injector rows × 24 ports ·\n"
                  "SiC/SiC CMC liner (projected)", 5, side="right", size=8.0)

    # 6 HP turbine (offset down)
    x6 = X(3440)
    annular(ax, x6, R(620), R(940), color=HOT, fc="#fff0e0")
    blades(ax, x6, R(620), R(840), n=6, color="#c96a3a", skew=0.5)
    label_callout(ax, (x6, cy), x6 - 2.6, cy - 7.55,
                  "6  HP TURBINE (COOLED)\nsingle-crystal + TBC ·\nTIT 2,200 K",
                  6, side="left", size=8.0)

    # 7 nozzle (rightmost)
    x7 = X(4650)
    annular(ax, x7, R(300), R(620), color=STEEL, fc="#f4f7fa")
    n = np.linspace(0, 1, 34)
    rn = R(620) + (R(1240) - R(620)) * n ** 1.1
    ax.plot(X(4650) + n * (X(5050) - X(4650)), cy + rn, color=INK, lw=1.3,
            zorder=5)
    ax.plot(X(4650) + n * (X(5050) - X(4650)), cy - rn, color=INK, lw=1.3,
            zorder=5)
    label_callout(ax, (x7, cy), x7 + 2.6, cy - 4.0,
                  "7  CD NOZZLE · EXIT ⌀620\nInco 718 + film cooling →\nthrust",
                  7, side="right", size=8.0)

    # thrust arrow (clean, single)
    ax.annotate("", xy=(FIG_W - 0.72, cy), xytext=(X(5050) + 0.55, cy),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2.6,
                                mutation_scale=22, shrinkA=0, shrinkB=0),
                zorder=9)
    ax.text(FIG_W - 0.52, cy + 0.34, "NET THRUST", fontsize=10,
            color=GREEN, ha="left", va="bottom", weight="bold", zorder=9)

    # ---------------------------------------------------------------- key dims only
    dim_h(ax, X(0), X(5600), cy - 3.95, "5,600  OVERALL LENGTH", offset=0.30)
    dim_v(ax, cy - R(1955), cy + R(1955), X(0) - 0.62, "⌀3,910  CAPTURE",
          side="left", offset=0.22)
    dim_v(ax, cy - R(620), cy + R(620), X(5050) + 0.62, "⌀620  NOZZLE EXIT",
          side="right", offset=0.22)
    dim_h(ax, X(1950), X(3060), cy + 3.95, "1,060  RDE CHANNEL", offset=0.30)

    # ---------------------------------------------------------------- identity
    ax.text(0.62, FIG_H - 0.62, "DETONATION-PRESSURE-GAIN CORE",
            fontsize=20, color=INK, ha="left", va="bottom", weight="bold",
            family="DejaVu Sans")
    ax.text(0.62, FIG_H - 1.08, "Max-thrust low-bypass augmented turbofan — concept blueprint",
            fontsize=11, color=MUTED, ha="left", va="bottom",
            family="DejaVu Sans")

    ax.text(FIG_W - 0.62, FIG_H - 0.62, "MX-T-DE-0001  ·  REV A",
            fontsize=10, color=INK, ha="right", va="bottom", weight="bold",
            family="DejaVu Sans")
    ax.text(FIG_W - 0.62, FIG_H - 1.02, "SHEET 1 OF 1  ·  NTS",
            fontsize=8.8, color=MUTED, ha="right", va="bottom",
            family="DejaVu Sans")

    # status stamp (bottom left, clean)
    ax.text(0.62, 0.62, "CONCEPTUAL RESEARCH ARTIFACT — NOT FOR MANUFACTURE · NOT FOR "
                       "FLIGHT · NO SAFETY CASE", fontsize=7.8, color=INK,
            ha="left", va="bottom", weight="bold", family="DejaVu Sans")
    ax.text(0.62, 0.30, "Rotating-detonation combustion is prior art (1950s–present).  "
                       "All performance figures are (P) projections, not demonstrated results.",
            fontsize=6.6, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")

    # minimal spec block (bottom right)
    tx = FIG_W - 0.62
    ty = 2.62
    ax.text(tx, ty, "PRINCIPAL SPECIFICATIONS", fontsize=8.2, color=INK,
            ha="right", va="bottom", weight="bold", family="DejaVu Sans")
    specs = [
        ("Static net thrust (S.L.)", "2.4–3.0 MN", "(P/A)"),
        ("Thrust / capture area", "≈205 kN/m²", "(D)"),
        ("Propulsion dry mass", "≤60 t (≈37 t)", "(A)"),
        ("Turbine inlet temp.", "2,200 K", "(D)"),
        ("RDE exit total temp.", "≈2,600 K", "(P)"),
        ("Engine pressure ratio", "28:1", "(D)"),
        ("Bypass ratio", "0.5:1", "(P)"),
        ("Wave frequency (1 wave)", "≈120 Hz", "(P)"),
        ("Pressure-gain benefit", "15–25% vs deflag.", "(A)"),
    ]
    yy = ty - 0.42
    for k, v, s in specs:
        ax.text(tx - 0.02, yy, k, fontsize=6.6, color=MUTED, ha="right",
                va="bottom", family="DejaVu Sans")
        ax.text(tx - 0.02, yy - 0.24, v, fontsize=7.2, color=INK,
                ha="right", va="bottom", weight="bold", family="DejaVu Sans")
        ax.text(tx - 0.02, yy - 0.50, s, fontsize=5.6, color=GRAY, ha="right",
                va="bottom", family="DejaVu Sans")
        yy -= 1.02

    fig.savefig(OUT, dpi=DPI, facecolor=PAPER, bbox_inches="tight",
                pad_inches=0.35)
    plt.close(fig)
    print("saved", OUT)


if __name__ == "__main__":
    draw()
