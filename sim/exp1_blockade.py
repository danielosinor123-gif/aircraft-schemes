"""Exp 1 - photon blockade: the microscopic interaction of the lattice.

(a) Single-site JC energy ladder: anharmonicity between the 0->1 and 1->2
    transitions is ~0.59 g (the number that makes blockade work).
(b) Driven, lossy cavity: steady-state g2(0) vs g/kappa crosses below 0.5 when
    g > kappa -> a second photon cannot enter the site (blockade).
"""
import json
from pathlib import Path

import numpy as np
import qutip as qt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from jch import jc_site

OUT = Path(__file__).parent
FIG = OUT / "figures"; FIG.mkdir(exist_ok=True)
RES = OUT / "results"; RES.mkdir(exist_ok=True)


def spectrum_anharmonicity(g=1.0, wc=100.0, wa=100.0, nphot=10):
    H, a, sm = jc_site(g, wc, wa, nphot)
    ev = np.sort(H.eigenenergies())
    # upper polariton branch: E_{n,+} = n*wc + g*sqrt(n)  ->  0, wc+g, 2wc+sqrt(2)g
    e0, e1p, e2p = ev[0], ev[2], ev[4]
    w01 = e1p - e0
    w12 = e2p - e1p
    anharm = abs(w12 - w01)
    return {"g": g, "w01": float(w01), "w12": float(w12),
            "anharmonicity": float(anharm), "expected_0.59g": float(0.586 * g)}


def blockade_g2(kappa=1.0, gamma=0.01, eps=0.5, nphot=10, g_list=(0.2, 0.5, 1.0, 2.0, 4.0, 6.0)):
    """Drive a lossy JC cavity on the |1,+> polariton (wc=wa=-g in the drive frame,
    so the single-photon transition is resonant but the two-photon state is detuned
    by ~0.41 g). Return g2(0) for each g/kappa."""
    rows = []
    for g in g_list:
        H, a, sm = jc_site(g, -g, -g, nphot)
        H = H + eps * (a + a.dag())
        c_ops = [np.sqrt(kappa) * a, np.sqrt(gamma) * sm]
        ss = qt.steadystate(H, c_ops)
        n = qt.expect(a.dag() * a, ss)
        g2 = qt.expect(a.dag() * a.dag() * a * a, ss) / n**2 if n > 1e-12 else float("nan")
        rows.append({"g_over_kappa": g / kappa, "g2_0": float(g2), "n": float(n)})
        print(f"  g/kappa={g / kappa:4.1f}  <n>={n:6.3f}  g2(0)={g2:.4f}")
    return rows


def run():
    print("exp1a: JC ladder anharmonicity")
    spec = spectrum_anharmonicity()
    print(f"  w01={spec['w01']:.4f}  w12={spec['w12']:.4f}  "
          f"anharmonicity={spec['anharmonicity']:.4f} (expected {spec['expected_0.59g']:.4f})")

    print("exp1b: blockade g2(0) vs g/kappa")
    rows = blockade_g2()

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot([r["g_over_kappa"] for r in rows], [r["g2_0"] for r in rows], "o-")
    ax.axhline(0.5, color="r", ls="--", label="blockade threshold g2(0)=0.5")
    ax.set_xlabel("g / kappa")
    ax.set_ylabel("g2(0)")
    ax.set_title("Photon blockade: g2(0) < 0.5 when g > kappa")
    ax.legend(); ax.grid(alpha=0.3)
    fig.savefig(FIG / "exp1_blockade.png", dpi=120, bbox_inches="tight")

    out = {"spectrum": spec, "g2_vs_g_over_kappa": rows}
    (RES / "exp1_blockade.json").write_text(json.dumps(out, indent=2))
    print(f"saved {FIG / 'exp1_blockade.png'} and {RES / 'exp1_blockade.json'}")
    return out


if __name__ == "__main__":
    run()
