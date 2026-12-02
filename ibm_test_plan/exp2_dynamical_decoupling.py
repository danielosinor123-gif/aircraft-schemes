"""Exp 2 - the IBM analog of the "immunity by spectral selectivity" claim.

Our concept's claim: errors come only from noise overlapping your transitions
(gaps/sweet spots/window). On a transmon, the analog is dynamical decoupling:
pulses refocus LOW-FREQUENCY noise, leaving only high-frequency noise.
Compare T2 of a bare spin echo vs XY8 -> the suppression factor quantifies how
much of the error budget lives at low frequency (and is therefore removable).
"""
import numpy as np
from qiskit import QuantumCircuit

from common import already_done, bit_of, get_backend, get_service, run_circuits, save_json

NQUBITS = 4
DELAYS_US = list(range(10, 170, 20))  # 8 points
SHOTS = 512


def build(variant, delays):
    """variant: 'echo' (H - d/2 - X - d/2 - H) or 'xy8'."""
    circs = []
    for d in delays:
        qc = QuantumCircuit(NQUBITS, NQUBITS)
        for q in range(NQUBITS):
            qc.h(q)
        if variant == "echo":
            for q in range(NQUBITS):
                qc.delay(d / 2, q, unit="us")
                qc.x(q)
                qc.delay(d / 2, q, unit="us")
        else:  # xy8: 8 pulses, 8 segments of d/8
            for q in range(NQUBITS):
                for k in range(8):
                    qc.delay(d / 8, q, unit="us")
                    if k % 2 == 0:
                        qc.x(q)
                    else:
                        qc.y(q)
                qc.delay(d / 8, q, unit="us")
        for q in range(NQUBITS):
            qc.h(q)
        qc.measure(range(NQUBITS), range(NQUBITS))
        circs.append(qc)
    return circs


def fit_t2(delays, p0_per_qubit):
    """p0(t) = 0.5 + A*exp(-t/T2)."""
    t2 = {}
    for q, p0 in enumerate(p0_per_qubit):
        p0 = np.clip(np.array(p0), 1e-4, 0.999)
        y = np.log(np.abs(p0 - 0.5))
        slope, _ = np.polyfit(delays, y, 1)
        t2[str(q)] = float(-1.0 / slope) if slope < 0 else None
    return t2


def run(backend):
    if already_done("exp2_dynamical_decoupling"):
        print("  already done, skipping (FORCE=1 to rerun)")
        return 0.0
    delays = np.array(DELAYS_US, float)
    res = {}
    est = 0.0
    for variant in ["echo", "xy8"]:
        counts, e = run_circuits(backend, build(variant, DELAYS_US), SHOTS, f"exp2 {variant}")
        est += e
        p0 = [[], [], [], []]
        for c in counts:
            n = sum(c.values())
            for q in range(NQUBITS):
                p0[q].append(1.0 - sum(k * bit_of(b, q) for b, k in c.items()) / n)
        res[variant] = fit_t2(delays, p0)

    ratio = []
    for q in range(NQUBITS):
        a, b = res["echo"].get(str(q)), res["xy8"].get(str(q))
        if a and b:
            ratio.append(b / a)
    out = {"t2_echo_us": res["echo"], "t2_xy8_us": res["xy8"],
           "median_t2_echo_us": float(np.median([v for v in res["echo"].values() if v])),
           "median_t2_xy8_us": float(np.median([v for v in res["xy8"].values() if v])),
           "median_suppression_xy8_over_echo": float(np.median(ratio)) if ratio else None}
    save_json("exp2_dynamical_decoupling", out)
    print(f"  T2 echo = {out['median_t2_echo_us']:.1f} us, T2 XY8 = {out['median_t2_xy8_us']:.1f} us, "
          f"suppression = {out['median_suppression_xy8_over_echo']}")
    return est


if __name__ == "__main__":
    run(get_backend(get_service()))
