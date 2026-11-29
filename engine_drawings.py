"""Conceptual design package drawings: MX-T-DE-0001 detonation-pressure-gain core.
Generates labeled technical diagrams as PNG/SVG. All dimensions are preliminary
targets/estimates, not fabrication data. Status: conceptual, not for manufacture.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge, Polygon, FancyArrowPatch, Rectangle

INK      = "#171a21"
PAPER    = "#ffffff"
GRAY     = "#8a94a6"
MUTED    = "#b7c1d0"
STEEL    = "#c7cfd8"
LINER    = "#eef2f6"
BLADE    = "#a9bccf"
HOT      = "#ff9f43"
FRESH    = "#8fd0ff"
TEXT     = "#171a21"
GREEN    = "#10b981"
ORANGE   = "#e67e22"

DPI = 150

def new_page(title, subtitle, dwg, rev="A", status="CONCEPTUAL — NOT FOR MANUFACTURE"):
    fig = plt.figure(figsize=(11.0, 8.5), dpi=DPI, facecolor=PAPER)
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0, 11); ax.set_ylim(0, 8.5)
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 11, 8.5, fc=PAPER, ec="none", zorder=0))
    # border
    ax.add_patch(Rectangle((0.4, 0.4), 10.2, 7.7, fc="none", ec=INK, lw=1.2, zorder=1))
    ax.text(0.6, 7.95, title, fontsize=13, color=INK, ha="left", va="top", weight="bold", family="DejaVu Sans")
    ax.text(0.6, 7.62, subtitle, fontsize=8.5, color=MUTED, ha="left", va="top", family="DejaVu Sans")
    ax.text(10.4, 7.95, dwg, fontsize=9, color=INK, ha="right", va="top", weight="bold", family="DejaVu Sans")
    ax.text(10.4, 7.62, f"REV {rev}", fontsize=8.5, color=MUTED, ha="right", va="top", family="DejaVu Sans")
    ax.text(0.6, 0.55, status, fontsize=7.5, color=INK, ha="left", va="bottom", weight="bold", family="DejaVu Sans")
    ax.text(0.6, 0.32, "All dimensions mm unless noted. [F]=fixed [T]=target [E]=estimate [PLA]=placeholder [P]=projection [D]=derived [A]=analogy",
            fontsize=6.5, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    return fig, ax

def leader(ax, p1, p2, color=GRAY, lw=0.7, z=4):
    ax.annotate("", xy=p2, xytext=p1,
                arrowprops=dict(arrowstyle="-", color=color, lw=lw, shrinkA=0, shrinkB=0), zorder=z)

def badge(ax, x, y, num, color=INK, z=6, size=7.5):
    ax.add_patch(Circle((x, y), 0.16, fc=color, ec="none", zorder=z))
    ax.text(x, y, str(num), color="white", fontsize=size, ha="center", va="center",
            zorder=z+1, weight="bold", family="DejaVu Sans")

def callout(ax, anchor, tx, ty, text, side="left", size=7.2, badge_num=None, z=8):
    if side == "left":
        leader(ax, anchor, (tx, ty))
        ax.text(tx - 0.12, ty, text, fontsize=size, color=TEXT, ha="right", va="center",
                zorder=z+1, family="DejaVu Sans")
    else:
        leader(ax, anchor, (tx, ty))
        ax.text(tx + 0.12, ty, text, fontsize=size, color=TEXT, ha="left", va="center",
                zorder=z+1, family="DejaVu Sans")
    if badge_num is not None:
        badge(ax, tx, ty, badge_num, z=z+2)

def save(fig, name):
    fig.savefig(name, dpi=DPI, facecolor=PAPER, bbox_inches="tight", pad_inches=0.30)
    plt.close(fig)
    print("saved", name)

# ============================================================ PRT-100: Intake
def prt_100():
    fig, ax = new_page("PRT-100 — INTAKE + NOSE BULLET", "ENG-100 · Intake and flow-conditioning assembly",
                       "PRT-100 · REV A")
    cy = 4.25
    # intake outer contour
    t = np.linspace(0, 1, 60)
    x = t * 2.6
    r = 0.35 + (1.95 - 0.35) * t ** 0.7
    ax.plot(x, cy + r, color=INK, lw=1.4, zorder=5)
    ax.plot(x, cy - r, color=INK, lw=1.4, zorder=5)
    ax.fill_between(x, cy - r, cy + r, fc="#f4f7fa", ec=INK, lw=1.1, zorder=4, alpha=0.95)
    # capture lip
    ax.plot([0, 0], [cy - 1.95, cy + 1.95], color=INK, lw=1.8, zorder=6)
    # nose bullet tip
    ax.plot([0, 0.35], [cy, cy + 0.35], color=INK, lw=1.4, zorder=5)
    ax.plot([0, 0.35], [cy, cy - 0.35], color=INK, lw=1.4, zorder=5)
    # flow arrow
    ax.annotate("", xy=(2.55, cy), xytext=(0.05, cy),
                arrowprops=dict(arrowstyle="-|>", color=FRESH, lw=2.0, mutation_scale=16), zorder=7)
    # dimensions
    ax.plot([0, 0], [cy - 1.95, cy + 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.plot([-0.25, -0.25], [cy - 1.95, cy + 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.plot([0, -0.25], [cy - 1.95, cy - 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.plot([0, -0.25], [cy + 1.95, cy + 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.text(-0.55, cy, "⌀3,910 [F]", fontsize=8, color=GRAY, ha="right", va="center", rotation=90, family="DejaVu Sans")
    ax.plot([2.6, 2.6], [cy - 0.35, cy + 0.35], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.85, 2.85], [cy - 0.35, cy + 0.35], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.6, 2.85], [cy - 0.35, cy - 0.35], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.6, 2.85], [cy + 0.35, cy + 0.35], color=GRAY, lw=0.8, zorder=4)
    ax.text(2.95, cy, "⌀700 [E]", fontsize=8, color=GRAY, ha="left", va="center", family="DejaVu Sans")
    # callouts
    callout(ax, (0.6, cy + 1.0), 3.6, 6.2,
            "① INTAKE LIP — capture face ⌀3,910 [F]\nTi-6Al-4V skin · ram capture · no precooler",
            side="right", badge_num=1)
    callout(ax, (1.3, cy), 3.6, 4.25,
            "② NOSE BULLET — Ti-6Al-4V\nLength ≈900 mm [E] · tip ⌀700 [E] · max ⌀520 [E]",
            side="right", badge_num=2)
    callout(ax, (2.55, cy), 3.6, 2.3,
            "③ AIR FLOW — static sea level to Mach 2.5\nRam pressure rise at M2.5 TBD [PLA]",
            side="right", badge_num=3)
    ax.text(0.6, 0.9, "SENSORS (locations TBD [PLA]): TAT probe, inlet total pressure",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "PRT-100_intake.png")
    fig.savefig("PRT-100_intake.svg", facecolor=PAPER)

# ============================================================ PRT-200: Fan / bypass
def prt_200():
    fig, ax = new_page("PRT-200 — FAN / LP SPOOL + BYPASS DUCT", "ENG-200 · Low-bypass fan assembly",
                       "PRT-200 · REV A")
    cy = 4.25
    # fan disk
    Rf = 1.95
    ax.add_patch(Circle((2.2, cy), Rf, fc="#f4f7fa", ec=INK, lw=1.4, zorder=4))
    ax.plot([2.2, 2.2], [cy - Rf, cy + Rf], color=INK, lw=0.9, zorder=5, ls=(0,(2,2)))
    ax.plot([2.2 - Rf, 2.2 + Rf], [cy, cy], color=INK, lw=0.9, zorder=5, ls=(0,(2,2)))
    # blades
    for a in np.linspace(-0.85, 0.85, 6):
        ax.plot([2.2, 2.2 + 0.45], [cy + 0.55*np.cos(a), cy + 1.75*np.cos(a+0.5)],
                color=BLADE, lw=1.5, zorder=6)
        ax.plot([2.2, 2.2 + 0.45], [cy - 0.55*np.cos(a), cy - 1.75*np.cos(a+0.5)],
                color=BLADE, lw=1.5, zorder=6)
    # hub
    ax.add_patch(Circle((2.2, cy), 0.55, fc="white", ec=INK, lw=1.2, zorder=6))
    # bypass duct shell
    ax.add_patch(Circle((5.6, cy), 1.95, fc="#f4f7fa", ec=INK, lw=1.1, zorder=3, alpha=0.6))
    ax.add_patch(Circle((5.6, cy), 1.32, fc="white", ec=INK, lw=1.1, zorder=3, alpha=0.9))
    # flow arrows bypass
    ax.annotate("", xy=(5.6, cy + 1.65), xytext=(5.6, cy + 1.65),
                arrowprops=dict(arrowstyle="-|>", color=FRESH, lw=1.6, mutation_scale=14), zorder=7)
    ax.annotate("", xy=(6.9, cy), xytext=(6.3, cy),
                arrowprops=dict(arrowstyle="-|>", color=FRESH, lw=1.6, mutation_scale=14), zorder=7)
    # dimensions
    ax.plot([2.2, 2.2], [cy - 1.95, cy + 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.0, 2.0], [cy - 1.95, cy + 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.2, 2.0], [cy - 1.95, cy - 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.2, 2.0], [cy + 1.95, cy + 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.text(1.75, cy, "⌀3,910 [F]", fontsize=8, color=GRAY, ha="right", va="center", rotation=90, family="DejaVu Sans")
    ax.plot([5.6, 5.6], [cy - 1.32, cy + 1.32], color=GRAY, lw=0.8, zorder=4)
    ax.plot([5.4, 5.4], [cy - 1.32, cy + 1.32], color=GRAY, lw=0.8, zorder=4)
    ax.plot([5.6, 5.4], [cy - 1.32, cy - 1.32], color=GRAY, lw=0.8, zorder=4)
    ax.plot([5.6, 5.4], [cy + 1.32, cy + 1.32], color=GRAY, lw=0.8, zorder=4)
    ax.text(5.15, cy, "⌀1,320 hub [E]", fontsize=7, color=GRAY, ha="right", va="center", rotation=90, family="DejaVu Sans")
    # callouts
    callout(ax, (2.2, cy), -2.4, 5.9,
            "① FAN ⌀3,910 [F] · 16 CFRP blades [E] · Ti blisk [M]\nBypass ratio 0.5:1 [T] · drives LP spool",
            side="left", badge_num=1)
    callout(ax, (5.6, cy), 7.6, 5.9,
            "② BYPASS DUCT ⌀2,100 outer [F] · cold stream\nFlow to augmentor / mixing section",
            side="right", badge_num=2)
    callout(ax, (2.2, cy - 1.32), -2.4, 2.6,
            "③ LP SHAFT — drives fan from LP turbine ENG-500\nSpeed and bearing arrangement TBD [PLA]",
            side="left", badge_num=3)
    ax.text(0.6, 0.9, "SENSORS (TBD [PLA]): vibration, blade tip clearance, LP spool speed",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "PRT-200_fan_bypass.png")
    fig.savefig("PRT-200_fan_bypass.svg", facecolor=PAPER)

# ============================================================ PRT-300: HP compressor
def prt_300():
    fig, ax = new_page("PRT-300 — HP COMPRESSOR", "ENG-300 · High-pressure compressor assembly",
                       "PRT-300 · REV A")
    cy = 4.25
    # compressor casing
    ax.add_patch(Circle((2.6, cy), 1.32, fc="#e7ebf0", ec=INK, lw=1.4, zorder=3))
    ax.add_patch(Circle((2.6, cy), 0.55, fc="white", ec=INK, lw=1.1, zorder=4))
    # stages (concentric rings hint)
    for rr in (0.85, 1.10):
        ax.add_patch(Circle((2.6, cy), rr, fc="none", ec=GRAY, lw=0.7, zorder=4, ls=(0,(3,2))))
    # blades
    for a in np.linspace(-0.9, 0.9, 5):
        ax.plot([2.6, 2.6 + 0.35], [cy + 0.55*np.cos(a), cy + 1.25*np.cos(a+0.45)],
                color=BLADE, lw=1.4, zorder=6)
        ax.plot([2.6, 2.6 + 0.35], [cy - 0.55*np.cos(a), cy - 1.25*np.cos(a+0.45)],
                color=BLADE, lw=1.4, zorder=6)
    # shaft
    ax.plot([2.6, 5.2], [cy, cy], color=INK, lw=1.6, ls=(0,(4,3)), zorder=5)
    # dimensions
    ax.plot([2.6, 2.6], [cy - 1.32, cy + 1.32], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.4, 2.4], [cy - 1.32, cy + 1.32], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.6, 2.4], [cy - 1.32, cy - 1.32], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.6, 2.4], [cy + 1.32, cy + 1.32], color=GRAY, lw=0.8, zorder=4)
    ax.text(2.15, cy, "⌀1,320 hub [E]", fontsize=7.5, color=GRAY, ha="right", va="center", rotation=90, family="DejaVu Sans")
    ax.plot([2.6, 2.6], [cy - 0.55, cy + 0.55], color=GRAY, lw=0.8, zorder=4)
    ax.plot([3.0, 3.0], [cy - 0.55, cy + 0.55], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.6, 3.0], [cy - 0.55, cy - 0.55], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.6, 3.0], [cy + 0.55, cy + 0.55], color=GRAY, lw=0.8, zorder=4)
    ax.text(3.15, cy, "⌀550 [E]", fontsize=7.5, color=GRAY, ha="left", va="center", rotation=90, family="DejaVu Sans")
    # callouts
    callout(ax, (2.6, cy), -2.6, 6.2,
            "① HP COMPRESSOR — 6-stage axial\nEPR 28:1 [D] · Ti-6Al-4V / Inco 718 [M]",
            side="left", badge_num=1)
    callout(ax, (2.6, cy), -2.6, 4.25,
            "② INLET — from fan core stream\n⌀1,320 hub [E] · ⌀2,100 tip [E]",
            side="left", badge_num=2)
    callout(ax, (2.6, cy), -2.6, 2.3,
            "③ EXIT — to RDE combustor ENG-400\nDischarge T, P sensors TBD [PLA]",
            side="left", badge_num=3)
    callout(ax, (5.2, cy), 7.6, 4.25,
            "④ HP SHAFT — drives compressor from HP turbine ENG-500\nBearing arrangement TBD [PLA]",
            side="right", badge_num=4)
    ax.text(0.6, 0.9, "SENSORS (TBD [PLA]): compressor discharge temperature, pressure, surge margin\n"
                      "NOTE: Stall / surge margin analysis not completed [PLA]",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "PRT-300_hp_compressor.png")
    fig.savefig("PRT-300_hp_compressor.svg", facecolor=PAPER)

# ============================================================ PRT-400: RDE combustor
def prt_400():
    fig, ax = new_page("PRT-400 — ROTATING-DETONATION COMBUSTOR", "ENG-400 · Energy-addition assembly",
                       "PRT-400 · REV A")
    cy = 4.25
    # outer casing
    ax.add_patch(Circle((3.4, cy), 1.32, fc="#f4f7fa", ec=INK, lw=1.4, zorder=3))
    # outer liner
    ax.add_patch(Circle((3.4, cy), 1.06, fc=LINER, ec=INK, lw=1.2, zorder=4))
    # channel gap (dark)
    ax.add_patch(Circle((3.4, cy), 0.86, fc="#23303f", ec="none", zorder=5, alpha=0.9))
    # inner liner
    ax.add_patch(Circle((3.4, cy), 0.72, fc=LINER, ec=INK, lw=1.2, zorder=4))
    # inner core (fresh charge / products)
    ax.add_patch(Circle((3.4, cy), 0.60, fc="#e7ebf0", ec=INK, lw=1.0, zorder=5, alpha=0.6))
    # CJ front arc
    theta = np.linspace(0.25, 1.10, 40)
    ax.plot(3.4 + 0.78*np.cos(theta), cy + 0.78*np.sin(theta), color=HOT, lw=3.5, alpha=0.95, zorder=8)
    # injector ports around annulus
    for a in np.linspace(0, 2*np.pi, 12, endpoint=False):
        x1 = 3.4 + 0.86*np.cos(a); y1 = cy + 0.86*np.sin(a)
        x2 = 3.4 + 1.06*np.cos(a); y2 = cy + 1.06*np.sin(a)
        ax.plot([x1, x2], [y1, y2], color=FRESH, lw=1.6, zorder=7)
    # flow arrows into channel
    for a in (0.4, 2.0, 3.6, 5.2):
        x0 = 3.4 + 1.14*np.cos(a); y0 = cy + 1.14*np.sin(a)
        x1 = 3.4 + 0.98*np.cos(a); y1 = cy + 0.98*np.sin(a)
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle="-|>", color=FRESH, lw=1.4, mutation_scale=12), zorder=7)
    # wave arrow
    ax.annotate("", xy=(3.4 + 0.78*np.cos(0.75), cy + 0.78*np.sin(0.75)),
                xytext=(3.4 + 0.78*np.cos(0.55), cy + 0.78*np.sin(0.55)),
                arrowprops=dict(arrowstyle="-|>", color=HOT, lw=2.0, mutation_scale=14), zorder=9)
    # dimensions
    ax.plot([3.4, 3.4], [cy - 1.06, cy + 1.06], color=GRAY, lw=0.8, zorder=4)
    ax.plot([3.6, 3.6], [cy - 1.06, cy + 1.06], color=GRAY, lw=0.8, zorder=4)
    ax.plot([3.4, 3.6], [cy - 1.06, cy - 1.06], color=GRAY, lw=0.8, zorder=4)
    ax.plot([3.4, 3.6], [cy + 1.06, cy + 1.06], color=GRAY, lw=0.8, zorder=4)
    ax.text(3.75, cy, "⌀1,920 mean [T]", fontsize=7.5, color=GRAY, ha="left", va="center", rotation=90, family="DejaVu Sans")
    ax.plot([3.4, 3.4], [cy - 0.72, cy + 0.72], color=GRAY, lw=0.8, zorder=4)
    ax.plot([3.0, 3.0], [cy - 0.72, cy + 0.72], color=GRAY, lw=0.8, zorder=4)
    ax.plot([3.4, 3.0], [cy - 0.72, cy - 0.72], color=GRAY, lw=0.8, zorder=4)
    ax.plot([3.4, 3.0], [cy + 0.72, cy + 0.72], color=GRAY, lw=0.8, zorder=4)
    ax.text(2.85, cy, "⌀1,320 inner [E]", fontsize=7.5, color=GRAY, ha="right", va="center", rotation=90, family="DejaVu Sans")
    # callouts
    callout(ax, (3.4, cy), -2.8, 6.2,
            "① RDE CHANNEL — annular, single dominant wave\n⌀1,920 mean × 150 height × 1,060 axial [T] · CJ ≈120 Hz [P]",
            side="left", badge_num=1)
    callout(ax, (3.4, cy), -2.8, 4.25,
            "② LINERS — SiC/SiC CMC [P] · inner + outer\nWall thickness TBD [PLA]",
            side="left", badge_num=2)
    callout(ax, (3.4, cy), -2.8, 2.3,
            "③ INJECTORS — 2 rows × 24 ports = 48 [T]\n⌀6 mm placeholder [PLA] · fuel + air",
            side="left", badge_num=3)
    callout(ax, (3.4, cy + 0.78), 7.6, 6.2,
            "④ CJ FRONT — rotating detonation wave\nConstant-volume pressure gain [P] · hot wake aft",
            side="right", badge_num=4)
    callout(ax, (4.6, cy + 0.9), 7.6, 4.25,
            "⑤ INTERFACES — forward: HP compressor ENG-300\nAft: HP turbine ENG-500 · Fuel: ENG-800 manifold",
            side="right", badge_num=5)
    ax.text(0.6, 0.9, "SENSORS (TBD [PLA]): pressure transducers (wave passage), flame detection\n"
                      "WARNING: No full-scale 120 s turbine-integrated RDE in public literature. All dims are targets/placeholders.",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "PRT-400_rde_combustor.png")
    fig.savefig("PRT-400_rde_combustor.svg", facecolor=PAPER)

# ============================================================ PRT-500: Turbine
def prt_500():
    fig, ax = new_page("PRT-500 — HP + LP TURBINE", "ENG-500 · Expansion / work-extraction assembly",
                       "PRT-500 · REV A")
    cy = 4.25
    # HP turbine
    ax.add_patch(Circle((2.8, cy), 1.06, fc="#fff0e0", ec=INK, lw=1.4, zorder=3, alpha=0.6))
    ax.add_patch(Circle((2.8, cy), 0.72, fc="white", ec=INK, lw=1.1, zorder=4))
    for a in np.linspace(-0.8, 0.8, 5):
        ax.plot([2.8, 2.8 + 0.30], [cy + 0.72*np.cos(a), cy + 1.0*np.cos(a+0.4)],
                color="#c96a3a", lw=1.4, zorder=6)
        ax.plot([2.8, 2.8 + 0.30], [cy - 0.72*np.cos(a), cy - 1.0*np.cos(a+0.4)],
                color="#c96a3a", lw=1.4, zorder=6)
    # LP turbine
    ax.add_patch(Circle((5.6, cy), 0.96, fc="#e7ebf0", ec=INK, lw=1.3, zorder=3))
    ax.add_patch(Circle((5.6, cy), 0.62, fc="white", ec=INK, lw=1.1, zorder=4))
    for a in np.linspace(-0.8, 0.8, 5):
        ax.plot([5.6, 5.6 + 0.28], [cy + 0.62*np.cos(a), cy + 0.9*np.cos(a+0.35)],
                color=BLADE, lw=1.3, zorder=6)
        ax.plot([5.6, 5.6 + 0.28], [cy - 0.62*np.cos(a), cy - 0.9*np.cos(a+0.35)],
                color=BLADE, lw=1.3, zorder=6)
    # shafts
    ax.plot([2.8, 4.2], [cy, cy], color=INK, lw=1.5, ls=(0,(4,3)), zorder=5)
    ax.plot([4.2, 5.6], [cy, cy], color=INK, lw=1.5, ls=(0,(4,3)), zorder=5)
    # dimensions
    ax.plot([2.8, 2.8], [cy - 0.72, cy + 0.72], color=GRAY, lw=0.8, zorder=4)
    ax.plot([3.0, 3.0], [cy - 0.72, cy + 0.72], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.8, 3.0], [cy - 0.72, cy - 0.72], color=GRAY, lw=0.8, zorder=4)
    ax.plot([2.8, 3.0], [cy + 0.72, cy + 0.72], color=GRAY, lw=0.8, zorder=4)
    ax.text(3.15, cy, "HP inlet ≈⌀1,440 [E]", fontsize=7, color=GRAY, ha="left", va="center", rotation=90, family="DejaVu Sans")
    ax.plot([5.6, 5.6], [cy - 0.62, cy + 0.62], color=GRAY, lw=0.8, zorder=4)
    ax.plot([5.4, 5.4], [cy - 0.62, cy + 0.62], color=GRAY, lw=0.8, zorder=4)
    ax.plot([5.6, 5.4], [cy - 0.62, cy - 0.62], color=GRAY, lw=0.8, zorder=4)
    ax.plot([5.6, 5.4], [cy + 0.62, cy + 0.62], color=GRAY, lw=0.8, zorder=4)
    ax.text(5.15, cy, "LP ≈⌀1,240 [E]", fontsize=7, color=GRAY, ha="right", va="center", rotation=90, family="DejaVu Sans")
    # callouts
    callout(ax, (2.8, cy), -2.8, 6.2,
            "① HP TURBINE — cooled\nSingle-crystal superalloy + TBC [M]\nTIT 2,200 K gas [D] · metal 1,350 K target [T]",
            side="left", badge_num=1)
    callout(ax, (2.8, cy), -2.8, 4.25,
            "② HP SHAFT — drives HP compressor ENG-300\nCooling bleed 22% of compressor flow [P]",
            side="left", badge_num=2)
    callout(ax, (5.6, cy), -2.8, 6.2,
            "③ LP TURBINE — drives fan / LP spool ENG-200\nTiAl / Inco 718 [E]",
            side="left", badge_num=3)
    callout(ax, (5.6, cy), 7.6, 4.25,
            "④ EXHAUST — to CD nozzle ENG-600\nUnsteady RDE inlet flow not analyzed [PLA]",
            side="right", badge_num=4)
    ax.text(0.6, 0.9, "SENSORS (TBD [PLA]): EGT, vibration, blade tip clearance\n"
                      "NOTE: Turbine aerodynamics downstream of unsteady RDE inlet not analyzed [PLA]",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "PRT-500_turbine.png")
    fig.savefig("PRT-500_turbine.svg", facecolor=PAPER)

# ============================================================ PRT-600: Nozzle
def prt_600():
    fig, ax = new_page("PRT-600 — CD NOZZLE + AUGMENTOR", "ENG-600 · Thrust-production assembly",
                       "PRT-600 · REV A")
    cy = 4.25
    # convergent section
    xc = np.linspace(0, 1.6, 40)
    rc = 1.06 - 0.44 * (xc / 1.6)
    ax.plot(xc, cy + rc, color=INK, lw=1.4, zorder=5)
    ax.plot(xc, cy - rc, color=INK, lw=1.4, zorder=5)
    # throat
    ax.plot([1.6, 1.6], [cy - 0.62, cy + 0.62], color=INK, lw=1.6, zorder=6)
    # divergent section
    xd = np.linspace(1.6, 4.2, 60)
    rd = 0.62 + 0.62 * ((xd - 1.6) / 2.6) ** 1.1
    ax.plot(xd, cy + rd, color=INK, lw=1.4, zorder=5)
    ax.plot(xd, cy - rd, color=INK, lw=1.4, zorder=5)
    # augmentor shell (faint, larger)
    ax.add_patch(Polygon([[1.6, cy - 1.32], [4.2, cy - 1.55], [4.2, cy + 1.55], [1.6, cy + 1.32]],
                         closed=True, fc="#f4f7fa", ec=GRAY, lw=0.9, zorder=3, alpha=0.5))
    # flow arrow
    ax.annotate("", xy=(4.35, cy), xytext=(0.05, cy),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2.4, mutation_scale=18), zorder=7)
    # dimensions
    ax.plot([1.6, 1.6], [cy - 0.62, cy + 0.62], color=GRAY, lw=0.8, zorder=4)
    ax.plot([1.4, 1.4], [cy - 0.62, cy + 0.62], color=GRAY, lw=0.8, zorder=4)
    ax.plot([1.6, 1.4], [cy - 0.62, cy - 0.62], color=GRAY, lw=0.8, zorder=4)
    ax.plot([1.6, 1.4], [cy + 0.62, cy + 0.62], color=GRAY, lw=0.8, zorder=4)
    ax.text(1.25, cy, "⌀620 throat [T]", fontsize=7.5, color=GRAY, ha="right", va="center", rotation=90, family="DejaVu Sans")
    ax.plot([4.2, 4.2], [cy - 1.55, cy + 1.55], color=GRAY, lw=0.8, zorder=4)
    ax.plot([4.4, 4.4], [cy - 1.55, cy + 1.55], color=GRAY, lw=0.8, zorder=4)
    ax.plot([4.2, 4.4], [cy - 1.55, cy - 1.55], color=GRAY, lw=0.8, zorder=4)
    ax.plot([4.2, 4.4], [cy + 1.55, cy + 1.55], color=GRAY, lw=0.8, zorder=4)
    ax.text(4.55, cy, "⌀3,100 exit [T]", fontsize=7.5, color=GRAY, ha="left", va="center", rotation=90, family="DejaVu Sans")
    ax.plot([0, 1.6], [cy - 1.55, cy - 1.55], color=GRAY, lw=0.8, zorder=4)
    ax.plot([0, 1.6], [cy - 1.75, cy - 1.75], color=GRAY, lw=0.8, zorder=4)
    ax.plot([0, 0], [cy - 1.55, cy - 1.75], color=GRAY, lw=0.8, zorder=4)
    ax.plot([1.6, 1.6], [cy - 1.55, cy - 1.75], color=GRAY, lw=0.8, zorder=4)
    ax.text(0.8, cy - 1.95, "Convergent ≈1,600 mm [E]", fontsize=7, color=GRAY, ha="center", va="bottom", family="DejaVu Sans")
    # callouts
    callout(ax, (1.6, cy), -2.8, 6.2,
            "① CD NOZZLE — convergent-divergent\nThroat ⌀620 [T] · exit ⌀3,100 [T] · Inco 718 + film cooling [M]",
            side="left", badge_num=1)
    callout(ax, (1.6, cy), -2.8, 4.25,
            "② THROAT — ⌀620 [T] placeholder\nRequires nozzle pressure-ratio analysis [PLA]",
            side="left", badge_num=2)
    callout(ax, (2.9, cy - 1.0), 7.6, 2.3,
            "③ AUGMENTOR — bypass mixing / afterburning\nConfiguration TBD [PLA] · film cooling airflow TBD [PLA]",
            side="right", badge_num=3)
    callout(ax, (4.2, cy), 7.6, 6.2,
            "④ EXHAUST — NET THRUST vector\nAircraft exhaust interface TBD [PLA]",
            side="right", badge_num=4)
    ax.text(0.6, 0.9, "SENSORS (TBD [PLA]): nozzle pressure ratio, exhaust temperature\n"
                      "NOTE: Nozzle area scheduling and augmentor sizing not analyzed [PLA]",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "PRT-600_nozzle.png")
    fig.savefig("PRT-600_nozzle.svg", facecolor=PAPER)

# ============================================================ PRT-700: Structural + mounts
def prt_700():
    fig, ax = new_page("PRT-700 — STRUCTURAL + MOUNTS", "ENG-700 · Load-path and mounting assembly",
                       "PRT-700 · REV A")
    cy = 4.25
    # engine casing outline (simplified)
    ax.plot([0.6, 7.4], [cy + 1.55, cy + 1.55], color=INK, lw=1.4, zorder=4)
    ax.plot([0.6, 7.4], [cy - 1.55, cy - 1.55], color=INK, lw=1.4, zorder=4)
    ax.plot([0.6, 0.6], [cy - 1.55, cy + 1.55], color=INK, lw=1.4, zorder=4)
    ax.plot([7.4, 7.4], [cy - 1.55, cy + 1.55], color=INK, lw=1.4, zorder=4)
    # forward mount boss
    ax.add_patch(Rectangle((0.6, cy - 0.35), 0.7, 0.7, fc=STEEL, ec=INK, lw=1.2, zorder=5))
    # aft mount boss
    ax.add_patch(Rectangle((6.7, cy - 0.35), 0.7, 0.7, fc=STEEL, ec=INK, lw=1.2, zorder=5))
    # thrust arrow
    ax.annotate("", xy=(7.9, cy), xytext=(7.6, cy),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2.6, mutation_scale=20), zorder=7)
    # dimensions
    ax.plot([0.6, 7.4], [cy - 1.85, cy - 1.85], color=GRAY, lw=0.8, zorder=4)
    ax.plot([0.6, 0.6], [cy - 1.55, cy - 1.85], color=GRAY, lw=0.8, zorder=4)
    ax.plot([7.4, 7.4], [cy - 1.55, cy - 1.85], color=GRAY, lw=0.8, zorder=4)
    ax.text(4.0, cy - 2.1, "Overall casing length ≈5,600 mm [T]", fontsize=7.5, color=GRAY,
            ha="center", va="bottom", family="DejaVu Sans")
    # callouts
    callout(ax, (0.95, cy), -2.8, 6.2,
            "① FORWARD MOUNT BOSS — thrust reaction\n≈2.4–3.0 MN [P] · bolt pattern TBD [PLA]",
            side="left", badge_num=1)
    callout(ax, (7.05, cy), -2.8, 4.25,
            "② AFT MOUNT BOSS — weight + thrust share\nEngine weight ≈37 t dry [A]",
            side="left", badge_num=3)
    callout(ax, (7.9, cy), 7.6, 4.25,
            "③ NET THRUST — to aircraft pylon\nDirection of thrust [P] — projection, not demonstrated",
            side="right", badge_num=4)
    ax.text(0.6, 0.9, "LOADS (PRELIMINARY): Thrust reaction, weight, vibration, gyroscopic — NOT analyzed [PLA]\n"
                      "MATERIAL: Ti-6Al-4V / steel [M] · Mount isolation / damping: TBD [PLA]\n"
                      "NOTE: Mount sizing, bolt selection, and load-path analysis not completed [PLA]",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "PRT-700_mounts.png")
    fig.savefig("PRT-700_mounts.svg", facecolor=PAPER)

# ============================================================ PRT-800: Fuel interface
def prt_800():
    fig, ax = new_page("PRT-800 — FUEL INTERFACE", "ENG-800 · Fuel and working-fluid interface assembly",
                       "PRT-800 · REV A")
    cy = 4.25
    # fuel manifold
    ax.add_patch(Rectangle((1.0, cy - 0.9), 2.4, 1.8, fc="#e7ebf0", ec=INK, lw=1.4, zorder=4))
    ax.text(2.2, cy, "FUEL\nMANIFOLD", fontsize=8, color=INK, ha="center", va="center", zorder=6)
    # inlet from aircraft
    ax.plot([-0.4, 1.0], [cy, cy], color=FRESH, lw=2.2, zorder=5)
    ax.annotate("", xy=(0.7, cy), xytext=(-0.1, cy),
                arrowprops=dict(arrowstyle="-|>", color=FRESH, lw=2.2, mutation_scale=16), zorder=6)
    # lines to injectors (4 stubs)
    for i, yoff in enumerate([0.65, 0.22, -0.22, -0.65]):
        ax.plot([3.4, 4.6], [cy + yoff, cy + yoff], color=FRESH, lw=1.4, zorder=5)
        ax.annotate("", xy=(4.75, cy + yoff), xytext=(4.55, cy + yoff),
                    arrowprops=dict(arrowstyle="-|>", color=FRESH, lw=1.4, mutation_scale=12), zorder=6)
    # callouts
    callout(ax, (1.0, cy), -2.8, 6.2,
            "① FUEL MANIFOLD — distribution to 48 RDE injector ports\n(2 rows × 24) · Jet-A-1 class fuel",
            side="left", badge_num=1)
    callout(ax, (-0.4, cy), -2.8, 4.25,
            "② AIRCRAFT FUEL SUPPLY — interface TBD [PLA]\nFlow ≈140 kg/s [A] · total ≈16.8 t for 120 s [A]",
            side="left", badge_num=2)
    callout(ax, (4.75, cy + 0.65), 7.6, 5.9,
            "③ INJECTOR LINES — to RDE ENG-400\n⌀6 mm port placeholder [PLA] · pressure TBD [PLA]",
            side="right", badge_num=3)
    callout(ax, (4.75, cy - 0.65), 7.6, 2.6,
            "④ SENSORS — fuel flow, pressure, temperature\nLocations TBD [PLA]",
            side="right", badge_num=4)
    ax.text(0.6, 0.9, "MATERIAL: Stainless steel / Inco [E] · Manifold pressure: TBD [PLA]\n"
                      "NOTE: Fuel system design, manifold sizing, and injector flow distribution not analyzed [PLA]",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "PRT-800_fuel.png")
    fig.savefig("PRT-800_fuel.svg", facecolor=PAPER)

# ============================================================ PRT-900: Controls
def prt_900():
    fig, ax = new_page("PRT-900 — CONTROLS, SENSORS, ELECTRICAL", "ENG-900 · Controls and instrumentation assembly",
                       "PRT-900 · REV A")
    cy = 4.25
    # FADEC box
    ax.add_patch(Rectangle((1.2, cy - 0.8), 2.2, 1.6, fc="#e7ebf0", ec=INK, lw=1.4, zorder=4))
    ax.text(2.3, cy, "FADEC\n(engine I/F)", fontsize=8, color=INK, ha="center", va="center", zorder=6)
    # aircraft avionics link
    ax.plot([-0.6, 1.2], [cy + 0.9, cy + 0.9], color=GRAY, lw=1.6, zorder=5)
    ax.annotate("", xy=(1.0, cy + 0.9), xytext=(-0.3, cy + 0.9),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.6, mutation_scale=14), zorder=6)
    ax.text(-0.5, cy + 1.05, "Aircraft avionics", fontsize=7.5, color=GRAY, ha="right", va="bottom", family="DejaVu Sans")
    # sensor lines
    for i, (x, y) in enumerate([(3.6, cy + 0.7), (3.6, cy), (3.6, cy - 0.7), (5.4, cy + 0.7), (5.4, cy - 0.7)]):
        ax.plot([2.2, x], [cy + 0.1, y], color=GRAY, lw=0.9, zorder=4, ls=(0,(2,2)))
        ax.add_patch(Circle((x, y), 0.11, fc=INK, ec="none", zorder=6))
    labels = ["EGT", "Vibration", "Fuel flow", "Nozzle P/R", "Wall temp"]
    for (x, y), lab in zip([(3.6, cy + 0.7), (3.6, cy), (3.6, cy - 0.7), (5.4, cy + 0.7), (5.4, cy - 0.7)], labels):
        ax.text(x + 0.15, y, lab, fontsize=7, color=INK, ha="left", va="center", family="DejaVu Sans")
    # actuator outputs
    ax.plot([2.3, 4.0], [cy - 0.9, cy - 1.3], color=GREEN, lw=1.6, zorder=5)
    ax.annotate("", xy=(4.0, cy - 1.3), xytext=(2.3, cy - 0.9),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.6, mutation_scale=14), zorder=6)
    ax.text(4.0, cy - 1.45, "Actuators\n(fuel, nozzle, igniter)", fontsize=7, color=GREEN,
            ha="center", va="bottom", family="DejaVu Sans")
    # callouts
    callout(ax, (1.2, cy), -2.8, 6.2,
            "① FADEC — engine control interface\nStart, steady-state, throttle, shutdown logic",
            side="left", badge_num=1)
    callout(ax, (-0.6, cy + 0.9), -2.8, 5.2,
            "② AIRCRAFT DATA / ELECTRICAL — interface TBD [PLA]\nPower and signal routing to engine sensors",
            side="left", badge_num=2)
    callout(ax, (5.6, cy), 7.6, 4.25,
            "③ SENSORS — EGT, vibration, fuel flow, nozzle P/R, wall temp\nRedundancy and fault detection: TBD [PLA]",
            side="right", badge_num=3)
    callout(ax, (cy - 0.8, cy - 1.3), -2.8, 2.3,
            "④ ACTUATOR OUTPUTS — fuel valve, nozzle area, igniter\nEmergency shutdown: fuel cutoff",
            side="left", badge_num=4)
    ax.text(0.6, 0.9, "CONTROL OBJECTIVES: spool-up → igniter → DDT run-up → self-sustained wave → throttle\n"
                      "NOTE: Control laws, sensor redundancy, and fault detection not designed [PLA]",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "PRT-900_controls.png")
    fig.savefig("PRT-900_controls.svg", facecolor=PAPER)

# ============================================================ ASM-001: Overall assembly
def asm_001():
    fig, ax = new_page("ASM-001 — OVERALL ASSEMBLY, SECTION A-A", "ENG-000 · Propulsion system assembly",
                       "ASM-001 · REV A")
    cy = 4.25
    # station marks along axis
    stations = [(0.6, "S1\n0 mm"), (2.0, "S2\n900 mm"), (3.3, "S3–S4\n1450–2000 mm"),
                (5.0, "S5\n3060 mm"), (6.3, "S6–S7\n3210–3620 mm"), (7.6, "S8\n4250 mm"), (8.9, "S9\n5050 mm")]
    for x, lab in stations:
        ax.plot([x, x], [cy - 1.7, cy - 1.85], color=GRAY, lw=0.6, zorder=3)
        ax.text(x, cy - 2.05, lab, fontsize=6, color=GRAY, ha="center", va="top", family="DejaVu Sans")
    # intake (station S1-S2)
    t = np.linspace(0, 1, 40)
    x = 0.6 + t * 1.4
    r = 0.35 + (1.95 - 0.35) * t ** 0.7
    ax.plot(x, cy + r, color=INK, lw=1.3, zorder=4)
    ax.plot(x, cy - r, color=INK, lw=1.3, zorder=4)
    ax.fill_between(x, cy - r, cy + r, fc="#f4f7fa", ec=INK, lw=1.0, zorder=3, alpha=0.9)
    # fan (S2)
    ax.add_patch(Circle((2.7, cy), 1.95, fc="#f4f7fa", ec=INK, lw=1.3, zorder=4))
    ax.add_patch(Circle((2.7, cy), 0.66, fc="white", ec=INK, lw=1.0, zorder=5))
    # bypass duct (around core)
    ax.add_patch(Circle((4.6, cy), 1.95, fc="#f4f7fa", ec=INK, lw=1.1, zorder=3, alpha=0.5))
    ax.add_patch(Circle((4.6, cy), 1.32, fc="white", ec=INK, lw=1.0, zorder=3, alpha=0.9))
    # compressor (S3-S4)
    ax.add_patch(Circle((4.1, cy), 1.05, fc="#e7ebf0", ec=INK, lw=1.2, zorder=4))
    ax.add_patch(Circle((4.1, cy), 0.33, fc="white", ec=INK, lw=1.0, zorder=5))
    # RDE combustor (S5)
    ax.add_patch(Circle((5.45, cy), 1.06, fc=LINER, ec=INK, lw=1.3, zorder=5))
    ax.add_patch(Circle((5.45, cy), 0.86, fc="#23303f", ec="none", zorder=6, alpha=0.9))
    ax.add_patch(Circle((5.45, cy), 0.66, fc=LINER, ec=INK, lw=1.2, zorder=5))
    # CJ front hint
    th = np.linspace(0.3, 1.0, 20)
    ax.plot(5.45 + 0.78*np.cos(th), cy + 0.78*np.sin(th), color=HOT, lw=2.5, alpha=0.9, zorder=7)
    # turbine (S6-S7)
    ax.add_patch(Circle((6.9, cy), 1.06, fc="#fff0e0", ec=INK, lw=1.2, zorder=4, alpha=0.6))
    ax.add_patch(Circle((6.9, cy), 0.72, fc="white", ec=INK, lw=1.0, zorder=5))
    # nozzle (S8-S9)
    xn = np.linspace(7.6, 9.5, 50)
    rn = 0.62 + 0.93 * ((xn - 7.6) / 1.9) ** 1.1
    ax.plot(xn, cy + rn, color=INK, lw=1.3, zorder=4)
    ax.plot(xn, cy - rn, color=INK, lw=1.3, zorder=4)
    # datum axis
    ax.plot([0.4, 9.9], [cy, cy], color=MUTED, lw=0.5, zorder=2, ls=(0,(3,4)))
    ax.text(0.5, cy + 0.25, "ENGINE DATUM AXIS", fontsize=6.5, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    # dimensions
    ax.plot([0.6, 8.9], [cy - 2.35, cy - 2.35], color=GRAY, lw=0.8, zorder=4)
    ax.plot([0.6, 0.6], [cy - 2.05, cy - 2.35], color=GRAY, lw=0.8, zorder=4)
    ax.plot([8.9, 8.9], [cy - 2.05, cy - 2.35], color=GRAY, lw=0.8, zorder=4)
    ax.text(4.75, cy - 2.6, "5,600 mm OVERALL LENGTH [T]", fontsize=8, color=GRAY, ha="center", va="bottom", family="DejaVu Sans")
    ax.plot([0.6, 0.6], [cy - 1.95, cy + 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.plot([0.4, 0.4], [cy - 1.95, cy + 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.plot([0.6, 0.4], [cy - 1.95, cy - 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.plot([0.6, 0.4], [cy + 1.95, cy + 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.text(0.25, cy, "⌀3,910 CAPTURE [F]", fontsize=8, color=GRAY, ha="right", va="center", rotation=90, family="DejaVu Sans")
    ax.plot([8.9, 8.9], [cy - 0.62, cy + 0.62], color=GRAY, lw=0.8, zorder=4)
    ax.plot([9.1, 9.1], [cy - 0.62, cy + 0.62], color=GRAY, lw=0.8, zorder=4)
    ax.plot([8.9, 9.1], [cy - 0.62, cy - 0.62], color=GRAY, lw=0.8, zorder=4)
    ax.plot([8.9, 9.1], [cy + 0.62, cy + 0.62], color=GRAY, lw=0.8, zorder=4)
    ax.text(9.25, cy, "⌀620 NOZZLE EXIT [T]", fontsize=8, color=GRAY, ha="left", va="center", rotation=90, family="DejaVu Sans")
    ax.plot([4.3, 6.6], [cy + 2.35, cy + 2.35], color=GRAY, lw=0.8, zorder=4)
    ax.plot([4.3, 4.3], [cy + 2.05, cy + 2.35], color=GRAY, lw=0.8, zorder=4)
    ax.plot([6.6, 6.6], [cy + 2.05, cy + 2.35], color=GRAY, lw=0.8, zorder=4)
    ax.text(5.45, cy + 2.6, "RDE CHANNEL 1,060 mm axial [T]", fontsize=8, color=GRAY, ha="center", va="bottom", family="DejaVu Sans")
    # thrust arrow
    ax.annotate("", xy=(10.3, cy), xytext=(9.7, cy),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=3.0, mutation_scale=24), zorder=8)
    ax.text(10.4, cy + 0.3, "NET THRUST [P]", fontsize=10, color=GREEN, ha="left", va="bottom", weight="bold", family="DejaVu Sans")
    # balloons / callouts
    callout(ax, (1.4, cy + 0.6), -2.9, 6.6, "① INTAKE + NOSE BULLET (PRT-100)", side="left", badge_num=1)
    callout(ax, (2.7, cy), -2.9, 4.9, "② FAN / LP SPOOL (PRT-200)", side="left", badge_num=2)
    callout(ax, (4.6, cy + 1.55), -2.9, 6.6, "③ BYPASS DUCT ⌀2,100 (PRT-200)", side="left", badge_num=3)
    callout(ax, (4.1, cy), -2.9, 3.2, "④ HP COMPRESSOR EPR 28:1 [D] (PRT-300)", side="left", badge_num=4)
    callout(ax, (5.45, cy), 9.6, 6.6, "⑤ RDE COMBUSTOR ⌀1,920 × 150 × 1,060 [T] (PRT-400)", side="right", badge_num=5)
    callout(ax, (6.9, cy), 9.6, 4.9, "⑥ HP + LP TURBINE TIT 2,200 K [D] (PRT-500)", side="right", badge_num=6)
    callout(ax, (8.5, cy), 9.6, 3.2, "⑦ CD NOZZLE Exit ⌀620 [T] (PRT-600)", side="right", badge_num=7)
    ax.text(0.6, 0.9, "PARTS LIST KEYED TO BALLOONS — SEE BOM-002\nVertical exaggeration ×1.55 declared on section views · All dims mm\n[F]=fixed [T]=target [E]=estimate [PLA]=placeholder [P]=projection [D]=derived [A]=analogy",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "ASM-001_assembly.png")
    fig.savefig("ASM-001_assembly.svg", facecolor=PAPER)

# ============================================================ ASM-002: Exploded assembly
def asm_002():
    fig, ax = new_page("ASM-002 — EXPLODED ASSEMBLY VIEW", "ENG-000 · Part relationships and assembly sequence",
                       "ASM-002 · REV A")
    cy = 4.25
    # exploded positions (offset from installed)
    offsets = {"intake": 0.0, "fan": 0.0, "compressor": 0.0, "rde": 0.0, "turbine": 0.0, "nozzle": 0.0}
    # draw each part separated vertically for clarity
    # ① Intake
    t = np.linspace(0, 1, 40)
    x = 1.0 + t * 1.1
    r = 0.35 + (1.95 - 0.35) * t ** 0.7
    ax.plot(x, cy + 2.4 + r, color=INK, lw=1.3, zorder=4)
    ax.plot(x, cy + 2.4 - r, color=INK, lw=1.3, zorder=4)
    ax.fill_between(x, cy + 2.4 - r, cy + 2.4 + r, fc="#f4f7fa", ec=INK, lw=1.0, zorder=3, alpha=0.9)
    callout(ax, (1.5, cy + 2.4), -3.0, 7.2, "① INTAKE + NOSE BULLET — installed first (forward module)", side="left", badge_num=1)
    # ② Fan
    ax.add_patch(Circle((3.6, cy + 1.2), 1.65, fc="#f4f7fa", ec=INK, lw=1.3, zorder=4))
    ax.add_patch(Circle((3.6, cy + 1.2), 0.66, fc="white", ec=INK, lw=1.0, zorder=5))
    callout(ax, (3.6, cy + 1.2), -3.0, 6.0, "② FAN / LP SPOOL — CFRP blades, Ti blisk", side="left", badge_num=2)
    # ③ Compressor
    ax.add_patch(Circle((5.7, cy + 0.0), 0.95, fc="#e7ebf0", ec=INK, lw=1.2, zorder=4))
    ax.add_patch(Circle((5.7, cy + 0.0), 0.33, fc="white", ec=INK, lw=1.0, zorder=5))
    callout(ax, (5.7, cy + 0.0), -3.0, 4.8, "④ HP COMPRESSOR — EPR 28:1 [D]", side="left", badge_num=4)
    # ③ bypass duct (shown around compressor)
    ax.add_patch(Circle((5.7, cy + 0.0), 1.65, fc="#f4f7fa", ec=INK, lw=1.0, zorder=3, alpha=0.4))
    callout(ax, (5.7, cy + 0.0), 9.4, 6.0, "③ BYPASS DUCT — cold stream, 0.5:1 BPR [T]", side="right", badge_num=3)
    # ⑤ RDE combustor
    ax.add_patch(Circle((7.8, cy - 1.2), 0.96, fc=LINER, ec=INK, lw=1.2, zorder=5))
    ax.add_patch(Circle((7.8, cy - 1.2), 0.78, fc="#23303f", ec="none", zorder=6, alpha=0.9))
    ax.add_patch(Circle((7.8, cy - 1.2), 0.56, fc=LINER, ec=INK, lw=1.2, zorder=5))
    callout(ax, (7.8, cy - 1.2), 9.4, 3.6, "⑤ RDE COMBUSTOR — SiC/SiC CMC liner [P] · CJ wave [P]", side="right", badge_num=5)
    # ⑥ Turbine
    ax.add_patch(Circle((7.8, cy - 2.6), 0.96, fc="#fff0e0", ec=INK, lw=1.2, zorder=4, alpha=0.6))
    ax.add_patch(Circle((7.8, cy - 2.6), 0.62, fc="white", ec=INK, lw=1.0, zorder=5))
    callout(ax, (7.8, cy - 2.6), 9.4, 2.4, "⑥ HP + LP TURBINE — cooled [M]", side="right", badge_num=6)
    # ⑦ Nozzle
    xn = np.linspace(9.9, 10.9, 40)
    rn = 0.62 + 0.55 * ((xn - 9.9) / 1.0) ** 1.1
    ax.plot(xn, cy - 2.4 + rn, color=INK, lw=1.3, zorder=4)
    ax.plot(xn, cy - 2.4 - rn, color=INK, lw=1.3, zorder=4)
    callout(ax, (10.4, cy - 2.4), 9.4, 1.2, "⑦ CD NOZZLE — installed last (aft)", side="right", badge_num=7)
    # assembly sequence arrows (dashed, showing order)
    for i, (x1, y1, x2, y2) in enumerate([(2.1, cy + 2.4, 3.0, cy + 1.2), (4.2, cy + 1.2, 5.1, cy + 0.0),
                                           (6.3, cy + 0.0, 7.2, cy - 1.2), (7.2, cy - 1.2, 7.2, cy - 2.6),
                                           (7.2, cy - 2.6, 9.5, cy - 2.4)]):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.0, ls=(0,(4,3)), mutation_scale=12), zorder=7)
        ax.text((x1+x2)/2 + 0.15, (y1+y2)/2 + 0.15, f"Step {i+1}", fontsize=6.5, color=GRAY, ha="left", va="bottom", family="DejaVu Sans")
    ax.text(0.6, 0.9, "EXPLOSION DIRECTION: illustrative, not to scale\nASSEMBLY SEQUENCE: ①→②→③→④→⑤→⑥→⑦\nACCESS: RDE combustor (⑤) requires aft access for liner inspection",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "ASM-002_exploded.png")
    fig.savefig("ASM-002_exploded.svg", facecolor=PAPER)

# ============================================================ SEC-B: Transverse section at RDE
def sec_b():
    fig, ax = new_page("SEC-B — TRANSVERSE SECTION B-B", "At RDE channel mid-length, station S5",
                       "SEC-B · REV A")
    cy = 4.25
    cx = 5.6
    # outer casing ⌀2,100
    ax.add_patch(Circle((cx, cy), 1.95, fc="#f4f7fa", ec=INK, lw=1.5, zorder=3))
    # bypass duct inner boundary ⌀1,320
    ax.add_patch(Circle((cx, cy), 1.32, fc="white", ec=INK, lw=1.1, zorder=4))
    # bypass annulus shading
    ax.annotate("", xy=(cx + 1.6, cy), xytext=(cx + 1.0, cy),
                arrowprops=dict(arrowstyle="-|>", color=FRESH, lw=1.4, mutation_scale=12), zorder=6)
    ax.text(cx + 1.75, cy + 0.35, "Bypass stream\ncold air", fontsize=7, color=FRESH,
            ha="left", va="bottom", family="DejaVu Sans")
    # RDE channel mean ⌀1,920 → radius 0.96
    ax.add_patch(Circle((cx, cy), 1.06, fc=LINER, ec=INK, lw=1.3, zorder=5))
    # channel gap dark
    ax.add_patch(Circle((cx, cy), 0.86, fc="#23303f", ec="none", zorder=6, alpha=0.9))
    # inner liner
    ax.add_patch(Circle((cx, cy), 0.66, fc=LINER, ec=INK, lw=1.2, zorder=5))
    # inner core
    ax.add_patch(Circle((cx, cy), 0.54, fc="#e7ebf0", ec=INK, lw=1.0, zorder=6, alpha=0.6))
    # injector ports around annulus (12 shown for clarity, 48 total)
    for a in np.linspace(0, 2*np.pi, 12, endpoint=False):
        x1 = cx + 0.86*np.cos(a); y1 = cy + 0.86*np.sin(a)
        x2 = cx + 1.06*np.cos(a); y2 = cy + 1.06*np.sin(a)
        ax.plot([x1, x2], [y1, y2], color=FRESH, lw=1.4, zorder=7)
    # CJ front snapshot arc
    th = np.linspace(0.2, 1.2, 30)
    ax.plot(cx + 0.86*np.cos(th), cy + 0.86*np.sin(th), color=HOT, lw=3.0, alpha=0.95, zorder=8)
    # wave arrow
    ax.annotate("", xy=(cx + 0.86*np.cos(0.8), cy + 0.86*np.sin(0.8)),
                xytext=(cx + 0.86*np.cos(0.6), cy + 0.86*np.sin(0.6)),
                arrowprops=dict(arrowstyle="-|>", color=HOT, lw=1.8, mutation_scale=14), zorder=9)
    # centerlines
    ax.plot([cx - 2.4, cx + 2.4], [cy, cy], color=MUTED, lw=0.6, zorder=2, ls=(0,(3,4)))
    ax.plot([cx, cx], [cy - 2.4, cy + 2.4], color=MUTED, lw=0.6, zorder=2, ls=(0,(3,4)))
    # dimensions
    ax.plot([cx, cx], [cy - 1.06, cy + 1.06], color=GRAY, lw=0.8, zorder=4)
    ax.plot([cx + 0.22, cx + 0.22], [cy - 1.06, cy + 1.06], color=GRAY, lw=0.8, zorder=4)
    ax.plot([cx, cx + 0.22], [cy - 1.06, cy - 1.06], color=GRAY, lw=0.8, zorder=4)
    ax.plot([cx, cx + 0.22], [cy + 1.06, cy + 1.06], color=GRAY, lw=0.8, zorder=4)
    ax.text(cx + 0.35, cy, "RDE mean ⌀1,920 [T]", fontsize=7.5, color=GRAY,
            ha="left", va="center", rotation=90, family="DejaVu Sans")
    ax.plot([cx, cx], [cy - 0.66, cy + 0.66], color=GRAY, lw=0.8, zorder=4)
    ax.plot([cx - 0.22, cx - 0.22], [cy - 0.66, cy + 0.66], color=GRAY, lw=0.8, zorder=4)
    ax.plot([cx, cx - 0.22], [cy - 0.66, cy - 0.66], color=GRAY, lw=0.8, zorder=4)
    ax.plot([cx, cx - 0.22], [cy + 0.66, cy + 0.66], color=GRAY, lw=0.8, zorder=4)
    ax.text(cx - 0.35, cy, "Inner core ⌀1,320 [E]", fontsize=7.5, color=GRAY,
            ha="right", va="center", rotation=90, family="DejaVu Sans")
    # outer casing dim
    ax.plot([cx - 2.0, cx - 2.0], [cy - 1.95, cy + 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.plot([cx - 2.22, cx - 2.22], [cy - 1.95, cy + 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.plot([cx - 2.0, cx - 2.22], [cy - 1.95, cy - 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.plot([cx - 2.0, cx - 2.22], [cy + 1.95, cy + 1.95], color=GRAY, lw=0.8, zorder=4)
    ax.text(cx - 2.45, cy, "Outer casing ⌀2,100 [F]", fontsize=7.5, color=GRAY,
            ha="right", va="center", rotation=90, family="DejaVu Sans")
    # callouts
    callout(ax, (cx, cy), cx - 3.2, cy + 2.6,
            "① RDE CHANNEL — mean ⌀1,920 × height 150 mm [T]\nAxial length 1,060 mm [T] · SiC/SiC CMC liner [P]",
            side="left", badge_num=1)
    callout(ax, (cx + 1.06, cy), cx + 2.9, cy + 2.6,
            "② BYPASS DUCT — ⌀2,100 outer / ⌀1,320 inner [F]\nCold stream, BPR 0.5:1 [T]",
            side="right", badge_num=2)
    callout(ax, (cx + 0.86*np.cos(0.7), cy + 0.86*np.sin(0.7)), cx + 2.9, cy,
            "③ CJ FRONT — instantaneous position\nRotates ≈120 Hz [P] · constant-volume heat release",
            side="right", badge_num=3)
    callout(ax, (cx + 0.96*np.cos(2.2), cy + 0.96*np.sin(2.2)), cx - 3.2, cy - 2.6,
            "④ INJECTOR PORTS — 48 total (2 rows × 24)\n⌀6 mm placeholder [PLA] · fuel + air injection",
            side="left", badge_num=4)
    ax.text(0.6, 0.9, "SECTION B-B — transverse cut at station S5 (≈2,530 mm axial)\n"
                      "Snapshot of rotating wave; not steady-state. All dims mm unless noted.\n"
                      "[F]=fixed [T]=target [E]=estimate [PLA]=placeholder [P]=projection [D]=derived [A]=analogy",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "SEC-B_transverse.png")
    fig.savefig("SEC-B_transverse.svg", facecolor=PAPER)

# ============================================================ FLOW-001: Flow schematic
def flow_001():
    fig, ax = new_page("FLOW-001 — FLOW SCHEMATIC", "Working fluid, energy, exhaust, cooling, electrical, control paths",
                       "FLOW-001 · REV A")
    cy = 4.25
    # title already set
    # Ambient air
    ax.text(0.8, 7.2, "AMBIENT AIR", fontsize=9, color=INK, ha="center", va="center",
            weight="bold", family="DejaVu Sans")
    ax.add_patch(Circle((0.8, 6.8), 0.28, fc="#e7ebf0", ec=INK, lw=1.0, zorder=4))
    ax.annotate("", xy=(1.6, 6.0), xytext=(1.1, 6.6),
                arrowprops=dict(arrowstyle="-|>", color=FRESH, lw=1.8, mutation_scale=14), zorder=5)
    # Intake
    ax.add_patch(Rectangle((1.6, 5.2), 1.6, 1.4, fc="#f4f7fa", ec=INK, lw=1.3, zorder=4))
    ax.text(2.4, 5.9, "ENG-100\nINTAKE", fontsize=7.5, color=INK, ha="center", va="center", zorder=6)
    ax.annotate("", xy=(3.4, 6.0), xytext=(3.3, 6.0),
                arrowprops=dict(arrowstyle="-|>", color=FRESH, lw=1.6, mutation_scale=12), zorder=5)
    # Split core / bypass
    ax.add_patch(Rectangle((3.5, 6.2), 1.4, 0.9, fc="#f4f7fa", ec=INK, lw=1.1, zorder=4))
    ax.text(4.2, 6.65, "CORE", fontsize=6.5, color=INK, ha="center", va="center", zorder=6)
    ax.add_patch(Rectangle((3.5, 4.9), 1.4, 0.9, fc="#f4f7fa", ec=INK, lw=1.1, zorder=4))
    ax.text(4.2, 5.35, "BYPASS", fontsize=6.5, color=INK, ha="center", va="center", zorder=6)
    # Compressor
    ax.add_patch(Circle((5.6, 6.65), 0.5, fc="#e7ebf0", ec=INK, lw=1.2, zorder=4))
    ax.text(5.6, 6.65, "ENG-300\nCOMPRESSOR", fontsize=6.5, color=INK, ha="center", va="center", zorder=6)
    # RDE
    ax.add_patch(Circle((7.8, 6.65), 0.55, fc=LINER, ec=INK, lw=1.3, zorder=4))
    ax.text(7.8, 6.65, "ENG-400\nRDE", fontsize=6.5, color=INK, ha="center", va="center", zorder=6)
    # Turbine
    ax.add_patch(Circle((10.0, 6.65), 0.5, fc="#fff0e0", ec=INK, lw=1.2, zorder=4))
    ax.text(10.0, 6.65, "ENG-500\nTURBINE", fontsize=6.5, color=INK, ha="center", va="center", zorder=6)
    # Nozzle / thrust
    ax.add_patch(Rectangle((11.0, 6.0), 1.4, 1.3, fc="white", ec=INK, lw=1.3, zorder=4))
    ax.text(11.7, 6.65, "ENG-600\nNOZZLE", fontsize=7, color=INK, ha="center", va="center", zorder=6)
    ax.annotate("", xy=(12.8, 6.65), xytext=(12.55, 6.65),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2.6, mutation_scale=18), zorder=7)
    ax.text(12.85, 6.65, "NET THRUST [P]", fontsize=8.5, color=GREEN, ha="left", va="center",
            weight="bold", family="DejaVu Sans")
    # Bypass path (lower)
    ax.plot([4.9, 11.7], [5.35, 5.35], color=FRESH, lw=1.6, zorder=4, ls=(0,(3,3)))
    ax.annotate("", xy=(11.5, 5.35), xytext=(11.1, 5.35),
                arrowprops=dict(arrowstyle="-|>", color=FRESH, lw=1.6, mutation_scale=14), zorder=5)
    ax.text(8.3, 5.7, "Bypass stream (0.5:1 [T]) → augmentor / mixing", fontsize=7,
            color=FRESH, ha="center", va="center", family="DejaVu Sans")
    # Fuel path
    ax.text(0.8, 1.6, "FUEL (Jet-A-1 class)", fontsize=8.5, color=INK, ha="center", va="center",
            weight="bold", family="DejaVu Sans")
    ax.add_patch(Circle((0.8, 1.2), 0.28, fc="#e7ebf0", ec=INK, lw=1.0, zorder=4))
    ax.annotate("", xy=(1.6, 2.4), xytext=(1.1, 1.6),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.8, mutation_scale=14), zorder=5)
    ax.add_patch(Rectangle((1.6, 2.2), 1.4, 0.7, fc="#e7ebf0", ec=INK, lw=1.1, zorder=4))
    ax.text(2.3, 2.55, "ENG-800\nFUEL MANIFOLD", fontsize=6.5, color=INK, ha="center", va="center", zorder=6)
    ax.annotate("", xy=(3.3, 2.55), xytext=(3.1, 2.55),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.6, mutation_scale=12), zorder=5)
    ax.annotate("", xy=(7.8, 6.1), xytext=(3.3, 2.9),
                arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.6, mutation_scale=12), zorder=5)
    ax.text(5.0, 4.6, "→ 48 injector ports (2 rows × 24) [T]", fontsize=6.5,
            color=ORANGE, ha="center", va="center", family="DejaVu Sans")
    # Cooling bleed
    ax.annotate("", xy=(5.6, 6.15), xytext=(5.6, 5.6),
                arrowprops=dict(arrowstyle="-|>", color=BLUE if "BLUE" in dir() else "#7fd4ff",
                                lw=1.4, mutation_scale=12), zorder=5)
    ax.annotate("", xy=(7.8, 6.1), xytext=(6.1, 5.6),
                arrowprops=dict(arrowstyle="-|>", color="#7fd4ff", lw=1.4, mutation_scale=12), zorder=5)
    ax.text(6.5, 5.15, "Cooling bleed 22% [P]", fontsize=6.5, color="#7fd4ff",
            ha="center", va="center", family="DejaVu Sans")
    # Electrical / control
    ax.text(0.8, 0.6, "ELECTRICAL / DATA", fontsize=8.5, color=INK, ha="center", va="center",
            weight="bold", family="DejaVu Sans")
    ax.add_patch(Rectangle((0.4, 0.1), 0.8, 0.7, fc="#e7ebf0", ec=INK, lw=1.0, zorder=4))
    ax.text(0.8, 0.45, "Aircraft\navionics", fontsize=6, color=INK, ha="center", va="center", zorder=6)
    ax.annotate("", xy=(1.2, 6.65), xytext=(1.0, 0.9),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.4, mutation_scale=12), zorder=5)
    ax.annotate("", xy=(7.8, 6.1), xytext=(1.2, 6.65),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.4, mutation_scale=12), zorder=5)
    ax.annotate("", xy=(10.0, 6.1), xytext=(7.8, 6.1),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.4, mutation_scale=12), zorder=5)
    ax.text(5.4, 7.35, "FADEC interface ENG-900: sensors + actuators", fontsize=7,
            color=GRAY, ha="center", va="center", family="DejaVu Sans")
    # notes
    ax.text(0.6, 0.9, "ALL FLOWS PRELIMINARY — mass flow rates not calculated in this package\n"
                      "Thermal and fluid interactions between streams not analyzed\n"
                      "Augmentor / afterburning configuration TBD [PLA]",
            fontsize=6.5, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "FLOW-001_flow_schematic.png")
    fig.savefig("FLOW-001_flow_schematic.svg", facecolor=PAPER)

# ============================================================ INT-001: Mounting interface
def int_001():
    fig, ax = new_page("INT-001 — MOUNTING AND INSTALLATION INTERFACE", "Engine-to-pylon interface",
                       "INT-001 · REV A")
    cy = 4.25
    # aircraft pylon
    ax.add_patch(Polygon([[-0.8, cy + 1.9], [-0.8, cy - 1.9], [0.4, cy - 1.7], [0.4, cy + 1.7]],
                         closed=True, fc="#dfe4ea", ec=INK, lw=1.2, zorder=3))
    ax.text(-0.2, cy + 2.2, "AIRCRAFT PYLON", fontsize=8, color=INK, ha="center", va="bottom",
            weight="bold", family="DejaVu Sans")
    # engine casing
    ax.add_patch(Rectangle((1.0, cy - 1.5), 5.6, 3.0, fc="#f4f7fa", ec=INK, lw=1.4, zorder=4))
    ax.text(3.8, cy + 1.2, "ENGINE CASING (PRT-700)", fontsize=7.5, color=INK, ha="center", va="center",
            family="DejaVu Sans")
    # forward mount boss
    ax.add_patch(Rectangle((1.0, cy - 0.3), 0.7, 0.6, fc=STEEL, ec=INK, lw=1.2, zorder=5))
    # aft mount boss
    ax.add_patch(Rectangle((5.9, cy - 0.3), 0.7, 0.6, fc=STEEL, ec=INK, lw=1.2, zorder=5))
    # mount bolts (hint)
    ax.add_patch(Circle((1.35, cy), 0.08, fc=INK, ec="none", zorder=6))
    ax.add_patch(Circle((6.25, cy), 0.08, fc=INK, ec="none", zorder=6))
    # thrust arrow
    ax.annotate("", xy=(7.6, cy), xytext=(7.1, cy),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2.8, mutation_scale=20), zorder=7)
    ax.text(7.65, cy + 0.3, "NET THRUST [P]", fontsize=8.5, color=GREEN, ha="left", va="bottom",
            weight="bold", family="DejaVu Sans")
    # dimensions
    ax.plot([1.0, 6.6], [cy - 2.0, cy - 2.0], color=GRAY, lw=0.8, zorder=4)
    ax.plot([1.0, 1.0], [cy - 1.5, cy - 2.0], color=GRAY, lw=0.8, zorder=4)
    ax.plot([6.6, 6.6], [cy - 1.5, cy - 2.0], color=GRAY, lw=0.8, zorder=4)
    ax.text(3.8, cy - 2.25, "Mount spacing ≈5,600 mm [T]", fontsize=7.5, color=GRAY,
            ha="center", va="bottom", family="DejaVu Sans")
    # callouts
    callout(ax, (1.35, cy), -3.2, 6.4, "① FORWARD MOUNT — thrust reaction\n≈2.4–3.0 MN [P] · bolt pattern TBD [PLA]",
            side="left", badge_num=1)
    callout(ax, (6.25, cy), -3.2, 5.2, "② AFT MOUNT — weight + thrust share\nEngine weight ≈37 t dry [A]",
            side="left", badge_num=2)
    callout(ax, (7.65, cy), 7.0, cy + 0.75, "③ THRUST VECTOR — to aircraft\nDirection of net thrust [P]",
            side="right", badge_num=3)
    ax.text(0.6, 0.9, "INTERFACE LOADS (PRELIMINARY): Thrust reaction, weight, vibration, gyroscopic — NOT analyzed [PLA]\n"
                      "Mount bolt size, pattern, torque: TBD [PLA] · Alignment tolerance: TBD [PLA]\n"
                      "Thermal expansion allowance: TBD [PLA] · Mount isolation / damping: TBD [PLA]",
            fontsize=6.8, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    save(fig, "INT-001_mounting.png")
    fig.savefig("INT-001_mounting.svg", facecolor=PAPER)

if __name__ == "__main__":
    prt_100(); prt_200(); prt_300(); prt_400(); prt_500(); prt_600()
    prt_700(); prt_800(); prt_900()
    asm_001(); asm_002(); sec_b(); flow_001(); int_001()
    print("all drawings done: PRT-100..900, ASM-001/002, SEC-B, FLOW-001, INT-001")