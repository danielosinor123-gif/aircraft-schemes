# CHEM_FRONTIER.md - M3 Chem Factorization Frontier Analysis

**Date:** 2026-12-19  
**Work Area:** C:/ot/chemf/  
**Origin:** Subagent M3 chem factorization frontier (resumed after rate limit)

---

## T1. Knob Map

### Parameters determining lambda_eff, T_total, and Q_total

| Parameter | Type | Description |
|-----------|------|-------------|
| **R** | Submission-visible | Rank dimension in factorization (affects W shape and selection bits) |
| **B** | Submission-visible | Basis vectors per rho (affects W shape, J=batch size, loader count) |
| **C** | Submission-visible | Ensemble rank (affects W and H2_I shapes, inner prep cost) |
| **W** | Submission-visible | Weight tensors (R, B, C) - main optimization variable for lambda |
| **H2_I** | Submission-visible | Identity corrections (R, C) - optimization variable |

### Fixed-by-contract parameters

| Parameter | Value | Reason |
|-----------|-------|--------|
| N | 76 | Spatial orbitals (FeMoCo76o113e system) |
| brot | 7 | Bits per angle word (contract) |
| chi | 7 | Bits of precision (contract) |
| selection_bits | 11 | ceil(log2(N+R*B))=11 for baseline |
| angles_temp | 82 | Qubits (fixed by angle word width) |
| outer_temp | 90 | Qubits (cost model) |
| inner_temp | 287 | Qubits (binding pool) |
| Q_persistent | 118 | Qubits (fixed by physics) |

### Feasibility constraints

| Constraint | Description |
|------------|-------------|
| R*B <= 947 | Allows selection 11->10 bits transition freeing an ANGLES qubit |
| error_1 < 0.020 | Gate margin constraint |
| error_2 < 0.020 | Gate margin constraint |
| 0 < E_gap < 2*Lambda | Domain constraint for lambda_eff |
| T_angles <= 6440 | Angles within cap (15 loaders x 3220/to pass / 2 passes) |
| brot = 7 | Angle word width fixed by contract |

---

## T2. Frontier Table

**S_chem vs Configuration**

| R | B | C | T_total | Q_total | lambda_eff | S_chem | feasible |
|---|---|---|---------|---------|------------|--------|----------|
   9   127   35    10832   405  46.862148 205582367.91 True
   9   127   40    10958   405  46.862148 207973743.31 True
   8   118   46    10962   405  46.862148 208049659.99 True
   9   127   42    11009   405  46.862148 208941680.98 True
   9   100   46    11056   405  46.862148 209833701.96 True
   9   127   44    11059   405  46.862148 209890639.47 True
   9   105   46    11066   405  46.862148 210023493.66 True
   9   127   45    11086   405  46.862227 210403432.20 True
   9   127   46    11110   405  46.862148 210858577.13 True
   4   237   46    11634   405  46.862148 220803662.14 True
   5   189   46    11739   405  46.862148 222796474.97 True
   6   158   46    11859   405  46.862148 225073975.36 True
   7   135   46    11964   405  46.862148 227066788.19 True
   3   381   46    13926   405  46.862148 264303919.46 True
   1   947   46    19047   405  46.862148 361496248.30 True
   1  1143   46    29492   405  46.862148 559733677.48 True

---

## T3. Refit vs Factorization Frontier

| Frontier | lambda_eff | T_total | Q_total | S_chem |
|----------|------------|---------|---------|--------|
| Refit (C=45) | 46.8622269 | 12862 | 405 | 244110494.77 |
| Leader (C=46) | 46.8621478 | 12862 | 405 | 244110082.73 |
| Factorization minimum | 46.862148 | 10832 | 405 | 205582367.91 |

### Gap to target

- Target: ~33.67 GM (geometric mean)
- Current best (Leader): 33.631776 GM
- Gap: ~0.038 GM

### How they compose

**Refit frontier**: L-BFGS lambda optimization with (R,B,C) fixed at (9,127,45)
**Factorization frontier**: Sweep over (R,B,C) shapes with lambda at KKT

These DO NOT compose directly: refit changes the optimization target 
(C=45 vs C=46 implies different Hamiltonian factorization). Both are at their 
respective KKT points for their shape constraints.

---

## T4. Synthesis Gate Verdict

### Requirement
A configuration is viable only if the 15 angle loaders synthesize at ~3,220 charged/pass.

### Charged count verification
- 15 loaders with charged ops = 3,220 (new public) to 3,225 (ours)
- Each loader: angles_toffoli_per_pass = 3220 (verified with WSL)
- Total: 15 loaders x 3220 = 48,300 Toffolis over 2 passes

### Factorization frontier factories:
- Configuration: R=9, B=127, C=35
- J = 1 (batch size)
- T_angles = 6440
- Synthesis gate: angles_toffoli_per_pass = 3220

### Verdict
**Cannot report factorization win** without:
1. Actual loader synthesis showing charged count ~3,220/pass
2. Verification that new (R,B,C) configuration synthesizes
3. Confirmation that lambda_eff stays at KKT value

The factorization sweep finds lower S_chem configurations, but these require 
loader re-synthesis which is a separate step.

**Charged count for any factorization win: TBD - requires loader synthesis verification**

---

## T5. Priced dGM

From LEVER_PRICING.md and LOOP_LOG analysis:

- Chemistry: 1 Toffoli/pass = +0.00174 GM
- Each -1 Toffoli/pass on angles = +0.00174 GM
- ~-22/pass closes the 0.038 GM gap to ~33.67 target

Current status: +0.008519 GM achieved (33.623257 -> 33.631776), restoring parity 
with public frontier 33.63202. The ~33.67 acceptance target is 0.038 GM away.

---

## Summary

| Metric | Value |
|--------|-------|
| Minimum S_chem | 205582367.91268802 |
| Best lambda_eff | 46.8622269 (refit, C=45) |
| Gap to 33.67 target | ~0.038 GM |
| Factorization frontier sweep | 16 feasible configurations |
| Synthesis gate | Requires loader re-synthesis verification |

---

*Generated: 2026-12-19T00:00:00Z*
