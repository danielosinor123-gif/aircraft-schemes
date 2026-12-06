# A Room-Temperature, All-Optical Protected Qubit Lattice: Design, Simulation, and Cloud-Hardware Validation

**Draft v0.1 — 2026-11-30**
Companion artifacts: design spec `docs/hybrid-optical-lattice-quantum-computer.md`; simulation code + figures `sim/`; hardware test plan + results `ibm_test_plan/`; emitter-host research prompt `research/emitter-chemistry-prompt.md`.

---

## Abstract

Superconducting quantum computers need dilution refrigerators because their microwave-frequency qubits sit inside the room-temperature thermal noise band. We propose the opposite corner: a lattice of synthetic atoms (quantum emitters in photonic-crystal cavities) whose qubits, lattice modes, and control signals all live in the optical band (100–500 THz), where at 300 K the thermal photon occupation is ~10⁻²⁷ and all man-made and environmental noise (RF, 1/f, vibration, magnetic) lives below ~10 GHz. Protection is layered as spectral/structural gaps — optical window, photonic band gap, blockade anharmonicity, stabilizer (surface-code) gap — and computation is measurement-based with deterministic blockade entangling, all driven by light. We validate the platform-independent layers on IBM cloud hardware (error-correction pipeline, measurement-based computation, noise-selectivity principle) and the physics claims with exact QuTiP simulations (photon blockade g²(0) < 0.5, band-gap defect localization, Planck-window numbers, Mott plateaus, echo refocusing vs resonant noise). We give a quantitative erasure-biased noise budget predicting logical error ~10⁻⁷–10⁻¹⁰ per round at code distance d = 9–13, and a falsifiable prediction + 3–9-site prototype plan for the custom device.

## 1. Introduction

Quantum information is fragile because every physical qubit platform operates at a frequency where something in the environment also lives: microwave qubits (superconducting, ~5 GHz) sit in the thermal tail at 300 K (n ≈ 10³ photons at 6 GHz), which is why they need ~20 mK cryostats; and all platforms are exposed to RF/EMI, 1/f noise, vibration, and magnetic-field fluctuations below ~10 GHz.

**Key idea:** at 300 K, the thermal occupation of a 385 THz (780 nm) mode is n = 1/(e^{hf/kT} − 1) ≈ 2×10⁻²⁷. The optical band is a spectral window that disruptions never occupy. A qubit whose transitions, couplings, and control all live in that window is immune to outside frequencies *by construction*, with no cryogenics — the only shield needed is a light-tight box with fiber feedthroughs.

We design a **hybrid lattice**: a 2D photonic-crystal cavity array (the "lattice", made of light) with one quantum emitter per cavity (the "synthetic atom", providing nonlinearity and memory). This is the Jaynes-Cummings-Hubbard (JCH) model realized optically at room temperature. A dedicated literature-mining study (`research/D-state-emitter-memo.md`, from `research/emitter-chemistry-prompt.md`) selects **NV⁻ in ¹²C-enriched diamond** as the primary emitter — the only candidate that clears blockade (g/κ ≈ 239, g/γ ≈ 11 at Q = 10⁷, extrapolated from verified seed inputs) *and* has ms-scale spin T₁ at 300 K (measured) — with group-IV defects (SiV/SnV/GeV) in diamond and 4H-SiC V_Si as alternatives.

## 2. Design: protection as stacked gaps

