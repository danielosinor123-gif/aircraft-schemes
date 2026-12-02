"""Shared helpers for the IBM 10-minute test plan.

Conventions:
- Every circuit has exactly ONE classical register (any name); results are
  read as per-shot counts via SamplerV2.
- Runtime (what counts against the 10 min) is estimated as
  shots * circuit.duration * backend.dt, summed over circuits.
- Queue wait time is free; only execution seconds count.
"""
import json
import os
from pathlib import Path

import numpy as np
from qiskit import transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

RESULTS = Path(__file__).parent / "results"
RESULTS.mkdir(exist_ok=True)

# Scale all shot counts down if the estimate would exceed the budget.
SHOTS_SCALE = float(os.environ.get("SHOTS_SCALE", "1.0"))


def get_service():
    # Token comes from the QISKIT_IBM_TOKEN env var, or a previously saved account:
    #   python -c "from qiskit_ibm_runtime import QiskitRuntimeService as Q; Q.save_account(token='YOUR_TOKEN')"
    return QiskitRuntimeService(channel="ibm_quantum_platform")


def get_backend(service, min_qubits=13):
    name = os.environ.get("IBMQ_BACKEND")  # optional explicit override
    if name:
        return service.backend(name)
    return service.least_busy(operational=True, simulator=False, min_num_qubits=min_qubits)


def make_sampler(backend, shots):
    sampler = SamplerV2(mode=backend)
    sampler.options.default_shots = shots
    return sampler


def estimate_runtime(backend, tqcs, shots):
    dt = None
    try:
        dt = backend.target.dt
    except Exception:
        pass
    if not dt:
        dt = getattr(backend, "dt", None) or 4.44e-10
    total = 0.0
    for qc in tqcs:
        dur = getattr(qc, "duration", None)
        if dur is None:
            dur = sum(getattr(inst.operation, "duration", 0) or 0 for inst in qc.data)
        total += shots * (dur or 0) * dt
    return float(total)


def already_done(name):
    """Skip experiments whose results already exist (set FORCE=1 to rerun)."""
    return os.environ.get("FORCE") != "1" and (RESULTS / f"{name}.json").exists()


def run_circuits(backend, circuits, shots, label, sampler=None, initial_layout=None):
    """Transpile a batch, estimate its runtime, submit, return (counts_list, est_seconds).

    counts_list is a LIST with one counts-dict per circuit (index 0 for single-circuit runs).
    """
    shots = max(1, int(shots * SHOTS_SCALE))
    tqcs = []
    for qc in circuits:
        kw = dict(backend=backend, optimization_level=3, seed_transpiler=7)
        if initial_layout is not None:
            kw["initial_layout"] = initial_layout
        try:
            tqcs.append(transpile(qc, **kw))
        except Exception:
            kw["optimization_level"] = 1
            tqcs.append(transpile(qc, **kw))
    est = estimate_runtime(backend, tqcs, shots)
    print(f"[{label}] {len(tqcs)} circuits x {shots} shots -> est {est:.2f} s runtime")
    if sampler is None:
        sampler = make_sampler(backend, shots)
    job = sampler.run(tqcs)
    print(f"[{label}] submitted job {job.job_id()} (queue wait is free)")
    res = job.result()
    counts_list = []
    for pub in res:
        for _name, arr in pub.data.items():  # single creg per circuit
            counts_list.append(arr.get_counts())
            break
    return counts_list, est


def save_json(name, obj):
    p = RESULTS / f"{name}.json"
    p.write_text(json.dumps(obj, indent=2, default=str))
    print(f"saved {p}")
    return p


def load_json(name):
    return json.loads((RESULTS / f"{name}.json").read_text())


def dump_target_errors(backend):
    """FREE (no runtime spent): pull IBM's calibrated gate/readout/T1/T2 from the backend target."""
    t = backend.target
    out = {"backend": backend.name, "num_qubits": backend.num_qubits, "gates": {}, "qubits": {}}
    names = set(getattr(t, "operation_names", []) or [])
    for op in ["sx", "x", "rz", "ecr", "cz", "measure", "reset"]:
        if op not in names:
            continue
        try:
            entries = {str(q): p.error for q, p in t[op].items() if p is not None and p.error is not None}
        except Exception as e:
            print(f"  (skip {op}: {e})")
            continue
        if entries:
            vals = [float(v) for v in entries.values()]
            out["gates"][op] = {"median": float(np.median(vals)), "min": min(vals), "max": max(vals), "n": len(vals)}
    try:
        for q, p in enumerate(t.qubit_properties):
            if p is not None:
                out["qubits"][str(q)] = {"t1_us": (p.t1 or 0) * 1e6, "t2_us": (p.t2 or 0) * 1e6}
    except Exception as e:
        print("  (qubit properties unavailable:", e, ")")
    save_json("target_errors", out)
    return out


def find_chain(backend, n):
    """Greedy longest path of length n in the coupling map -> physical qubit list."""
    cmap = backend.configuration().coupling_map or []
    adj = {}
    for a, b in cmap:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    best = []
    for start in adj:
        path, used = [start], {start}
        while len(path) < n:
            nxt = next((c for c in adj[path[-1]] if c not in used), None)
            if nxt is None:
                break
            path.append(nxt)
            used.add(nxt)
        if len(path) > len(best):
            best = path
    if len(best) < n:
        raise RuntimeError(f"no chain of length {n} in coupling map")
    return best[:n]


def bit_of(bitstring, q):
    """Qiskit bitstrings are little-endian: rightmost char = qubit 0."""
    return int(bitstring[len(bitstring) - 1 - q])
