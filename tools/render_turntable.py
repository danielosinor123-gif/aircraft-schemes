"""Render a labeled turntable GIF from the KESTREL-X1 STL (scheme render).

Reads schemes/kestrel-x1/kestrel-x1.stl (binary STL), rotates around z with a
fixed pitch, orthographic projection, painter's-algorithm shading, and draws
labels with leader lines to 3-D anchor points. Writes view-turntable.gif.

This is a RENDER OF THE MODEL (same source as the committed view-*.svg), not an
AI-generated image. Run with the cadquery venv:
    /mnt/c/cad-playground/venv/bin/python tools/render_turntable.py
"""
import math
import struct
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
SCHEME = HERE.parent / "schemes" / "kestrel-x1"
STL = SCHEME / "kestrel-x1.stl"
OUT = SCHEME / "view-turntable.gif"

W, H = 760, 560
N_FRAMES = 40
PITCH = math.radians(18.0)

# 3-D anchor points for labels — coordinates from geom.py / model.py (meters):
# x longitudinal (nose -x, tail +x), y span, z up. Wing sits at z=0.
LABELS = [
    ("nose", (-20.0, 0.0, 0.0), (10, 40)),
    ("double-bubble fuselage", (0.0, 0.0, 1.7), (10, 90)),
    ("truss strut", (-2.5, 3.7, -0.75), (10, 140)),          # mid of STRUT_ROOT->STRUT_TIP
    ("truss-braced wing, 35 m span", (0.15, 16.5, 0.0), (W - 265, 40)),
    ("14 DEP wake-filling fans (TE)", (1.5, 9.0, 0.0), (W - 285, 90)),  # fan at te_x(9)-0.3
    ("morphing TE (KESTREL-TE law)", (1.37, 13.0, 0.0), (W - 290, 150)),
    ("aft BLI fan", (19.0, 0.0, 0.3), (W - 240, 220)),
    ("T-tail", (17.8, 0.0, 3.5), (W - 215, 300)),
]


def load_stl(path):
    data = path.read_bytes()
    # binary STL: 80-byte header, uint32 count, then 50 bytes per tri
    (n,) = struct.unpack("<I", data[80:84])
    tris = np.frombuffer(data[84:84 + 50 * n], dtype=np.uint8).reshape(n, 50)
    f = tris[:, 12:48].copy().view("<f4").reshape(n, 3, 3)  # vertices
    normals = tris[:, 0:12].copy().view("<f4").reshape(n, 3)
    return f.astype(np.float64), normals.astype(np.float64)


def render_frame(tris, normals, theta, centroid, scale, cx, cy):
    c, s = math.cos(theta), math.sin(theta)
    cp, sp = math.cos(PITCH), math.sin(PITCH)
    v = tris - centroid
    x1 = v[:, :, 0] * c - v[:, :, 1] * s
    y1 = v[:, :, 0] * s + v[:, :, 1] * c
    z1 = v[:, :, 2]
    # pitch around screen-x axis: screen up = z', depth = y'
    z2 = y1 * sp + z1 * cp
    y2 = y1 * cp - z1 * sp
    sx = cx + scale * x1
    sy = cy - scale * z2
    depth = y2.mean(axis=1)
    # camera looks from +y toward origin: larger y2 = closer -> draw far (small y2) first
    order = np.argsort(depth)
    # lighting
    n = normals.copy()
    nx = n[:, 0] * c - n[:, 1] * s
    ny = n[:, 0] * s + n[:, 1] * c
    nz = n[:, 2]
    light = np.array([-0.35, 0.75, 0.55])
    light = light / np.linalg.norm(light)
    # two-sided lighting: STL winding isn't guaranteed, so use |dot|
    shade = 0.38 + 0.62 * np.abs(nx * light[0] + ny * light[1] + nz * light[2])
    base = np.array([126, 158, 198])
    img = Image.new("RGB", (W, H), (245, 247, 250))
    dr = ImageDraw.Draw(img)
    dr.rectangle([0, 0, W, 26], fill=(30, 41, 59))
    dr.text((8, 5), "KESTREL-X1 — labeled turntable (render of kestrel-x1.stl, scheme model, 2026-11-28)",
            fill=(255, 255, 255))
    for i in order:
        col = tuple(int(min(255, base[k] * shade[i])) for k in range(3))
        pts = [(sx[i, j], sy[i, j]) for j in range(3)]
        dr.polygon(pts, fill=col)  # no outline: facet edges are ~2 px, outlines would dominate
    # labels
    def project(p):
        p = np.array(p) - centroid
        x1 = p[0] * c - p[1] * s
        y1 = p[0] * s + p[1] * c
        z2 = y1 * sp + p[2] * cp
        return cx + scale * x1, cy - scale * z2
    for name, anchor, (lx, ly) in LABELS:
        ax, ay = project(anchor)
        dr.line([(lx + 4, ly + 8), (ax, ay)], fill=(200, 60, 40), width=2)
        dr.ellipse([ax - 3, ay - 3, ax + 3, ay + 3], fill=(200, 60, 40))
        dr.text((lx, ly), name, fill=(15, 23, 42))
    return img


def main():
    tris, normals = load_stl(STL)
    print(f"loaded {len(tris)} triangles from {STL.name}")
    allv = tris.reshape(-1, 3)
    centroid = allv.mean(axis=0)
    span = (allv.max(axis=0) - allv.min(axis=0)).max()
    scale = min(W, H) * 0.56 / span
    cx, cy = W // 2, H // 2 + 12
    frames = []
    for k in range(N_FRAMES):
        theta = 2.0 * math.pi * k / N_FRAMES
        frames.append(render_frame(tris, normals, theta, centroid, scale, cx, cy))
        if k % 10 == 0:
            print(f"frame {k}/{N_FRAMES}")
    frames[0].save(OUT, save_all=True, append_images=frames[1:], duration=90, loop=0, optimize=True)
    print("wrote", OUT, f"({OUT.stat().st_size / 1e6:.1f} MB, {N_FRAMES} frames)")


if __name__ == "__main__":
    main()