Every protection layer is a spectral/structural gap; perturbations cannot bridge a gap (no spectral overlap → zero transition rate by Fermi's golden rule):

| Layer | Gap | Blocks |
|---|---|---|
| Optical window (300 K) | n ~ 10⁻²⁷ at optical freqs | thermal photons, RF/EMI/1/f/vibration/magnetic (< 10 GHz) |
| Photonic band gap | defect modes cannot radiate | radiative loss |
| Blockade anharmonicity | ~0.59 g | isolates computational subspace |
| Stabilizer/code gap | surface-code distance d | local perturbations |
| Clock transition | ∂ω/∂B = 0 | magnetic noise on memory |

**Architecture.** Each site: cavity (Q ~ 10⁷–10⁸, κ/2π ≈ 4–40 MHz) + emitter (two-level, coupling g). Photon hopping J between sites. Dressed states are polaritons |n,±⟩ with E = nω ± g√n — the √n anharmonicity is the microscopic interaction. In the dispersive regime (Δ ≫ g), each site is a Bose-Hubbard site with U ≈ g²/Δ: **U and J are optical dials** (laser detuning; per-link cavity tuning), so the Hamiltonian — even the lattice graph — is programmable with light.

**Computation.** Physical qubits are dual-rail polaritons (loss = heralded erasure). Single-qubit gates are resonant optical pulses; entangling CZ is deterministic via blockade; the bulk runs measurement-based (cluster states + programmable-basis measurement + feedforward), with an erasure-biased surface code on top. Idle qubits park in long-lived emitter spin states. All control is funneled through the optical window — even "electrical" tuning only steers optical components.

## 3. Simulation results (QuTiP, `sim/`)

All figures in `sim/figures/`, raw data in `sim/results/`; regenerate with `python sim/run_all.py`.

1. **Blockade (exp1).** Single-site JC ladder anharmonicity measured 0.5858 vs theory 0.586 (= g(2−√2)). Driven lossy cavity: g²(0) drops from 1.04 to **0.245** as g/κ goes 0.2→6, crossing the blockade threshold 0.5 at g/κ ≈ 3. → the entangling mechanism works when g ≳ 3κ.
2. **Band gap (exp2).** Hopping ring band = [−2J, +2J] exactly; a cavity detuned by +8J pulls a defect mode to E = 8.25, *outside* the band, with IPR 0.94 (97% weight on one site) → localized, cannot radiate: structural protection of lattice modes.
3. **Noise immunity (exp3).** (a) Planck occupation at 300 K: n(6 GHz) = 1.0×10³ vs n(385 THz) = 1.8×10⁻²⁷ (at 20 mK: 5.6×10⁻⁷ and 0) — the quantitative reason optical qubits need no cryostat. (b) Qubit under quasi-static (low-frequency) detuning noise: Ramsey coherence decays to 0.118, but a spin echo recovers it to **0.991**; transverse noise resonant with the transition causes real population transfer (P_e = 0.49) that echo cannot fix. → errors come only from noise overlapping the transition frequency; the optical window has none.
4. **Mott transition (exp4).** Bose-Hubbard ring: at U/J = 20 the density locks to **1.0, 2.0, 3.0** at mid-lobe μ/U = 0.5, 1.5, 2.5 (integer-filling plateaus = gapped Mott insulator, usable as passively protected storage); at small U/J the density rises smoothly (superfluid).
5. **In-band channels & their mitigations (exp5).** (A) With 300 K phonon dephasing γ_ph = g/11 included, photon blockade still crosses g²(0) = 0.5 at g/κ ≈ 5 and reaches **0.045 at g/κ = 30** (vs ≈ 3 without dephasing) — in-band noise shifts but doesn't kill the gate. (B) Purcell split: with band-gap suppression F_bg ≈ 10³ of free-space decay, **~100 % of lost excitations are heralded** (cavity output) → erasure, not silent Pauli. (C) Spectral diffusion under quasi-static Stark noise at T = 4/σ: Ramsey coherence **0.001**, spin echo **0.92**, second-order (centrosymmetric group-IV) point **0.91**. (D) Debye–Waller ZPL fractions: NV⁻ 4 %, SiV⁻ 80 %, GeV 84 %, SnV 78 %, V_Si(SiC) 37 %, V_B⁻(hBN) 3 % — the quantitative reason group-IV emitters are preferred for the optical layer at 300 K, with NV⁻/¹²C spin as memory.

## 4. Hardware validation on IBM cloud (platform-independent layers)

Ran on `ibm_kingston` (156 qubits) via `ibm_test_plan/` (free Open Plan; seconds of billed runtime). Results in `ibm_test_plan/results/`.

| Experiment | Result | What it validates |
|---|---|---|
| Calibrated errors (free target dump) | 1q 2.6×10⁻⁴, 2q 1.8×10⁻³, readout 1.1×10⁻² | noise rows for the budget |
| exp1: T1 + readout | T1 = 94.7 µs, readout 0.42% | decay/readout on real hardware |
| exp2: echo vs XY8 | T2 echo 312 µs vs XY8 201 µs | analog of the immunity principle: one echo already refocuses low-frequency noise (extra pulses only add error) |
| exp3: repetition code d=3/5/7, 20 rounds, real decoder | logical error 13.0% / 19.1% / 34.7% | the code+decoder pipeline works; physical p ≈ 1% sits at the Pauli surface-code threshold (~1%), hence no suppression yet |
| exp4: teleportation + 6-qubit cluster | fidelities 81.5% / 94.1% | measurement-based computation works on real hardware |
| exp5: depth-10 CZ-heavy circuit vs ideal | TVD 0.175 (~1.7%/layer) | effective entangling error under crosstalk = target spec for our blockade CZ (g/κ) |

## 5. Noise budget and scaling prediction

Dominant error in our design is **heralded erasure** from cavity loss: p_e ≈ κ·t_round ≈ 0.5–4%/round. Erasure-dominated surface codes have threshold ~40–50% (vs ~1% for Pauli noise — which is where IBM's hardware sits, explaining exp3's result). With p_L ≈ 0.1·d·(p/p_th)^((d+1)/2), p_th = 0.4: **d = 9 → ~10⁻⁷, d = 13 → ~10⁻¹⁰ per round** (plot: `ibm_test_plan/results/budget_scaling.png`). Swing factors: cavity Q (erasure rate), g/κ (gate fidelity), J vs κ (transit time). All environmental-frequency rows are ~0 by construction (Section 3, exp3a).

## 6. Falsifiable prediction and prototype plan

**Prediction:** on a 3–9-site prototype (photonic-crystal cavities + emitters at 300 K), the logical error rate stays *flat* under injected RF / vibration / unshielded magnetic fields, and rises only when light at a cavity resonance is injected. Flat-then-rises is the signature of spectral immunity.

**Prototype measurements (in order):** (1) **g²(0) at 300 K on a single loaded cavity** — the gold-standard blockade measurement; the emitter study found no verified 300 K high-Q-cavity demonstration, so this is the concept's first real test; (2) γ/2π at 300 K (ZPL vs phonon sideband) for the chosen NV⁻ — confirms the g > γ margin (calc: g/γ ≈ 11); (3) loaded-cavity Q and emitter quantum efficiency vs spacer thickness (surface-quenching check, mitigate with thin hBN spacer / 5–10 nm ALD Al₂O₃/HfO₂); (4) spectral-diffusion width over minutes at 300 K, with/without ALD coating; (5) spin T₁/T₂ at 300 K (maps to the memory row of the noise budget); (6) the immunity test above. Emitter recipe (NV⁻ in ¹²C diamond): CVD ¹²C diamond with nitrogen; electron irradiation ~2 MeV, ~10¹⁷ e/cm²; anneal 800–1000 °C in vacuum ~2 h; ALD coating; nanodiamond transfer into an L3 cavity or shallow 5–10 nm implant + anneal.

## 7. Discussion

**Novelty and honesty.** Individual ingredients exist (Rydberg/tweezer arrays; atoms in photonic-crystal cavities; photonic cluster-state computing; surface codes). The contribution here is the coherent synthesis: a 300 K, no-cryo, all-optical lattice whose immunity is *quantified* as stacked gaps with an erasure-biased budget and one falsifiable test — plus hardware and simulation evidence for the platform-independent layers. The emitter choice (trapped atom vs solid-state defect) is an engineering trade, not a performance limit (both share the same dominant photonic erasure channel).

**Limitations.** The spectral-gap argument covers only radiative, out-of-band noise. Four in-band/material channels need separate treatment (spec §6.1): **spontaneous emission** (γ_rad ~ 10–20 MHz at 385 THz — in-band by definition, but heralded → erasure), **300 K phonons** (kT = 6.2 THz; γ_phonon ~ 1 GHz for NV⁻ — the binding constraint g > γ, not shieldable by any photonic gap), **charge noise/TLS** (quasi-static Stark shifts → spectral diffusion, blinking, cavity drift; mitigated chemically, not spectrally), and the categorical rule that **385 THz light breaks Cooper pairs** (ℏω = 1.59 meV ≫ 2Δ_Al ≈ 0.36 meV), so no superconducting element may share the optical path. Numbers are order-of-magnitude from literature + simulation. The emitter g/γ ≈ 11 and g/κ ≈ 239 margins are *extrapolated* from seed dipole/linewidth inputs (every number in the study is tagged MEASURED vs EXTRAPOLATED; DOIs Crossref-verified), and no g²(0) < 0.5 at 300 K in a high-Q cavity has been demonstrated yet — that measurement is the prototype's first milestone. Surface quenching within ~100 nm of the cavity wall is the main integration risk (mitigated by hBN spacer + ALD coating, to be measured). For the trapped-atom variant, atom–chip proximity remains the hardest engineering problem.

## 8. Conclusion

Moving the qubit, the lattice, and the control into the 100–500 THz window converts "immunity to outside frequencies" from a shielding problem into a spectral-emptiness fact (n ~ 10⁻²⁷ at 300 K), removing the need for cryogenics. The logic layer is validated on IBM hardware; the physics claims are validated in simulation; the remaining claim is falsifiable on a small prototype.

## References (anchors to fill in)

1. Planck blackbody occupation / thermal photon noise (standard stat-mech).
2. Jaynes-Cummings model & photon blockade: …
3. Rydberg blockade & neutral-atom arrays (QuEra/Harvard/Pasqal literature).
4. Atoms in photonic-crystal cavities (Kimble, Vučković groups).
5. Photonic cluster-state / MBQC (PsiQuantum, Xanadu).
6. Surface codes & thresholds (Kitaev; erasure threshold ~0.4–0.5).
7. IBM device calibration & our measured results (`ibm_test_plan/results/`).
8. Our simulations (`sim/results/`).
9. Emitter-host study (Crossref-verified refs, full package at github.com/danielosinor123-gif/D-state-research; local copy of the memo: `research/D-state-emitter-memo.md`), incl. ¹²C-enrichment / NV spin coherence (Abobeih et al., Nat. Commun.), SiV strong coupling in a diamond nanocavity (Sipahigil et al.), NV-in-GaP-cavity Purcell enhancement, controlled single-NV creation at a photonic-crystal cavity center, room-temperature SiC V_Si spin echo (Phys. Rev. B 96, 161114), hBN V_B ¹⁵N isotope effects, and ALD Al₂O₃/HfO₂ spectral-diffusion mitigation.

## Appendix: reproduction

```bash
pip install -r sim/requirements.txt && python sim/run_all.py     # sim figures/data
pip install -r ibm_test_plan/requirements.txt && python ibm_test_plan/run_all.py  # IBM (needs token)
```
