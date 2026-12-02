"""Exp 3 - small quantum error-correcting code on real hardware.

Bit-flip repetition code (distances 3/5/7), several rounds with mid-circuit
syndrome measurement + reset, offline decoding. Demonstrates the code layer of
the concept and gives logical-error-vs-distance from REAL noise.

Budget rows calibrated: per-round physical error (gate+readout+decay) and its
suppression into logical error as d grows.
"""
from qiskit import QuantumCircuit

from common import already_done, bit_of, find_chain, get_backend, get_service, run_circuits, save_json

DISTANCES = [3, 5, 7]
ROUNDS = 20
SHOTS = 2048


def build_code(d, rounds):
    """Data qubits on even chain positions, ancillas between them (length 2d-1 chain)."""
    n = 2 * d - 1
    nbits = rounds * (d - 1) + d
    qc = QuantumCircuit(n, nbits)
    data = list(range(0, n, 2))
    anc = list(range(1, n, 2))
    for r in range(rounds):
        for i, a in enumerate(anc):
            qc.cx(data[i], a)
            qc.cx(data[i + 1], a)
            qc.measure(a, r * (d - 1) + i)
            qc.reset(a)
    for j, q in enumerate(data):
        qc.measure(q, rounds * (d - 1) + j)
    return qc


def decode(bitstr, d, rounds):
    """Repetition-code decoder (offline). Returns 1 if logical X error, else 0.

    Ancilla i measures Z_i Z_{i+1}; an X on data j flips ancillas j-1 and j.
    We track syndrome changes between rounds and correct cumulatively.
    """
    nbits = rounds * (d - 1) + d
    anc = [[bit_of(bitstr, r * (d - 1) + i) for i in range(d - 1)] for r in range(rounds)]
    data_bits = [bit_of(bitstr, rounds * (d - 1) + j) for j in range(d)]

    prev = [0] * (d - 1)
    corr = [0] * d
    for r in range(rounds):
        s = anc[r]
        diff = [i for i in range(d - 1) if s[i] != prev[i]]
        # pair up flipped ancillas: (i, i+1) -> error on data i+1; lone edge -> edge data
        i = 0
        while i < len(diff):
            if i + 1 < len(diff) and diff[i + 1] == diff[i] + 1:
                corr[diff[i] + 1] ^= 1
                i += 2
            else:
                if diff[i] == 0:
                    corr[0] ^= 1
                else:
                    corr[d - 1] ^= 1
                i += 1
        prev = s
    logical = (sum(data_bits) + sum(corr)) % 2  # logical |0>: odd parity after correction = error
    return logical


def run(backend):
    if already_done("exp3_repetition_code"):
        print("  already done, skipping (FORCE=1 to rerun)")
        return 0.0
    est = 0.0
    results = {}
    for d in DISTANCES:
        chain = find_chain(backend, 2 * d - 1)
        qc = build_code(d, ROUNDS)
        counts, e = run_circuits(backend, [qc], SHOTS, f"exp3 repetition d={d} (chain {chain})",
                                 initial_layout=chain)
        counts = counts[0]  # one circuit -> one counts dict
        est += e
        errors = sum(decode(b, d, ROUNDS) * c for b, c in counts.items())
        n = sum(counts.values())
        results[str(d)] = {"logical_error_rate": errors / n, "shots": n, "rounds": ROUNDS}
        print(f"  d={d}: logical error rate = {errors / n:.5f}")
    save_json("exp3_repetition_code", results)
    return est


if __name__ == "__main__":
    run(get_backend(get_service()))
