"""Exp 4 - measurement-based computation demo (the cluster-state half of the hybrid paradigm).

Two demos, both all-measurement driven:
  a) One-bit teleportation: |psi> on q0, Bell pair (q1,q2), CZ(q0,q1), X-measure
     q0 and q1, classical Pauli frame on q2 -> verify via light tomography.
  b) 6-qubit 1D cluster state: prepare, measure stabilizers K_i = Z_{i-1} X_i Z_{i+1}.

Budget rows calibrated: entangling-gate fidelity in a resource state, and
measurement fidelity (feeds the feedforward/readout row).
"""
import numpy as np
from qiskit import QuantumCircuit

from common import already_done, bit_of, get_backend, get_service, run_circuits, save_json

THETA = 0.7
SHOTS = 4096
CLUSTER_N = 6


def teleport_circuit(measure_basis):
    qc = QuantumCircuit(3, 3)
    qc.ry(THETA, 0)
    qc.h(1)
    qc.cx(1, 2)          # Bell pair (q1, q2)
    qc.cx(0, 1)          # entangle input with q1
    qc.h(0)
    qc.measure(0, 0)     # X-basis measurement
    qc.h(1)
    qc.measure(1, 1)     # X-basis measurement
    if measure_basis == "X":
        qc.h(2)
    elif measure_basis == "Y":
        qc.sdg(2)
        qc.h(2)
    qc.measure(2, 2)
    return qc


def cluster_stabilizer_circuit(i):
    qc = QuantumCircuit(CLUSTER_N, CLUSTER_N)
    for q in range(CLUSTER_N):
        qc.h(q)
    for q in range(CLUSTER_N - 1):
        qc.cz(q, q + 1)
    qc.h(i)  # measure X_i (Z on the rest by default)
    qc.measure(range(CLUSTER_N), range(CLUSTER_N))
    return qc


def run(backend):
    if already_done("exp4_cluster_mbqc"):
        print("  already done, skipping (FORCE=1 to rerun)")
        return 0.0
    est = 0.0

    # (a) teleportation tomography
    bloch = {}
    for basis in ["X", "Y", "Z"]:
        counts, e = run_circuits(backend, [teleport_circuit(basis)], SHOTS, f"exp4 teleport {basis}")
        counts = counts[0]
        est += e
        n = sum(counts.values())
        # q2 = X^{m1} Z^{m0} |psi>  ->  apply classical Pauli frame
        acc = 0.0
        for b, c in counts.items():
            m0, m1, m2 = bit_of(b, 0), bit_of(b, 1), bit_of(b, 2)
            val = 1.0 - 2.0 * m2  # Z eigenvalue of q2 measurement
            if basis == "X":
                val *= -1 if m1 else 1
            elif basis == "Y":
                val *= -1 if (m0 ^ m1) else 1
            elif basis == "Z":
                val *= -1 if m0 else 1
            acc += val * c
        bloch[basis] = acc / n
    target = np.array([np.sin(THETA), 0.0, np.cos(THETA)])
    r = np.array([bloch["X"], bloch["Y"], bloch["Z"]])
    teleport_fid = float(0.5 * (1.0 + r @ target))

    # (b) cluster stabilizers
    ks = {}
    for i in range(CLUSTER_N):
        counts, e = run_circuits(backend, [cluster_stabilizer_circuit(i)], 1024, f"exp4 cluster K{i}")
        counts = counts[0]
        est += e
        n = sum(counts.values())
        acc = 0.0
        for b, c in counts.items():
            neigh = [bit_of(b, j) for j in (i - 1, i, i + 1) if 0 <= j < CLUSTER_N]
            acc += ((-1) ** sum(neigh)) * c
        ks[str(i)] = acc / n
    cluster_fid = float(np.mean(list(ks.values())))

    out = {"teleport_bloch": bloch, "teleport_fidelity": teleport_fid,
           "cluster_stabilizers": ks, "cluster_fidelity": cluster_fid}
    save_json("exp4_cluster_mbqc", out)
    print(f"  teleportation fidelity = {teleport_fid:.4f}, cluster fidelity = {cluster_fid:.4f}")
    return est


if __name__ == "__main__":
    run(get_backend(get_service()))
