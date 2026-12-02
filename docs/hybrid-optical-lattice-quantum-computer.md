# Hybrid Optical-Lattice Quantum Computer — Design Spec

**Status:** concept design, v0.1 (2026-11-29)
**Companion code:** `ibm_test_plan/` (IBM hardware validation of the platform-independent layers)
**One-line summary:** a room-temperature lattice of synthetic atoms (cavity-coupled emitters) whose qubits and all control signals live in the optical band (100–500 THz) — a frequency band with *zero* ambient noise at 300 K — protected additionally by a photonic band gap, blockade anharmonicity, and a surface code, and programmed entirely with light.

---

## 1. Requirements (original spec)

1. A **lattice of synthetic atoms** in which microscopic (site-to-site / on-site) interactions occur.
2. **Immune to outside frequencies and disruption** — without cryogenics.
3. **Programmable at a frequency that disruptions never touch.**

## 2. Core principle: the quiet window moves to the optical band at 300 K

Cryogenics is only ever needed because microwave-frequency qubits sit inside the
thermal noise tail at room temperature. At 300 K:

- thermal photon occupation `n = 1/(e^(hf/kT) − 1)` with `kT/h ≈ 6.25 THz`:
  - at 1550 nm (193 THz): n ≈ 4×10⁻¹⁴
  - at 852 nm (352 THz): n ≈ 3×10⁻²⁵
  - at 780 nm (385 THz): n ≈ 2×10⁻²⁷
- all man-made / environmental disruption (RF, EMI, 1/f, charge/flux noise,
  vibration, magnetic-field noise, conducted interference) lives below ~10 GHz.

**Therefore the band ~100–500 THz is a spectral window that disruptions never
occupy.** Put the qubit transitions, the lattice modes, and the control signals
there, and "immune to outside frequencies" becomes exact, not approximate. The
only thing at optical frequencies is light — so the entire physical shield is a
light-tight enclosure with fiber feedthroughs. No cryostat.

## 3. Architecture: hybrid = photonic lattice + atoms (or emitters)

Division of labor:

- **Photons / photonic lattice** — transport, routing, control; all at the protected
  optical frequency. The lattice itself (waveguide/resonator array, or interfering
  beams) is made of light, so even the *geometry* is optically reprogrammable.
- **Atoms / emitters** — what photons cannot do alone: strong single-photon
  nonlinearity (blockade) and long-lived quantum memory.

Two topologies:

- **Topology A — cavity array, one emitter per site** (Jaynes-Cummings-Hubbard
  lattice): each photonic-crystal defect cavity is a site; photon hopping `J`
  between cavities is the kinetic term; the emitter's anharmonicity is the on-site
  interaction. Dressed atom-photon quasiparticles (polaritons) are the synthetic atoms.
- **Topology B — free-space atom array + chip as optical bus**: atoms in a 2D
  tweezer array (memory + Rydberg/blockade gates) coupled to a waveguide/resonator
  lattice on a chip that routes photons between any pair of sites (all-to-all
  connectivity, reprogrammable routing).

Platform variants for the emitter (compared in §7):
- **A1: trapped neutral atoms** (Rb/Cs) positioned at cavity sites.
- **A2: solid-state defect emitters** (hBN vacancies, NV/SiV in diamond, SiC) embedded
  in the cavities — chip-native, no atom trapping, but RT phonon-broadened linewidths.

## 4. Physics model

Per-site Jaynes-Cummings + hopping:

```
H = Σᵢ [ ωc·aᵢ†aᵢ + ωa·σᵢ†σᵢ + g(aᵢ†σᵢ + aᵢσᵢ†) ]  −  J Σ⟨ᵢⱼ⟩ (aᵢ†aⱼ + h.c.)
```

- Dressed states |n,±⟩ with E = nω ± g√n. The √n anharmonicity detunes the
  0→1 and 1→2 transitions by ≈ 0.59 g → **photon blockade** when g > κ (cavity
  loss), γ (emitter decay). This anharmonicity *is* the microscopic interaction.
- Dispersive regime (Δ = ωa − ωc ≫ g): effective Bose-Hubbard site with
  U ≈ g²/Δ, i.e. **U is an optical dial** (laser detuning).
- **Programmable knobs, all optical:** U via Δ; J per link via cavity tuning
  (defines the graph); complex J / synthetic flux via Floquet modulation with
  control light → topological (Chern) bands; atom↔photon transfer via Raman/cavity
  pulses (memory ↔ bus).

Phases and their protection status:

