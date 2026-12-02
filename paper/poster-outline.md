# Poster outline (one slide, landscape)

## Title
A Room-Temperature All-Optical Protected Qubit Lattice — no cryostat needed

## Left column: The idea
- Microwave qubits need 20 mK fridges because at 300 K there are ~10³ thermal photons at 6 GHz
- At 385 THz (light): n ≈ 2×10⁻²⁷ — the optical band is EMPTY at room temperature
- Put qubits + lattice + control all in the optical band → immune to RF/EMI/thermal/vibration by construction
- Shield = a dark box + fiber. No cryostat.

## Middle column: The machine (diagram)
- 2D photonic-crystal cavity array, one **NV⁻ defect in ¹²C diamond** per cavity (Jaynes-Cummings-Hubbard lattice; chosen by literature study — g/κ ≈ 239, g/γ ≈ 11, spin T₁ ~ ms at 300 K)
- Polaritons = synthetic atoms; blockade = entangling gate; surface code on top
- Protection = stacked gaps: optical window → band gap → blockade gap → code gap

## Right column: Evidence (our figures)
- g²(0): 1.04 → 0.25 as g/κ grows (blockade works) [sim/figures/exp1_blockade.png]
- Defect mode outside the band, IPR 0.94 [exp2_band.png]
- Planck curve: 10³ at 6 GHz vs 10⁻²⁷ at 385 THz [exp3_noise.png]
- Echo recovers slow noise (0.12→0.99); resonant noise doesn't (P_e=0.49) [exp3_noise.png]
- Mott plateaus at 1, 2, 3 photons [exp4_mott.png]
- IBM hardware: cluster fidelity 94%, teleport 81.5%, code pipeline works [ibm_test_plan/results/]

## Bottom banner: The falsifiable claim
"Blast it with RF and vibration — logical error stays flat. Shine resonant light — it rises."
+ prediction: d=9–13 surface code → 10⁻⁷–10⁻¹⁰ logical error/round with erasure-dominated noise (threshold ~40% vs IBM's ~1% Pauli)
