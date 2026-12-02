"""Exp 4 - photon Mott transition in the lattice (Bose-Hubbard on the cavity array).

In the dispersive regime the atom-dressed cavities act as a Bose-Hubbard lattice:
    H = -J sum_<ij> a_i^dag a_j + (U/2) sum_i n_i(n_i-1) - mu sum_i n_i
Sweep chemical potential mu at fixed U/J and watch the mean density: for large U/J
it locks into integer-filling plateaus (Mott insulator, gapped -> protected
storage); for small U/J it rises smoothly (superfluid). This is the spec's
"Mott phase = passive immunity" claim, demonstrated numerically.

Small ring, exact diagonalization -> fast.
"""
import json
from pathlib import Path

import numpy as np
import qutip as qt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).parent
FIG = OUT / "figures"; FIG.mkdir(exist_ok=True)
RES = OUT / "results"; RES.mkdir(exist_ok=True)


def bh_ring(N, nphot, J, U, mu):
    """Bose-Hubbard ring: N sites, Fock cutoff nphot per site."""
    a = qt.destroy(nphot)
    num = a.dag() * a
    ops = [qt.tensor([a if i == j else qt.qeye(nphot) for j in range(N)]) for i in range(N)]
    nums = [qt.tensor([num if i == j else qt.qeye(nphot) for j in range(N)]) for i in range(N)]
    H = 0
    for i in range(N):
        j = (i + 1) % N
        H = H - J * (ops[i].dag() * ops[j] + ops[j].dag() * ops[i])
        H = H + 0.5 * U * (nums[i] @ nums[i] - nums[i])  # (U/2) n(n-1)
        H = H - mu * nums[i]
    return H, nums


def density_vs_mu(N=4, nphot=4, J=1.0, U_over_J_list=(0.2, 1.0, 5.0, 20.0)):
    """Sweep mu in units of U (x-axis = mu/U) so all curves cover the n=0..3 lobes."""
    x = np.linspace(0, 3.2, 65)  # mu/U
    curves = {}
    for UJ in U_over_J_list:
        U = UJ * J
        dens = []
        for xu in x:
            mu = xu * U
            H, nums = bh_ring(N, nphot, J, U, mu)
            evals, evecs = H.eigenstates()
            gs = evecs[0]
            n_tot = sum(qt.expect(n, gs) for n in nums)
            dens.append(n_tot / N)
        curves[f"U/J={UJ:g}"] = np.array(dens)
    return x, curves


def run():
    x, curves = density_vs_mu()
    fig, ax = plt.subplots(figsize=(7, 5))
    for label, dens in curves.items():
        ax.plot(x, dens, "o-", ms=3, label=label)
    ax.set_xlabel("chemical potential mu / U")
    ax.set_ylabel("mean photon density <n> per site")
    ax.set_title("Mott transition: density plateaus at integer filling for large U/J")
    ax.legend(); ax.grid(alpha=0.3)
    fig.savefig(FIG / "exp4_mott.png", dpi=120, bbox_inches="tight")

    # plateau check for the largest U/J: density mid-lobe (mu/U = 0.5, 1.5, 2.5)
    uj20 = curves["U/J=20"]
    mid_lobe = [float(uj20[np.argmin(abs(x - v))]) for v in (0.5, 1.5, 2.5)]
    out = {"x_mu_over_U": x.tolist(), "curves": {k: v.tolist() for k, v in curves.items()},
           "U/J=20 mid-lobe densities (expect ~1, 2, 3)": mid_lobe}
    (RES / "exp4_mott.json").write_text(json.dumps(out))
    print(f"saved {FIG / 'exp4_mott.png'} and {RES / 'exp4_mott.json'}")
    print("U/J=20 mid-lobe densities at mu/U = 0.5, 1.5, 2.5:",
          [round(v, 3) for v in mid_lobe], "(expect ~1, 2, 3 = Mott plateaus)")
    return out


if __name__ == "__main__":
    run()
