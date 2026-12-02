"""Exp 1 - validate IBM-calibrated errors with a short hardware run.

Budget rows calibrated here: single-qubit decay (T1) and readout error.
(Full per-gate error table is dumped for free from backend.target in run_all.)
"""
import numpy as np
from qiskit import QuantumCircuit

from common import already_done, bit_of, get_backend, get_service, run_circuits, save_json

NQUBITS = 6
DELAYS_US = list(range(0, 260, 20))  # 13 points
SHOTS = 1024


def build_t1(delays):
    circs = []
    for t in delays:
        qc = QuantumCircuit(NQUBITS, NQUBITS)
        for q in range(NQUBITS):
            qc.x(q)
            qc.delay(t, q, unit="us")
        qc.measure(range(NQUBITS), range(NQUBITS))
        circs.append(qc)
    return circs


def build_readout_cal():
    qc0 = QuantumCircuit(NQUBITS, NQUBITS)
    qc0.measure(range(NQUBITS), range(NQUBITS))
    qc1 = QuantumCircuit(NQUBITS, NQUBITS)
    for q in range(NQUBITS):
        qc1.x(q)
    qc1.measure(range(NQUBITS), range(NQUBITS))
    return [qc0, qc1]


def fit_t1(delays, p1_per_qubit):
    """p1(t) = 0.5 + A*exp(-t/T1); fit per qubit, return T1 in us."""
    t1 = {}
    for q, p1 in enumerate(p1_per_qubit):
        p1 = np.clip(np.array(p1), 1e-4, 0.999)
        y = np.log(np.abs(p1 - 0.5))
        slope, _ = np.polyfit(delays, y, 1)
        t1[str(q)] = float(-1.0 / slope) if slope < 0 else None
    return t1


def run(backend):
    if already_done("exp1_noise_characterization"):
        print("  already done, skipping (FORCE=1 to rerun)")
        return 0.0
    counts_t1, est1 = run_circuits(backend, build_t1(DELAYS_US), SHOTS, "exp1 T1")
    counts_ro, est2 = run_circuits(backend, build_readout_cal(), SHOTS * 4, "exp1 readout")

    # T1: fraction of '1' per qubit per delay
    p1 = [[], [], [], [], [], []]
    for counts, _t in zip(counts_t1, DELAYS_US):
        n = sum(counts.values())
        for q in range(NQUBITS):
            p1[q].append(sum(c * bit_of(b, q) for b, c in counts.items()) / n)
    t1 = fit_t1(np.array(DELAYS_US, float), p1)

    # Readout error: P(1|prep 0) and P(0|prep 1)
    c0, c1 = counts_ro
    n0, n1 = sum(c0.values()), sum(c1.values())
    ro = {}
    for q in range(NQUBITS):
        e0 = sum(c * bit_of(b, q) for b, c in c0.items()) / n0
        e1 = 1.0 - sum(c * bit_of(b, q) for b, c in c1.items()) / n1
        ro[str(q)] = {"err_given_0": e0, "err_given_1": e1, "avg": 0.5 * (e0 + e1)}

    out = {"t1_us": t1, "readout": ro,
           "median_t1_us": float(np.median([v for v in t1.values() if v])),
           "median_readout_err": float(np.median([v["avg"] for v in ro.values()]))}
    save_json("exp1_noise_characterization", out)
    print(f"  median T1 = {out['median_t1_us']:.1f} us, median readout err = {out['median_readout_err']:.4f}")
    return est1 + est2


if __name__ == "__main__":
    run(get_backend(get_service()))
