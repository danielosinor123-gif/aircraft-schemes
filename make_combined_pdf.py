"""Combine all MX-T-DE-0001 conceptual design drawings into one multi-page PDF.
Excludes the old overlapping ICD-001 (superseded by ICD-001A/ICD-001B).
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from PIL import Image
import os

WORK = r"C:\Users\OSINOR TRILLIONS\aircraft-schemes-workspace"
OUT  = r"C:\Users\OSINOR TRILLIONS\Downloads\MX-T-DE-0001_Conceptual_Design_Package.pdf"

# Ordered list of (drawing_id, title, filename)
DRAWINGS = [
    ("PRT-100",  "Intake + Nose Bullet",                    "PRT-100_intake.png"),
    ("PRT-200",  "Fan / LP Spool + Bypass Duct",           "PRT-200_fan_bypass.png"),
    ("PRT-300",  "HP Compressor",                          "PRT-300_hp_compressor.png"),
    ("PRT-400",  "Rotating-Detonation Combustor",          "PRT-400_rde_combustor.png"),
    ("PRT-500",  "HP + LP Turbine",                        "PRT-500_turbine.png"),
    ("PRT-600",  "CD Nozzle + Augmentor",                  "PRT-600_nozzle.png"),
    ("PRT-700",  "Structural + Mounts",                    "PRT-700_mounts.png"),
    ("PRT-800",  "Fuel Interface",                         "PRT-800_fuel.png"),
    ("PRT-900",  "Controls, Sensors, Electrical",          "PRT-900_controls.png"),
    ("ASM-001",  "Overall Assembly — Section A-A",         "ASM-001_assembly.png"),
    ("ASM-002",  "Exploded Assembly View",                 "ASM-002_exploded.png"),
    ("SEC-B",    "Transverse Section B-B (RDE channel)",   "SEC-B_transverse.png"),
    ("FLOW-001", "Flow Schematic",                         "FLOW-001_flow_schematic.png"),
    ("INT-001",  "Mounting & Installation Interface",      "INT-001_mounting.png"),
    ("ICD-001A", "Interface Control Tables (1 of 2)",      "ICD-001A_interface_control.png"),
    ("ICD-001B", "Interface Control Tables (2 of 2)",      "ICD-001B_interface_control.png"),
    ("BOM-002",  "Assembly-Level Bill of Materials",       "BOM-002_bill_of_materials.png"),
]

COVER_TITLE = "MX-T-DE-0001 — CONCEPTUAL DESIGN PACKAGE"
COVER_SUB   = ("Detonation-Pressure-Gain Core — Max-Thrust Low-Bypass Augmented Turbofan\n"
               "Document: MX-T-DE-0001-CDP  ·  Rev A  ·  2026-11-29\n"
               "CONCEPTUAL RESEARCH ARTIFACT — NOT FOR MANUFACTURE — NOT FOR FLIGHT — NO SAFETY CASE")

def cover_page(pdf):
    fig = plt.figure(figsize=(11, 8.5))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 11); ax.set_ylim(0, 8.5); ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 11, 8.5, fc="white", ec="none", zorder=0))
    ax.add_patch(plt.Rectangle((0.5, 0.5), 10, 7.5, fc="none", ec="#171a21", lw=1.6, zorder=1))
    ax.text(5.5, 6.2, COVER_TITLE, fontsize=17, color="#171a21", ha="center", va="center",
            weight="bold", family="DejaVu Sans")
    ax.text(5.5, 5.2, COVER_SUB.split("\n")[1], fontsize=11, color="#171a21", ha="center", va="center",
            family="DejaVu Sans")
    ax.text(5.5, 4.9, COVER_SUB.split("\n")[2], fontsize=9, color="#b73a3a", ha="center", va="center",
            weight="bold", family="DejaVu Sans")
    ax.text(5.5, 3.9, "Contents", fontsize=13, color="#171a21", ha="center", va="center", weight="bold")
    # two-column contents list
    left  = DRAWINGS[:9]
    right = DRAWINGS[9:]
    yy = 3.45
    for (dl, dlr, _), (dr, drr, _) in zip(left, right):
        ax.text(2.2, yy, f"{dl} — {dlr}", fontsize=8.5, color="#171a21",
                ha="left", va="center", family="DejaVu Sans")
        ax.text(8.2, yy, f"{dr} — {drr}", fontsize=8.5, color="#171a21",
                ha="left", va="center", family="DejaVu Sans")
        yy -= 0.26
    ax.text(0.7, 0.7, "All dimensions in mm unless noted. [F]=fixed [T]=target [E]=estimate [PLA]=placeholder "
                      "[P]=projection [D]=derived [A]=analogy.", fontsize=7, color="#8a94a6",
            ha="left", va="bottom", family="DejaVu Sans")
    ax.text(0.7, 0.5, "This is a conceptual engineering design package intended for professional review and "
                      "feasibility assessment. It is not a fabrication, assembly, ignition, or operating procedure.",
            fontsize=7, color="#8a94a6", ha="left", va="bottom", family="DejaVu Sans")
    pdf.savefig(fig)
    plt.close(fig)

def drawing_page(dwg_id, title, filename):
    fig = plt.figure(figsize=(11, 8.5))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 11); ax.set_ylim(0, 8.5); ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 11, 8.5, fc="white", ec="none", zorder=0))
    img_path = os.path.join(WORK, filename)
    if not os.path.exists(img_path):
        ax.text(5.5, 4.25, f"IMAGE NOT FOUND: {filename}", fontsize=12, color="#b73a3a",
                ha="center", va="center", family="DejaVu Sans")
        pdf.savefig(fig); plt.close(fig); return
    img = Image.open(img_path)
    iw, ih = img.size
    # fit to 10 x 7.0 area centered
    box_w, box_h = 10.0, 7.0
    scale = min(box_w / iw, box_h / ih)
    dw, dh = iw * scale, ih * scale
    x0 = (11 - dw) / 2
    y0 = (8.5 - dh) / 2
    ax.imshow(img, extent=[x0, x0 + dw, y0, y0 + dh], aspect="auto", zorder=2)
    # header band
    ax.add_patch(plt.Rectangle((0, 8.05), 11, 0.45, fc="#171a21", ec="none", zorder=3))
    ax.text(0.6, 8.275, f"{dwg_id} — {title}", fontsize=11, color="white",
            ha="left", va="center", weight="bold", family="DejaVu Sans", zorder=4)
    ax.text(10.4, 8.275, "REV A", fontsize=9, color="#b7c1d0",
            ha="right", va="center", family="DejaVu Sans", zorder=4)
    ax.text(0.6, 0.25, "CONCEPTUAL — NOT FOR MANUFACTURE — NOT FOR FLIGHT — NO SAFETY CASE",
            fontsize=7, color="#8a94a6", ha="left", va="bottom", family="DejaVu Sans", zorder=4)
    pdf.savefig(fig)
    plt.close(fig)

pdf = PdfPages(OUT)
cover_page(pdf)
for dwg_id, title, fname in DRAWINGS:
    drawing_page(dwg_id, title, fname)
pdf.close()
print("saved", OUT)
print("pages:", 1 + len(DRAWINGS))