"""Exp 5 - compiled blockade-CZ benchmark.

Our concept's entangling gate is a blockade CZ. On IBM it compiles to native
CZ/ECR. Run a CZ-heavy random circuit (the shape our compiled circuits would
take) and compare the output distribution to an ideal Aer run -> total
variation distance = effective 2q-gate error under load (crosstalk included).

Budget row calibrated: entangling-gate Pauli error (the blockade-CZ analog).
"""
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

from common import already_done, get_backend, get_service, run_circuits, save_json

N = 8
DEPTH = 10
SHOTS = 4096


def cz_benchmark_circuit(seed=3):
    rng = np.random.default_rng(seed)
    qc = QuantumCircuit(N, N)
    for _ in range(DEPTH):
        for q in range(N):
            qc.rx(float(rng.uniform(0, np.pi)), q)
            qc.ry(float(rng.uniform(0, np.pi)), q)
        for q in range(0, N - 1, 2):
            qc.cz(q, q + 1)
        for q in range(1, N - 1, 2):
            qc.cz(q, q + 1)
    qc.measure(range(N), range(N))
    return qc


def tvd(p, q):
    keys = set(p) | set(q)
    return 0.5 * sum(abs(p.get(k, 0) - q.get(k, 0)) for k in keys)


def run(backend):
    if already_done("exp5_cz_benchmark"):
        print("  already done, skipping (FORCE=1 to rerun)")
        return 0.0
    qc = cz_benchmark_circuit()
    counts_hw, est = run_circuits(backend, [qc], SHOTS, "exp5 CZ benchmark (hw)")
    counts_hw = counts_hw[0]

    sim = AerSimulator()
    ideal = sim.run(transpile(qc, sim, optimization_level=1), shots=SHOTS).result().get_counts()

    ph = {k: v / sum(counts_hw.values()) for k, v in counts_hw.items()}
    pi = {k: v / sum(ideal.values()) for k, v in ideal.items()}
    d = tvd(ph, pi)
    out = {"tvd_vs_ideal": d, "shots": SHOTS, "depth": DEPTH,
           "approx_effective_2q_error_per_layer": d / DEPTH}
    save_json("exp5_cz_benchmark", out)
    print(f"  TVD vs ideal = {d:.4f} over depth {DEPTH} -> ~{d / DEPTH:.4f}/layer")
    return est


if __name__ == "__main__":
    run(get_backend(get_service()))