| Phase | Gapped? | Role |
|---|---|---|
| Polariton superfluid | no | fast transport + blockade gates (fragile but active) |
| Mott insulator (integer filling) | yes (~U) | passive immunity; robust storage |
| Band insulator | yes (band gap) | protected |
| Topological edge states | yes (Chern) | disorder-immune transport |

## 5. Protection = stacking gaps

Every layer is a spectral gap; perturbations cannot bridge a gap (no spectral
overlap → Fermi's golden rule gives zero rate):

| Layer | Gap | Blocks |
|---|---|---|
| Optical window (300 K) | n ~ 10⁻²⁵ at optical freqs | thermal photons, RF/EMI/1/f/vibration/magnetic (all < 10 GHz) |
| Photonic band gap | defect modes cannot radiate (κ → ~0) | radiative loss, scattering out of lattice |
| Blockade anharmonicity | ~0.59 g | isolates computational subspace during entangling gates |
| Stabilizer/code gap | surface-code distance d | any local perturbation below the gap |
| Clock transition | ∂ω/∂B = 0 | magnetic noise on atomic memory |

## 6. Noise audit (adversarial) and the falsifiable prediction

| Channel | Band | Blocker | Residual |
|---|---|---|---|
| RF/EMI/1/f/conducted | < 10 GHz | zero overlap with optical transitions; fiber not copper; filters on feedthroughs | none at optical; clock transition + shields for GHz atomic memory |
| Vibration/acoustic/thermal drift | < kHz–MHz | rigid mounts, isolation, retro-reflected beams, per-site tuner feedback | ~10⁻⁴/round (budgeted) |
| Thermal photons | optical: ~10⁻²⁵ at 300 K | — | **zero** |
| Blackbody on hyperfine memory | GHz, n ~ 10³ at 300 K | vacuum (~10⁻¹¹ torr), clock states | T1 ~ hours |
| Cavity loss κ | in-band | high Q + short rounds + heralded erasure | erasure p ≈ κ·t_round ≈ 0.5–4 %/round ← dominant |
| Emitter decay / trap scattering | in-band | far-detuned/magic traps, spin echo | ~10⁻⁶–10⁻⁷ |
| Rydberg blackbody | microwave on Rydberg states | never store in Rydberg; ns–µs gates | ~10⁻⁷ |
| Cavity frequency noise (TLS, drift) | — | crystalline materials (Si, SiN), per-site feedback | ~10⁻⁴ (budgeted) |
| Cosmic rays / radioactivity | broadband impulses | surface code absorbs; photonic chip largely immune to charge | ~10⁻⁶/patch |
| Detector dark counts | — | Si SPADs at visible/near-IR work at RT (choose atom wavelength, avoid telecom-InGaAs cryo) | ~10⁻⁷ |
| Ambient resonant light | optical | light-tight box + cavity linewidth κ as narrowband filter + band gap + Faraday filters on fibers | ~0 unless seal fails |

**Falsifiable prediction:** logical error rate vs. injected noise is **flat** for
any noise below ~10 GHz and outside the cavity linewidth, and rises only when
noise overlaps the optical resonance (stray resonant light) or arrives as rare
broadband impulses (correctable). Immunity is *spectral*, and spectral claims are
checkable.

## 7. Platform comparison (same photonic lattice, two emitter choices)

| Dimension | Trapped atom (A1) | Defect emitter (A2) |
|---|---|---|
| g/2π | 1–10 GHz | 0.1–2 GHz |
| γ/2π | 6 MHz → g/γ ~ 200+ ✓ | RT phonon-broadened 0.1–1 GHz → g/γ ~ 1–10, **marginal (key risk)** |
| Memory/round | hyperfine clock, T1 ~ hours → ~10⁻⁵ | spin T1 ~ ms at RT → ~10⁻⁴ (both ≪ erasure) |
| Gate Pauli error | ~10⁻⁴ | ~10⁻³–10⁻² |
| Control purity | fully all-optical | optical bus + usually microwave spin control (weakens the "untouched frequency" story for memory) |
| Integration/scale | vacuum + tweezers, proven to ~6000 sites | chip-native, potentially millions of sites |
| Yield | ~100% with rearrangement; reloadable | bin 10⁴ cavities, use good emitters; dark emitters permanent |

**Verdict:** the dominant error (cavity-loss erasure) is identical in both, so both
land at code distance d ≈ 9–13. The emitter choice is an engineering trade
(fidelity/memory vs. scale/simplicity), not a performance limit. The single number
to validate first differs: g/κ with a trapped atom (A1) vs. g vs. RT phonon linewidth (A2).

**Update (2026-11-30, literature-mining study):** the A2 emitter question has been
investigated in depth — see `research/D-state-emitter-memo.md` (source:
github.com/danielosinor123-gif/D-state-research, prompt at
`research/emitter-chemistry-prompt.md`). Recommendation: **NV⁻ in ¹²C-enriched
diamond as primary A2 emitter** — at Q = 10⁷, V = 0.5(λ/n)³: g/2π ≈ 11.2 GHz,
g/κ ≈ 239, g/γ ≈ 11 (γ/2π ≈ 1 GHz at 300 K, EXTRAPOLATED from verified seeds;
spin T₁ ~ ms at 300 K MEASURED). Alternatives: group-IV (SiV/SnV/GeV) in diamond
PC cavities (largest demonstrated g), 4H-SiC V_Si (telecom ~1100 nm). Broad-line
hosts (TMDC, hBN V_B, perovskite QDs) fail g > γ at 300 K regardless of Q.
Open gap: no verified g²(0) < 0.5 at 300 K in a high-Q cavity — that is
prototype measurement #1.

## 8. Quantitative noise budget (concept level)

Assumptions: λ ~ 780–852 nm; cavity Q ~ 10⁷–10⁸ (κ/2π ≈ 4–40 MHz); g/2π ≈ 1–2 GHz;
J/2π ≈ 100 MHz–1 GHz; gates ~10 ns; code round ~1 µs.

| Channel | Per-round contribution |
|---|---|
| Thermal @ optical, RF/EMI/1/f/vibration/magnetic | ~0 (10⁻²⁷ … 0) |
| Cavity loss κ·t_round | **erasure 0.5–4 % (dominant, heralded)** |
| Blockade gate error (κ/g, γ/g) | Pauli ~10⁻⁴–10⁻³ |
| Atomic emission / trap scattering / gas collisions | ~10⁻⁷–10⁻⁵ |
| Cavity drift + laser phase noise (budgeted) | ~10⁻⁴ |
| Detector dark counts | ~10⁻⁷ |
| Cosmic rays | ~10⁻⁶/patch (code absorbs) |

Logical scaling (erasure-biased surface code, p_th ≈ 0.4 for erasures;
phenomenological p_L ≈ 0.1·d·(p/p_th)^((d+1)/2), capped at 1):

| d | physical qubits/logical (2d²) | p_L/round (p_e = 2 %) | p_L/round (p_e = 0.5 %, Q ~ 10⁸) |
|---|---|---|---|
| 5 | 50 | ~10⁻⁴ | ~10⁻⁶ |
| 9 | 162 | ~10⁻⁷ | ~10⁻¹⁰ |
| 13 | 338 | ~10⁻¹⁰ | ~10⁻¹⁵ |

**Swing factors:** ① cavity Q (sets erasure rate; each decade of Q ≈ a decade of
logical performance), ② g/κ (blockade gate fidelity), ③ J vs κ (hop time ≪ 1/κ, else
every hop is an erasure → park idle qubits in atomic memory).

## 9. Computation architecture (hybrid paradigm)

- **Physical qubit:** dual-rail polariton (one excitation shared between two
  modes/sites) → photon loss = **heralded erasure** (detector says "nothing there"),
  far cheaper to correct than Pauli errors. Erasure-biased surface code on top.
- **Single-qubit gates:** resonant optical pulses.
- **Entangling:** deterministic CZ via blockade (anharmonicity shifts the
  two-excitation state) — the atom/emitter's job is to make this deterministic.
- **Bulk computation:** measurement-based — prepare cluster state in the lattice
  (neighbor-only entangling suffices), execute circuits by programmable-basis
  measurements (EOMs) + classical feedforward that only ever drives optical
  modulators. Blockade gates reserved for deterministic resource states (e.g. magic states).
- **One compute round:** (1) load data qubits from atomic memory into polaritons
  (optical cavity/Raman pulse) → (2) entangle/refresh graph via blockade CZ with
  per-link J (connectivity = software) → (3) syndrome extraction: ancilla polaritons
  hop around plaquettes, parity via blockade, single-photon detection → (4) classical
  feedforward applies Pauli frames / optical pulses → (5) park idle logical qubits
  back in atomic memory. Different algorithms = different optical pulse programs
  on the same lattice. **The program is a sequence of pulses at the untouched frequency.**
- **Scaling:** all quantum I/O is optical → modules scale by fiber links (chip-to-chip),
  no cryo plumbing, no per-qubit wiring.

## 10. IBM preliminary validation (platform-independent layers)

Ran on `ibm_kingston` (156 qubits) via `ibm_test_plan/` (see its README; results in
`ibm_test_plan/results/`). ~seconds of billed runtime; queue wait free.

| Exp | Result | Meaning |
|---|---|---|
| target dump (free) | 1q err 2.6×10⁻⁴, 2q err 1.8×10⁻³, readout 1.1×10⁻² | calibrated noise rows for the budget |
| exp1 T1 + readout | T1 = 94.7 µs, readout = 0.42 % | decay/readout rows measured on real hardware |
| exp2 echo vs XY8 | T2 echo 312 µs vs XY8 201 µs | analog of the immunity principle: one echo already refocuses low-frequency noise (extra pulses only add error) — in the optical design this becomes passive (zero spectral overlap) |
| exp3 repetition code d=3/5/7, 20 rounds, real decoder | logical err 13.0 % / 19.1 % / 34.7 % (rises with d) | pipeline works; physical p ≈ 1 % sits **at** the Pauli surface-code threshold (~1 %), so no suppression yet |
| exp4 teleportation + 6-qubit cluster | teleport fidelity 81.5 %, cluster fidelity 94.1 % | measurement-based paradigm works on real hardware |
| exp5 depth-10 CZ-heavy circuit vs ideal | TVD 0.175 → ~1.7 %/layer | effective 2q error under crosstalk = the target spec for the blockade CZ (g/κ) |

**Key quantitative argument this supports:** IBM's noise is Pauli-dominated at ~1 %,
at its threshold — hence exp3's rising logical error. This concept's dominant error
is *heralded erasure* with threshold ~40–50 %, giving ~40× headroom in error **type**:
even 2–4 %/round erasure needs only d ≈ 9–13 (see `results/budget_scaling.png`, dashed
curves). What IBM cannot test: the optical window itself (microwave+cryo hardware) —
that is the custom-hardware claim, tested by the falsifiable prediction in §6.

## 11. Prototype plan (next step)

3–9-site device (a few photonic-crystal cavities + emitters) to measure the three
swing factors and run the falsifiable test:

1. **g²(0) at 300 K on a single loaded cavity** (blockade gold standard — no
   verified 300 K high-Q demo exists yet; see `research/D-state-emitter-memo.md`).
2. **Cavity Q** (target ≥ 10⁷–10⁸) — sets the erasure row.
3. **g/κ and γ at 300 K** with the chosen emitter (A2 primary: NV⁻ in ¹²C diamond,
   calc g/κ ≈ 239, g/γ ≈ 11; A1: trapped atom at field max) — sets blockade gate fidelity.
4. **Loaded-Q + emitter QE vs spacer thickness** (surface-quenching check; hBN
   spacer + 5–10 nm ALD Al₂O₃/HfO₂), **spectral-diffusion width** at 300 K,
   **spin T₁/T₂** at 300 K (memory row).
5. **Immunity test:** inject RF / vibrate / unshield → logical error flat; shine
   resonant light into a cavity → error rises. Flat-then-rises = the concept works.

## 12. Open problems / risks

- Atom–chip proximity at 300 K (A1): surface forces, chip heating, atom loss →
  nanofiber traps, wide-bandgap materials, or topology B with larger-mode coupling.
- RT strong coupling for solid-state emitters (A2): g > γ_phonon was the least-proven
  number in the budget; the emitter study (`research/D-state-emitter-memo.md`) puts
  NV⁻/¹²C at g/γ ≈ 11 (EXTRAPOLATED seed values), but no 300 K high-Q g²(0) < 0.5
  demo exists — prototype measurement #1 closes this.
- Fabrication disorder: band gap + per-site tuning mitigates; binning for A2.
- Microwave spin control for A2 weakens the all-optical story for the memory layer.
- Rydberg blackbody at 300 K (τ ~ 30 µs): fine for ns–µs gates, never for storage.
- All control-chain phase noise (lasers, EOMs, AWGs) must be locked to ULE/atomic
  references; budgeted ~10⁻⁴/gate.

## 13. File map

- `ibm_test_plan/` — IBM validation code + results (`results/*.json`, `budget_scaling.png`)
- `sim/` — free QuTiP simulation of the concept (blockade, band gap, noise immunity, Mott transition): `sim/run_all.py`, figures in `sim/figures/`, data in `sim/results/`
- `paper/` — write-up draft + poster outline (`paper/draft.md`, `paper/poster-outline.md`)
- `research/` — research prompt for emitter-host chemistry investigation (`research/emitter-chemistry-prompt.md`)
- This document: `docs/hybrid-optical-lattice-quantum-computer.md`
