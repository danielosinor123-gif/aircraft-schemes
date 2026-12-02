"""Exp 2 - photonic band structure + band-gap defect mode (numpy only).

A ring of N coupled cavities has band E(k) = -2J cos(k). Pull one cavity out of
resonance by delta >> J and a localized defect mode splits off OUTSIDE the band -
the photonic analogue of the band-gap protection layer: the mode cannot radiate
into the lattice because there are no propagating states at its frequency.
"""
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).parent
FIG = OUT / "figures"; FIG.mkdir(exist_ok=True)
RES = OUT / "results"; RES.mkdir(exist_ok=True)


def hopping_ring(N, J):
    H = np.zeros((N, N))
    for i in range(N):
        j = (i + 1) % N
        H[i, j] = H[j, i] = -J
    return H


def run(N=24, J=1.0, delta=8.0, defect_site=7):
    H = hopping_ring(N, J)
    evals, evecs = np.linalg.eigh(H)
    band = (-2 * J, 2 * J)

    Hd = H.copy()
    Hd[defect_site, defect_site] += delta
    evals_d, evecs_d = np.linalg.eigh(Hd)
    # defect mode: eigenvalue outside the band
    outside = [k for k, e in enumerate(evals_d) if not (band[0] - 1e-9 <= e <= band[1] + 1e-9)]
    defect = {"energy": float(evals_d[outside[0]]),
              "ipr": float(np.sum(np.abs(evecs_d[:, outside[0]]) ** 4)),
              "weight_on_defect_site": float(abs(evecs_d[defect_site, outside[0]]) ** 2)}

    ks = np.arange(N) * 2 * np.pi / N
    print(f"band: [{evals.min():.3f}, {evals.max():.3f}] (theory [-2J, 2J] = [-2, 2])")
    print(f"defect mode: E={defect['energy']:.3f} (outside band), "
          f"IPR={defect['ipr']:.3f} (1/N={1 / N:.3f} = delocalized), "
          f"weight on defect site={defect['weight_on_defect_site']:.3f}")

    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    axes[0].plot(ks, np.sort(evals), "o", label="clean ring")
    axes[0].plot(ks, np.sort(evals_d), ".", alpha=0.5, label="with defect")
    axes[0].axhline(defect["energy"], color="r", ls="--", label="defect mode (in the gap)")
    axes[0].axhspan(band[0], band[1], color="gray", alpha=0.15, label="band")
    axes[0].set_xlabel("k"); axes[0].set_ylabel("E"); axes[0].legend(fontsize=8)
    axes[0].set_title("Band structure + defect mode outside the band")
    axes[1].plot(range(N), np.abs(evecs_d[:, outside[0]]) ** 2, "o-")
    axes[1].set_xlabel("site"); axes[1].set_ylabel("|psi|^2")
    axes[1].set_title("Defect mode is localized on the defect site")
    fig.tight_layout()
    fig.savefig(FIG / "exp2_band.png", dpi=120, bbox_inches="tight")

    out = {"N": N, "J": J, "band": [float(evals.min()), float(evals.max())],
           "theory_band": [-2 * J, 2 * J], "defect": defect}
    (RES / "exp2_band.json").write_text(json.dumps(out, indent=2))
    print(f"saved {FIG / 'exp2_band.png'} and {RES / 'exp2_band.json'}")
    return out


if __name__ == "__main__":
    run()
