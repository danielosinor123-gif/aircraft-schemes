"""3D labeled animation: detailed detonation-pressure-gain core turbofan (concept).
Renders detonation_core_engine_3d.gif (matplotlib 3D + Pillow).
Motion: fan/LP and HP rotors spin, a CJ detonation front circulates the annular
combustor (injectors, induction zone, reaction zone, hot wake), products exit
axially, plume convects aft, pressure at a fixed probe traces the passages.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

BG     = "#0b1220"
CASING = "#b9c6d6"
STEEL  = "#8fa3b8"
BLADE  = "#9fb4c9"
HOT    = "#ff8c42"
WAVE   = "#fff3b0"
FRONT  = "#fffbe0"
FRESH  = "#8fd0ff"
FLUID  = "#7fd4ff"
GREEN  = "#7ef29a"
TXT    = "#e8f0fb"

FIGW, FIGH, DPI = 13.5, 7.6, 110
OUT = "detonation_core_engine_3d.gif"
PHI0, PHI1 = -0.55, 2.85          # near-half cutaway window

TRACE = []                        # pressure history at fixed probe
PROBE_ANG = 0.9                   # rad, location of pressure probe on annulus


def cyl(ax, r, x0, x1, phi0, phi1, color=CASING, alpha=1.0, nphi=46, nx=8, z=2, lw=0):
    ph = np.linspace(phi0, phi1, nphi)
    xs = np.linspace(x0, x1, nx)
    xx, pp = np.meshgrid(xs, ph)
    yy = r * np.cos(pp)
    zz = r * np.sin(pp)
    ax.plot_surface(xx, yy, zz, color=color, alpha=alpha, linewidth=lw,
                    shade=True, zorder=z)


def wall(ax, r_in, r_out, x0, x1, phi0, phi1, color=CASING, alpha=1.0, z=2):
    """annular wall = two cylindrical bands + annular end faces"""
    cyl(ax, r_in, x0, x1, phi0, phi1, color, alpha, z=z)
    cyl(ax, r_out, x0, x1, phi0, phi1, color, alpha, z=z)


def blade_ring(ax, r0, r1, x0, x1, n, phase, skew0, skew1, color=BLADE,
                alpha=1.0, chord=0.16):
    polys = []
    for k in phase + np.arange(n) * 2 * np.pi / n:
        A = np.array([x0,          r0 * np.cos(k),            r0 * np.sin(k)])
        B = np.array([x0 + chord,  r0 * np.cos(k + skew0),     r0 * np.sin(k + skew0)])
        C = np.array([x1 + chord,  r1 * np.cos(k + skew1),     r1 * np.sin(k + skew1)])
        D = np.array([x1,          r1 * np.cos(k),            r1 * np.sin(k)])
        polys.append([A, B, C, D])
    ax.add_collection3d(Poly3DCollection(polys, facecolor=color,
                                         edgecolor="none", alpha=alpha))


def label(ax, pos, text, anchor, color=TXT, fs=7.6):
    ax.plot([anchor[0], pos[0]], [anchor[1], pos[1]], [anchor[2], pos[2]],
            color=color, lw=0.7, alpha=0.55, zorder=9)
    ax.text(pos[0], pos[1], pos[2], text, color=color, fontsize=fs, zorder=9,
            ha="left", va="center",
            bbox=dict(boxstyle="round,pad=0.22", fc="#0b1220", ec=color, lw=0.4, alpha=0.85))


# --------------------------------------------------------------- static scene
def draw_static(ax):
    # outer casing (faint, full ring)
    cyl(ax, 1.00, 0.60, 5.25, -np.pi, np.pi, CASING, alpha=0.16)
    # core casings either side of the combustor
    wall(ax, 0.58, 0.64, 1.30, 1.90, PHI0, PHI1, CASING, alpha=0.9)
    wall(ax, 0.90, 0.96, 1.30, 1.90, PHI0, PHI1, CASING, alpha=0.9)
    wall(ax, 0.58, 0.64, 3.10, 3.60, PHI0, PHI1, CASING, alpha=0.9)
    wall(ax, 0.90, 0.96, 3.10, 3.60, PHI0, PHI1, CASING, alpha=0.9)
    # nose bullet
    t = np.linspace(0, 1, 36)
    ph = np.linspace(PHI0, PHI1, 40)
    T, P = np.meshgrid(t, ph)
    RR = 0.16 + 0.30 * T ** 0.7
    ax.plot_surface(T * 0.9, RR * np.cos(P), RR * np.sin(P), color=STEEL,
                    alpha=0.95, linewidth=0, zorder=4)
    # shafts (dashed = hidden by cutaway)
    for x0, x1 in [(0.9, 3.6), (1.2, 3.0)]:
        ax.plot([x0, x1], [0, 0], [0, 0], color="#5b6b7d", lw=2.0, ls=(0, (4, 3)), zorder=5)
    # turbine stators (static rows)
    for xr in (3.12, 3.34):
        thetas = np.linspace(PHI0, PHI1, 13)
        for th in thetas:
            ax.plot([xr, xr + 0.05],
                    [0.63 * np.cos(th), 0.86 * np.cos(th + 0.35)],
                    [0.63 * np.sin(th), 0.86 * np.sin(th + 0.35)],
                    color="#c96a3a", lw=1.6, alpha=0.9, zorder=6)
    # nozzle contour (near half)
    xs = np.linspace(3.8, 5.05, 60)
    rn = np.where(xs < 4.25, 0.30 - 0.12 * (xs - 3.8) / 0.45, 0.18 + 0.30 * (xs - 4.25) / 0.8)
    ph = np.linspace(PHI0, PHI1, 40)
    XN, PN = np.meshgrid(xs, ph)
    RN = np.interp(XN, xs, rn)[0][None, :].repeat(len(ph), 0)
    ax.plot_surface(XN, RN * np.cos(PN), RN * np.sin(PN), color=CASING,
                    alpha=0.85, linewidth=0, zorder=4)
    # inlet streamlines (static tails)
    for rr, off in [(0.15, 0.0), (0.45, 0.25), (0.80, 0.5)]:
        ang = 0.6 + 0.4 * off
        ax.plot([-2.2, 0.5], [rr * np.cos(ang)] * 2, [rr * np.sin(ang)] * 2,
                color=FLUID, lw=0.8, alpha=0.28, zorder=1)


# ------------------------------------------------------- detailed RDE channel
def detonation_channel(ax, w):
    """Draw the annular channel, injectors, CJ front, zones, exit arrows."""
    x0, x1 = 1.95, 3.05
    # --- channel walls (double-walled: inner and outer liners)
    wall(ax, 0.60, 0.66, x0, x1, PHI0, PHI1, color="#6f7f92", alpha=0.95, z=3)   # inner liner
    wall(ax, 0.90, 0.96, x0, x1, PHI0, PHI1, color="#6f7f92", alpha=0.95, z=3)   # outer liner
    # --- channel gap: dark interior band
    ph = np.linspace(PHI0, PHI1, 46)
    xs = np.linspace(x0, x1, 6)
    xx, pp = np.meshgrid(xs, ph)
    for r, al in [(0.70, 0.9), (0.80, 0.7), (0.88, 0.5)]:
        ax.plot_surface(xx, r * np.cos(pp), r * np.sin(pp), color="#23303f",
                        alpha=al, linewidth=0, zorder=3)
    # --- injectors: holes + jets through both walls (two rows axially)
    for xr in (2.18, 2.72):
        angs = np.arange(PHI0, PHI1, 0.19)
        for a in angs:
            ri, ro = 0.66, 0.96
            # injector ports
            ax.plot([xr, xr], [ri * np.cos(a), 0.72 * np.cos(a)],
                    [ri * np.sin(a), 0.72 * np.sin(a)], color=FRESH, lw=1.1, alpha=0.75, zorder=5)
            ax.plot([xr, xr], [ro * np.cos(a), 0.84 * np.cos(a)],
                    [ro * np.sin(a), 0.84 * np.sin(a)], color=FRESH, lw=1.1, alpha=0.75, zorder=5)
        # jet arrows into channel
        for a in angs[::2]:
            ax.quiver(xr, 0.66 * np.cos(a), 0.66 * np.sin(a), 0, -0.55 * np.cos(a), -0.55 * np.sin(a),
                      color=FLUID, alpha=0.5, lw=0.7, arrow_length_ratio=0.5, zorder=5)
            ax.quiver(xr, 0.96 * np.cos(a), 0.96 * np.sin(a), 0, 0.55 * np.cos(a), 0.55 * np.sin(a),
                      color=FLUID, alpha=0.5, lw=0.7, arrow_length_ratio=0.5, zorder=5)

    # --- CJ front: bright arc pair + connecting chords (front surface band)
    lead = np.linspace(w - 0.10, w, 30)
    trail = np.linspace(w, w + 0.16, 20)
    for r, lw, c, al in [(0.68, 7.0, FRONT, 1.0), (0.80, 8.0, FRONT, 1.0), (0.92, 7.0, FRONT, 1.0)]:
        ax.plot(2.36 + 0.0 * lead, r * np.cos(lead), r * np.sin(lead),
                color=c, lw=lw, alpha=al, solid_capstyle="round", zorder=8)
        ax.plot(2.66 + 0.0 * trail, r * np.cos(trail), r * np.sin(trail),
                color=WAVE, lw=lw * 0.55, alpha=0.9, solid_capstyle="round", zorder=8)
    # connect inner->outer to make the front look like a surface
    for xf, ang, rng in [(2.36, w, (0.68, 0.92)), (2.66, w + 0.10, (0.68, 0.92))]:
        rr = np.linspace(rng[0], rng[1], 8)
        ax.plot(xf + 0.0 * rr, rr * np.cos(ang), rr * np.sin(ang),
                color=FRONT, lw=3.0, alpha=0.85, zorder=8)
    # --- reaction zone (constant-volume heat release) + hot wake behind front
    wake = np.linspace(w + 0.10, w + 0.55, 26)
    for r, lw, c, al in [(0.76, 5.5, HOT, 0.95), (0.86, 4.5, HOT, 0.85), (0.66, 4.0, HOT, 0.8)]:
        ax.plot(2.46 + 0.14 * np.sin((wake - w - 0.10) * 3), r * np.cos(wake), r * np.sin(wake),
                color=c, lw=lw, alpha=al, solid_capstyle="round", zorder=7)
    # --- fresh charge (induction zone) ahead of the front
    ahead = np.linspace(w - 0.75, w - 0.12, 22)
    ax.plot(2.50 + 0.05 * np.sin(ahead), 0.78 * np.cos(ahead), 0.78 * np.sin(ahead),
            color=FRESH, lw=3.2, alpha=0.55, zorder=6)

    # --- wave propagation arrow (tangential, at mid radius)
    mk = np.linspace(w - 0.05, w + 0.05, 12)
    ax.plot(2.51 + 0.0 * mk, 0.78 * np.cos(mk), 0.78 * np.sin(mk),
            color=FRONT, lw=2.0, alpha=0.8, solid_capstyle="round", zorder=9)
    mid = np.linspace(w - 1.9, w + 0.5, 6)
    am = mid[1]
    ax.quiver(2.30, 0.78 * np.cos(am), 0.78 * np.sin(am),
              0.0, -0.78 * np.sin(am), 0.78 * np.cos(am),
              color=WAVE, lw=1.6, alpha=0.95, arrow_length_ratio=0.45, zorder=8)
    # --- axial product exit arrows (channel -> turbine/nozzle)
    for r, a in [(0.68, 0.5), (0.80, 1.4), (0.92, 2.9)]:
        ax.quiver(3.02, r * np.cos(a), r * np.sin(a), 0.42, 0, 0,
                  color=HOT, alpha=0.75, lw=1.3, arrow_length_ratio=0.5, zorder=7)
    # --- channel end rings (visible edges of the liners)
    for xe, r_in, r_out in [(x0, 0.66, 0.96), (x1, 0.66, 0.96)]:
        ax.plot([xe, xe], [r_out * np.cos(PHI0), r_in * np.cos(PHI0)],
                [r_out * np.sin(PHI0), r_in * np.sin(PHI0)], color="#8fa3b8", lw=1.2, zorder=4)
        ax.plot([xe, xe], [r_out * np.cos(PHI1), r_in * np.cos(PHI1)],
                [r_out * np.sin(PHI1), r_in * np.sin(PHI1)], color="#8fa3b8", lw=1.2, zorder=4)


def draw_core_labels(ax):
    label(ax, (1.05, 1.42, 0.92), "ROTATING-DETONATION combustor\n(annular channel · constant-volume,\npressure-gain · fuel + air injected;\nwave circulates circumferentially)",
          (2.10, 0.96, 0.30), fs=7.2)
    label(ax, (2.72, -1.12, -0.95), "CJ front + reaction zone\n(constant-volume heat release,\nhot wake behind front)",
          (2.46, 0.82, -0.25), fs=7.2)
    label(ax, (1.62, -1.05, 0.55), "Injectors through channel walls\n(inner + outer liner rows)",
          (2.20, 0.66, 0.30), fs=7.2)
    label(ax, (4.90, -1.18, -0.95), "Products exit axially →\nturbine + nozzle", (3.10, 0.75, -0.10), fs=7.4)


# --------------------------------------------------------------- whole scene
plume = []
def init_plume(n=150):
    global plume
    plume = [dict(t=np.random.rand(), angle=np.random.rand() * 2 * np.pi,
                  rr=np.random.rand()) for _ in range(n)]


def draw_frame(ax, f, fps=12):
    global TRACE
    t = f / fps
    draw_static(ax)

    fan_ph = 2 * np.pi * (t / 0.45)
    hp_ph = 2 * np.pi * (t / 0.20)
    turb_ph = 2 * np.pi * (t / 0.16)
    blade_ring(ax, 0.36, 0.74, 0.95, 1.10, 9, fan_ph, 0.30, 0.62)
    blade_ring(ax, 0.26, 0.58, 1.45, 1.55, 14, hp_ph, 0.42, 0.42)
    blade_ring(ax, 0.26, 0.58, 1.70, 1.80, 14, hp_ph + 0.15, 0.42, 0.42)
    blade_ring(ax, 0.62, 0.85, 3.05, 3.12, 13, turb_ph, 0.10, -0.55, HOT)
    blade_ring(ax, 0.62, 0.85, 3.40, 3.47, 13, turb_ph + 0.2, 0.10, -0.55, HOT)
    blade_ring(ax, 0.62, 0.85, 3.62, 3.69, 12, fan_ph, 0.05, -0.50, "#d99a5f")

    # --- detailed detonation core
    w = 2 * np.pi * (t / 1.9)          # one dominant wave; slow-motion
    detonation_channel(ax, w)

    # --- pressure at fixed probe (wave crossing = near-constant-volume pulse)
    d = (w - PROBE_ANG + np.pi) % (2 * np.pi) - np.pi
    p = 0.06 + 0.94 * np.exp(-(d / 0.22) ** 2)
    TRACE.append(p)
    if len(TRACE) > 190:
        TRACE = TRACE[-190:]

    # --- incoming air arrows
    for i, (rr, ang) in enumerate([(0.15, 0.60), (0.45, 0.75), (0.80, 0.90)]):
        x0 = 1.4 - ((t * 1.1 + i * 0.45) % 1.8)
        ax.quiver(x0, rr * np.cos(ang), rr * np.sin(ang),
                  min(0.45, 0.45), 0, 0, color=FLUID, alpha=0.75, lw=1.4,
                  arrow_length_ratio=0.5, zorder=1)

    # --- exhaust plume
    for pp_ in plume:
        pp_["t"] += 1 / (fps * 1.15)
        if pp_["t"] > 1:
            pp_["t"] = 0
            pp_["angle"] = np.random.rand() * 2 * np.pi
            pp_["rr"] = np.random.rand()
        x = 4.9 + pp_["t"] * 2.4
        age = pp_["t"]
        col = (1.0, 1.0 - 0.70 * age, 0.92 - 0.88 * age)
        rad = 0.18 + 0.95 * age
        ax.scatter(x, pp_["rr"] * rad * np.cos(pp_["angle"]), pp_["rr"] * rad * np.sin(pp_["angle"]) * 1.25,
                   s=34 * (1 - age) + 8, color=col, alpha=0.85 * (1 - age) ** 0.5, zorder=1)
    ax.quiver(5.15, 0.15, 0.05, 1.35, 0, 0, color=GREEN, lw=3.2,
              arrow_length_ratio=0.18, alpha=0.95, zorder=8)
    ax.text(5.25, 0.15, 0.55, "THRUST", color=GREEN, fontsize=8.5, weight="bold", zorder=9)

    label(ax, (-2.05, 1.20, 1.05), "Intake + nose bullet\n(air enters; no precooler)",
          (0.10, 0.33, 0.25), fs=7.6)
    label(ax, (-1.95, 0.10, -1.10), "Fan / LP spool — rotating\n(shown in slow motion)",
          (1.00, 0.62, -0.30), fs=7.6)
    label(ax, (-0.55, -1.05, -1.15), "HP compressor stages", (1.45, 0.50, -0.10), fs=7.6)
    label(ax, (4.05, 1.38, 0.15), "HP turbine — rotating\n(cooled blades)",
          (3.18, 0.82, -0.05), fs=7.6)
    label(ax, (4.85, 1.50, 1.15), "Bypass duct\n(cold outer stream)",
          (4.20, 1.02, 0.10), fs=7.6)
    label(ax, (6.50, 0.40, 1.20), "Hot core jet →\nGROSS THRUST", (5.25, 0.18, 0.15), fs=7.6)
    label(ax, (6.45, -0.30, -0.78), "Ram drag subtracted\n⇒ NET THRUST at flight condition",
          (5.00, 0.00, 0.00), fs=7.2)
    draw_core_labels(ax)


def setup(ax):
    ax.set_axis_off()
    ax.set_box_aspect((3.2, 1.55, 1.55))
    ax.set_xlim(-2.15, 6.55)
    ax.set_ylim(-1.30, 1.50)
    ax.set_zlim(-1.25, 1.40)


def render(n=180, fps=12):
    init_plume()
    fig = plt.figure(figsize=(FIGW, FIGH), dpi=DPI, facecolor=BG)
    ax = fig.add_subplot(111, projection="3d", facecolor=BG)
    fig.text(0.02, 0.955, "DETONATION-PRESSURE-GAIN CORE IN A MAX-THRUST LOW-BYPASS AUGMENTED TURBOFAN",
             color=TXT, fontsize=12, weight="bold", va="top")
    fig.text(0.02, 0.935, "Concept visualization · rotating-detonation combustor replaces the annular "
             "combustor · mechanism is prior art, benefit is a projection",
             color="#9fb4c9", fontsize=8.5, va="top")
    fig.text(0.02, 0.012, "Bounds from the study: exit-velocity ceiling ≈2.0–2.3 km/s set by gas-side "
             "temperature (2.2–2.6 ×10³ K); airbreathing frontal-area record 205 kN/m². "
             "Rotations and wave speed shown in slow motion.",
             color="#9fb4c9", fontsize=7.5, va="bottom")
    fig.subplots_adjust(left=0.01, right=0.99, top=0.90, bottom=0.06)
    # pressure-trace inset
    axp = fig.add_axes([0.755, 0.78, 0.23, 0.13], facecolor="#0e1826")
    axp.set_xticks([]); axp.set_yticks([])
    axp.set_title("pressure at fixed probe (wave passages)", color="#9fb4c9", fontsize=7.5)

    def upd(f):
        ax.clear(); setup(ax)
        ax.view_init(elev=16, azim=-56 + 5 * np.sin(2 * np.pi * f / n))
        draw_frame(ax, f, fps)
        axp.clear(); axp.set_xticks([]); axp.set_yticks([])
        axp.set_title("pressure at fixed probe (wave passages)", color="#9fb4c9", fontsize=7.5)
        tr = np.array(TRACE) if TRACE else np.array([0])
        axp.fill_between(range(len(tr)), 0, tr, color=HOT, alpha=0.35)
        axp.plot(range(len(tr)), tr, color=WAVE, lw=1.6)
        axp.set_ylim(0, 1.15)
        axp.text(0.02, 0.85, "constant-volume\npressure gain", color="#9fb4c9",
                 fontsize=6.5, transform=axp.transAxes, va="top")
        if f % 20 == 0:
            print(f"frame {f}/{n}", flush=True)

    ani = FuncAnimation(fig, upd, frames=n, interval=1000 / fps)
    ani.save(OUT, writer=PillowWriter(fps=fps), dpi=DPI,
             progress_callback=lambda i, nn: None)
    plt.close(fig)
    print("saved", OUT)


def preview():
    init_plume()
    fig = plt.figure(figsize=(FIGW, FIGH), dpi=DPI, facecolor=BG)
    ax = fig.add_subplot(111, projection="3d", facecolor=BG)
    setup(ax)
    ax.view_init(elev=16, azim=-56)
    draw_frame(ax, 0)
    ax.text2D(0.02, 0.965, "DETONATION-PRESSURE-GAIN CORE IN A MAX-THRUST LOW-BYPASS "
                           "AUGMENTED TURBOFAN", transform=ax.transAxes,
              color=TXT, fontsize=11, weight="bold")
    ax.text2D(0.02, 0.028, "Concept visualization. Mechanism (rotating detonation combustion) is prior art "
              "(1950s–present). Benefit projection: 15–25% cycle gain; thrust is a projection, "
              "not a demonstrated result. Rotations shown in slow motion.",
              transform=ax.transAxes, color="#9fb4c9", fontsize=7.5)
    fig.savefig("engine_3d_preview.png", dpi=DPI, facecolor=BG)
    print("preview saved")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "final":
        render()
    else:
        preview()