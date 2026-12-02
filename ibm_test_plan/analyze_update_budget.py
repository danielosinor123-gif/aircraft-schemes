"""Analyze results and drop the measured numbers back into the concept's noise budget.

Reads results/*.json and prints an updated budget table, plus a logical-error
scaling plot p_L(d) for the surface code using the measured physical error.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import RESULTS, load_json


def main():
    tgt = load_json("target_errors")
    gates = tgt["gates"]
    g1 = gates.get("sx", {}).get("median", gates.get("x", {}).get("median"))
    g2 = gates.get("ecr", {}).get("median", gates.get("cz", {}).get("median"))
    ro = gates.get("measure", {}).get("median")
    print("== measured (IBM target, free) ==")
    print(f"  1q gate err (sx) : {g1:.2e}" if g1 else "  1q: n/a")
    print(f"  2q gate err      : {g2:.2e}" if g2 else "  2q: n/a")
    print(f"  readout err      : {ro:.2e}" if ro else "  readout: n/a")

    try:
        e1 = load_json("exp1_noise_characterization")
        print(f"  measured T1      : {e1['median_t1_us']:.1f} us")
        print(f"  measured readout : {e1['median_readout_err']:.4f}")
    except FileNotFoundError:
        pass
    try:
        e2 = load_json("exp2_dynamical_decoupling")
        print(f"  T2 echo vs XY8   : {e2['median_t2_echo_us']:.1f} us -> {e2['median_t2_xy8_us']:.1f} us "
              f"(x{e2['median_suppression_xy8_over_echo']:.2f})")
    except FileNotFoundError:
        pass
    try:
        e3 = load_json("exp3_repetition_code")
        print("  repetition code logical error rates:", {k: round(v["logical_error_rate"], 5) for k, v in e3.items()})
    except FileNotFoundError:
        pass
    try:
        e4 = load_json("exp4_cluster_mbqc")
        print(f"  teleport fidelity: {e4['teleport_fidelity']:.4f}, cluster fidelity: {e4['cluster_fidelity']:.4f}")
    except FileNotFoundError:
        pass
    try:
        e5 = load_json("exp5_cz_benchmark")
        print(f"  CZ-heavy TVD vs ideal: {e5['tvd_vs_ideal']:.4f}")
    except FileNotFoundError:
        pass

    # Updated budget rows + surface-code scaling using the measured 2q error.
    p_round = min(0.5, max(4 * (g2 or 1e-2), (ro or 1e-2)))  # ~4 entangling gates/round + readout
    print(f"\n== updated budget: per-round physical p ~= {p_round:.2e} (from measured 2q/readout) ==")
    print("  erasure row: platform-specific (photon loss in OUR cavities, kappa*t_round) - not measurable on IBM")
    print("  thermal/RF row: ~0 at the optical window in our concept; here, DD suppression above shows the analog")

    def p_logical(d, p, p_th):
        # phenomenological surface-code scaling, capped at 1 (above threshold p_L saturates)
        return min(1.0, 0.1 * d * (p / p_th) ** ((d + 1) / 2))

    ds = np.arange(3, 26, 2)
    plt.figure(figsize=(7, 5))
    for p, label in [(p_round, f"measured p={p_round:.1e}"),
                     (1e-3, "p=1e-3"), (1e-2, "p=1e-2"),
                     (2e-2, "p=2e-2 (erasure-dominated, our budget)")]:
        for p_th, ls in [(0.0103, "-"), (0.4, "--")]:
            plt.semilogy(ds, [p_logical(d, p, p_th) for d in ds], ls,
                         label=f"{label}, p_th={p_th}")
    plt.xlabel("code distance d")
    plt.ylabel("logical error per round p_L")
    plt.title("Surface-code scaling with measured IBM noise (concept budget update)")
    plt.legend(fontsize=7)
    plt.grid(True, which="both", alpha=0.3)
    out = RESULTS / "budget_scaling.png"
    plt.savefig(out, dpi=120, bbox_inches="tight")
    print(f"saved {out}")

    print("\n p_L(d) with measured p (p_th=1.03%):")
    for d in [5, 9, 13, 17, 21, 25]:
        print(f"  d={d:2d}: {p_logical(d, p_round, 0.0103):.2e}")


if __name__ == "__main__":
    main()
