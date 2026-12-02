"""Run the full IBM 10-minute test plan.

Usage:
    export QISKIT_IBM_TOKEN=...        # or save_account() once
    python run_all.py                  # runs everything, saves results/*.json

Set SHOTS_SCALE=0.25 to shrink shot counts if the estimate nears the budget.
Set IBMQ_BACKEND=ibm_fez to pin a device. Set ALLOW_OVERRUN=1 to ignore the guard.
"""
import os

import common
from common import dump_target_errors, get_backend, get_service

import exp1_noise_characterization
import exp2_dynamical_decoupling
import exp3_repetition_code
import exp4_cluster_mbqc
import exp5_cz_benchmark

BUDGET_SECONDS = 540  # 10 min Open Plan minus a safety margin


def main():
    service = get_service()
    backend = get_backend(service)
    print(f"backend: {backend.name} ({backend.num_qubits} qubits)")

    # Free first: calibrated error table from the device target (no runtime spent).
    dump_target_errors(backend)

    total = 0.0
    for mod in [exp1_noise_characterization, exp2_dynamical_decoupling,
                exp3_repetition_code, exp4_cluster_mbqc, exp5_cz_benchmark]:
        print(f"\n=== {mod.__name__} ===")
        total += mod.run(backend)

    print(f"\nTOTAL estimated hardware runtime: {total:.1f} s "
          f"(budget {BUDGET_SECONDS} s; queue wait is free)")
    if total > BUDGET_SECONDS and os.environ.get("ALLOW_OVERRUN") != "1":
        raise SystemExit("Estimate exceeds budget - rerun with SHOTS_SCALE=0.25 or trim experiments.")
    print("Done. Results in ibm_test_plan/results/. Next: python analyze_update_budget.py")


if __name__ == "__main__":
    main()
