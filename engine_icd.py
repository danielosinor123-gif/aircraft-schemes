"""Interface Control Drawings ICD-001 for MX-T-DE-0001.
Two readable drawings: ICD-001A (mechanical + fluid interfaces),
ICD-001B (electrical + thermal interfaces). Status: conceptual.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

INK   = "#171a21"
PAPER = "#ffffff"
GRAY  = "#8a94a6"
MUTED = "#b7c1d0"

DPI = 150

def new_page(title, subtitle, dwg, rev="A"):
    fig = plt.figure(figsize=(11.0, 8.5), dpi=DPI, facecolor=PAPER)
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0, 11); ax.set_ylim(0, 8.5)
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 11, 8.5, fc=PAPER, ec="none", zorder=0))
    ax.add_patch(Rectangle((0.4, 0.4), 10.2, 7.7, fc="none", ec=INK, lw=1.2, zorder=1))
    ax.text(0.6, 7.95, title, fontsize=13, color=INK, ha="left", va="top", weight="bold", family="DejaVu Sans")
    ax.text(0.6, 7.62, subtitle, fontsize=8.5, color=MUTED, ha="left", va="top", family="DejaVu Sans")
    ax.text(10.4, 7.95, dwg, fontsize=9, color=INK, ha="right", va="top", weight="bold", family="DejaVu Sans")
    ax.text(10.4, 7.62, f"REV {rev}", fontsize=8.5, color=MUTED, ha="right", va="top", family="DejaVu Sans")
    ax.text(0.6, 0.55, "CONCEPTUAL — NOT FOR MANUFACTURE — NOT FOR FLIGHT — NO SAFETY CASE",
            fontsize=7.5, color=INK, ha="left", va="bottom", weight="bold", family="DejaVu Sans")
    ax.text(0.6, 0.32, "All interfaces TBD [PLA] unless marked [F] fixed / [D] derived / [A] analogy / [P] projection.",
            fontsize=6.5, color=MUTED, ha="left", va="bottom", family="DejaVu Sans")
    return fig, ax

def table(ax, x, y, colw, rowh, cells, size=6.8, z=5):
    yy = y
    for i, row in enumerate(cells):
        fc = "#dfe4ea" if i == 0 else ("#ffffff" if i % 2 == 1 else "#f4f7fa")
        ax.add_patch(Rectangle((x, yy - rowh), sum(colw), rowh, fc=fc, ec=INK, lw=0.7, zorder=z))
        xx = x
        for j, cell in enumerate(row):
            ax.text(xx + 0.05, yy - rowh/2, cell, fontsize=size, color=INK,
                    va="center", ha="left", zorder=z+1, family="DejaVu Sans",
                    weight="bold" if i == 0 else "normal")
            xx += colw[j]
        yy -= rowh
    return yy

def header(ax, x, y, text, size=9.5):
    ax.text(x, y, text, fontsize=size, color=INK, ha="left", va="top",
            weight="bold", family="DejaVu Sans")

def save(fig, name):
    fig.savefig(name, dpi=DPI, facecolor=PAPER, bbox_inches="tight", pad_inches=0.30)
    plt.close(fig)
    print("saved", name)

def icd_001a():
    fig, ax = new_page("ICD-001A — INTERFACE CONTROL TABLES (1 OF 2)",
                       "ENG-000 · Mechanical and fluid interfaces",
                       "ICD-001A · REV A")

    header(ax, 0.6, 7.15, "INTERFACE IF-001 — FORWARD MOUNT (MECHANICAL / STRUCTURAL)")
    table(ax, 0.6, 6.85, [1.70, 5.20], 0.40, [
        ["Field", "Value / Requirement"],
        ["Connecting assemblies", "PRT-700 engine casing ↔ Aircraft pylon forward fitting"],
        ["Interface type", "Mechanical / structural load path"],
        ["Functional requirement", "React thrust ≈2.4–3.0 MN [P] and forward weight share"],
        ["Load requirement", "Thrust reaction TBD [PLA]; alignment tolerance TBD [PLA]"],
        ["Sealing / isolation", "Mount isolation / damping TBD [PLA]"],
        ["Access", "Bolt access from aircraft side; removal requires aft access"],
        ["Failure mode if lost", "Thrust reaction path broken → engine separation / uncontrolled movement"],
        ["Status", "Preliminary — not analyzed [PLA]"],
    ], size=6.6)

    header(ax, 0.6, 3.75, "INTERFACE IF-002 — AFT MOUNT (MECHANICAL / STRUCTURAL)")
    table(ax, 0.6, 3.45, [1.70, 5.20], 0.40, [
        ["Field", "Value / Requirement"],
        ["Connecting assemblies", "PRT-700 engine casing ↔ Aircraft pylon aft fitting"],
        ["Interface type", "Mechanical / structural load path"],
        ["Functional requirement", "React engine weight ≈37 t dry [A] and aft thrust share"],
        ["Load requirement", "Weight + thrust share TBD [PLA]; vibration / gyroscopic TBD [PLA]"],
        ["Sealing / isolation", "Mount isolation / damping TBD [PLA]"],
        ["Access", "Bolt access from aircraft side"],
        ["Failure mode if lost", "Aft support lost → engine sag / misalignment / thrust vector offset"],
        ["Status", "Preliminary — not analyzed [PLA]"],
    ], size=6.6)

    header(ax, 6.1, 7.15, "INTERFACE IF-003 — FUEL SUPPLY (FLUID)")
    table(ax, 6.1, 6.85, [1.70, 4.20], 0.40, [
        ["Field", "Value / Requirement"],
        ["Connecting assemblies", "PRT-800 fuel manifold ↔ Aircraft fuel system"],
        ["Interface type", "Fluid"],
        ["Functional requirement", "Deliver Jet-A-1 class fuel to 48 injector ports"],
        ["Flow requirement", "≈140 kg/s at full power [A]; total ≈16.8 t for 120 s [A]"],
        ["Pressure / temperature", "Manifold pressure TBD [PLA]; fuel temperature TBD [PLA]"],
        ["Sealing / isolation", "Fuel leak containment; isolation valve TBD [PLA]"],
        ["Access", "Disconnect at aircraft/engine interface for engine removal"],
        ["Failure mode if lost", "Fuel starvation → flameout / wave quench → thrust loss"],
        ["Status", "Preliminary — not analyzed [PLA]"],
    ], size=6.6)

    header(ax, 6.1, 3.75, "INTERFACE IF-005 — EXHAUST / NOZZLE (FLUID / THRUST)")
    table(ax, 6.1, 3.45, [1.70, 4.20], 0.40, [
        ["Field", "Value / Requirement"],
        ["Connecting assemblies", "PRT-600 CD nozzle ↔ Aircraft exhaust interface"],
        ["Interface type", "Fluid / thrust"],
        ["Functional requirement", "Expand core + bypass flow to produce net thrust [P]"],
        ["Pressure requirement", "Nozzle pressure ratio TBD [PLA]; exit diameter ⌀620 [T]"],
        ["Sealing / isolation", "Exhaust containment; aircraft exhaust integration TBD [PLA]"],
        ["Access", "Nozzle accessible aft of engine for inspection / replacement"],
        ["Failure mode if lost", "Nozzle unstart / burn-through → thrust loss or asymmetry"],
        ["Status", "Preliminary — not analyzed [PLA]"],
    ], size=6.6)

    save(fig, "ICD-001A_interface_control.png")
    fig.savefig("ICD-001A_interface_control.svg", facecolor=PAPER)

def icd_001b():
    fig, ax = new_page("ICD-001B — INTERFACE CONTROL TABLES (2 OF 2)",
                       "ENG-000 · Electrical and thermal interfaces",
                       "ICD-001B · REV A")

    header(ax, 0.6, 7.15, "INTERFACE IF-004 — ELECTRICAL / DATA (ENG-900)")
    table(ax, 0.6, 6.85, [1.70, 5.20], 0.40, [
        ["Field", "Value / Requirement"],
        ["Connecting assemblies", "PRT-900 FADEC interface ↔ Aircraft avionics"],
        ["Interface type", "Electrical / data"],
        ["Functional requirement", "Start, steady-state, throttle, shutdown control; sensor readback"],
        ["Voltage / current", "TBD [PLA]"],
        ["Data rate / protocol", "TBD [PLA]"],
        ["Sensors", "EGT, vibration, fuel flow, nozzle P/R, wall temp; redundancy TBD [PLA]"],
        ["Access", "Connector accessible at engine mount interface"],
        ["Failure mode if lost", "Loss of control → emergency shutdown / fuel cutoff"],
        ["Status", "Preliminary — not designed [PLA]"],
    ], size=6.6)

    header(ax, 0.6, 3.75, "INTERFACE IF-006 — COOLING BLEED (FLUID / THERMAL)")
    table(ax, 0.6, 3.45, [1.70, 5.20], 0.40, [
        ["Field", "Value / Requirement"],
        ["Connecting assemblies", "ENG-300 HP compressor ↔ ENG-500 turbine / ENG-400 RDE liner"],
        ["Interface type", "Fluid / thermal"],
        ["Functional requirement", "Compressor bleed air for turbine cooling and RDE liner cooling"],
        ["Flow requirement", "22% of compressor flow [P]"],
        ["Pressure / temperature", "Bleed pressure TBD [PLA]; coolant temperature TBD [PLA]"],
        ["Sealing / isolation", "Cooling circuit leakage paths TBD [PLA]"],
        ["Access", "Internal engine routing; not externally accessible"],
        ["Failure mode if lost", "Turbine overheating / liner thermal shock → hardware damage"],
        ["Status", "Preliminary — thermal design not completed [PLA]"],
    ], size=6.6)

    header(ax, 6.1, 7.15, "INTERFACE IF-007 — BOUNDARY SUMMARY")
    table(ax, 6.1, 6.85, [1.70, 4.20], 0.40, [
        ["Field", "Value / Requirement"],
        ["System boundary", "Engine = PRT-100…PRT-900 (see BOM-002)"],
        ["Excluded from engine", "Aircraft structure, fuel tanks, ground support, flight controls"],
        ["Included in engine", "Intake, fan, compressor, RDE, turbine, nozzle, mounts, fuel I/F, controls I/F"],
        ["Pressure containment", "RDE channel, compressor casing, turbine casing, nozzle"],
        ["Thermal boundary", "Gas path to 2,600 K [P]; metal to 1,350 K target [T]"],
        ["Mass boundary", "Propulsion dry mass ≤60 t [R]; ≈37 t [A]"],
        ["Status", "Preliminary — architecture only [P]"],
    ], size=6.6)

    save(fig, "ICD-001B_interface_control.png")
    fig.savefig("ICD-001B_interface_control.svg", facecolor=PAPER)

def bom_002():
    fig, ax = new_page("BOM-002 — ASSEMBLY-LEVEL BILL OF MATERIALS",
                       "ENG-000 · Parts list keyed to ASM-001 balloons",
                       "BOM-002 · REV A")
    cells = [
        ["Balloon", "Part ID", "Functional name", "Qty", "Material", "Maturity", "Interface ref"],
        ["①", "PRT-100", "Intake + nose bullet", "1", "Ti-6Al-4V skin", "Preliminary", "ENG-100"],
        ["②", "PRT-200", "Fan / LP spool", "1", "CFRP blades, Ti blisk", "Preliminary", "ENG-200"],
        ["③", "PRT-200", "Bypass duct", "1", "Steel / composite", "Preliminary", "ENG-200"],
        ["④", "PRT-300", "HP compressor", "1", "Ti-6Al-4V / Inco 718", "Preliminary", "ENG-300"],
        ["⑤", "PRT-400", "RDE combustor", "1", "SiC/SiC CMC liner [P]", "Conceptual", "ENG-400"],
        ["⑥", "PRT-500", "HP + LP turbine", "1", "Single-crystal + TBC", "Preliminary", "ENG-500"],
        ["⑦", "PRT-600", "CD nozzle + augmentor", "1", "Inco 718 + film cooling", "Preliminary", "ENG-600"],
        ["—", "PRT-700", "Structural + mounts", "1 set", "Ti-6Al-4V / steel", "Conceptual", "ENG-700"],
        ["—", "PRT-800", "Fuel interface", "1", "Stainless / Inco [E]", "Conceptual", "ENG-800"],
        ["—", "PRT-900", "Controls / sensors / electrical", "1", "Assembly", "Conceptual", "ENG-900"],
    ]
    table(ax, 0.6, 6.6, [0.75, 1.05, 2.90, 0.55, 1.90, 1.00, 1.05], 0.42, cells, size=6.8)

    ax.text(0.6, 3.30, "NOTES", fontsize=9.5, color=INK, ha="left", va="top", weight="bold",
            family="DejaVu Sans")
    notes = [
        "• QTY and material are preliminary; RDE combustor (⑤) maturity is conceptual — subscale demo only.",
        "• All part numbers map to PRT-100…PRT-900 individual drawings in this package.",
        "• Balloons ①–⑦ correspond to ASM-001 Section A-A and ASM-002 Exploded Assembly.",
        "• [P] = projection · [T] = target · [E] = estimate · [PLA] = placeholder.",
        "• Mass and center-of-gravity estimate: ≈37 t dry [A]; CG location TBD [PLA].",
        "• This BOM is for conceptual review only; not a procurement document.",
    ]
    yy = 3.00
    for n in notes:
        ax.text(0.6, yy, n, fontsize=6.8, color=INK, ha="left", va="top", family="DejaVu Sans")
        yy -= 0.28

    ax.text(0.6, 0.9, "CONCEPTUAL — NOT FOR MANUFACTURE — NOT FOR FLIGHT — NO SAFETY CASE",
            fontsize=7.5, color=INK, ha="left", va="bottom", weight="bold", family="DejaVu Sans")
    save(fig, "BOM-002_bill_of_materials.png")
    fig.savefig("BOM-002_bill_of_materials.svg", facecolor=PAPER)

if __name__ == "__main__":
    icd_001a()
    icd_001b()
    bom_002()
    print("ICD + BOM drawings done")