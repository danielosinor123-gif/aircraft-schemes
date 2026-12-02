# IBM 10-minute test plan for the hybrid optical-lattice concept

Purpose: spend the IBM Quantum Open Plan's ~10 min/month of hardware **runtime**
(not queue time — that's free) on the parts of the concept that are
platform-independent, and feed the measured numbers back into the noise budget.

## What gets tested vs. what needs custom hardware

| Concept layer | Testable on IBM? | Experiment here |
|---|---|---|
| Surface/repetition code + decoder + logical-vs-physical scaling | yes | exp3 |
| Measurement-based (cluster) computation + feedforward frames | yes | exp4 |
| Blockade-CZ compiled to native CZ, effective 2q error under load | yes | exp5 |
| "Errors only from noise overlapping your transitions" (gap/sweet-spot/DD principle) | analog: dynamical decoupling vs echo | exp2 |
| Decay (T1) + readout error rows of the budget | yes | exp1 (+ free target dump) |
| Gate/readout/T1/T2 calibration table | free, from `backend.target` | run_all |
| Polaritons, photonic band gap, 300 K optical window, all-optical control, cavity blockade | **no — needs custom hardware** (or QuEra/Xanadu as analogs) | — |

## Setup

```bash
pip install -r requirements.txt
export QISKIT_IBM_TOKEN=your_token_here     # or: save_account(token=...) once
python run_all.py                            # submits all experiments, saves results/*.json
python analyze_update_budget.py              # prints updated budget + p_L(d) plot
```

Env knobs: `IBMQ_BACKEND=ibm_xxx` (pin a device), `SHOTS_SCALE=0.25` (shrink all
shot counts), `ALLOW_OVERRUN=1` (ignore the 540 s estimate guard).

## Experiments and runtime estimate

| Exp | What it runs | Budget row it calibrates | ~runtime |
|---|---|---|---|
| target dump | per-gate/readout/T1/T2 from device target (free) | Pauli gate err, readout, decay | 0 s |
| exp1 | T1 sweep + readout calibration, 6 qubits | decay, readout | ~3-5 s |
| exp2 | spin echo vs XY8 (T2), 4 qubits | low-frequency noise share (immunity analog) | ~3 s |
| exp3 | repetition code d=3/5/7, 20 rounds, offline decoder | per-round physical err, logical scaling | <1 s |
| exp4 | teleportation tomography + 6-qubit cluster stabilizers | entangling fidelity in resource states, measurement | <1 s |
| exp5 | depth-10 CZ-heavy random circuit vs ideal Aer | effective 2q error under crosstalk | <1 s |

Total is designed to be **well under 10 min of runtime**; most of the wall-clock
time is queueing, which is free. `run_all.py` prints the estimate before/while
submitting and refuses to exceed 540 s unless `ALLOW_OVERRUN=1`.

## Notes

- Requires a Heron-class (or newer) device for mid-circuit measure+reset
  (dynamic circuits) in exp3. `least_busy(min_num_qubits=13)` picks one.
- Qiskit 2.x / qiskit-ibm-runtime >= 0.30 APIs are used (SamplerV2, Target).
  If you're on different versions, the most likely breakage is the SamplerV2
  result API in `common.run_circuits` — adjust `pub.data.<creg>.get_counts()`.
- Never commit your token. Results land in `results/` (JSON + PNG).
