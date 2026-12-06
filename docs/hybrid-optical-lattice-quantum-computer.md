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

### 3.1 Materials / bill of materials (concept level)

Subsystem-by-subsystem material choices, each tied to a noise row or constraint.
Chemistry details and recipes: `research/D-state-emitter-memo.md` + `emitter_recipes.*`.

| Subsystem | Material | Why (constraint it serves) |
|---|---|---|
| Photonic chip: PhC cavities + waveguides (suspended membrane) | **SiN** (low-loss, Q up to 10⁷–10⁸ in L3 cavities, CMOS-compatible) — or **diamond** PhC if emitters are in-situ group-IV; **4H-SiC** as telecom (~1100 nm) alternative | crystalline, low-TLS materials → cavity-drift row (§6); band gap → D1 Purcell suppression |
| Emitter host (A2, optical gate layer) | **¹²C-enriched CVD diamond with group-IV defects (SiV/GeV/SnV)** in-situ in the PhC cavity — preferred per §6.2 (ZPL fraction ~80 %, inversion symmetry → D3 second-order only, demonstrated strong coupling) | D2 (low Huang–Rhys), D3 (no first-order Stark) |
| Emitter host (memory layer) | **NV⁻ in ¹²C diamond** or **V_Si in 4H-SiC** (telecom) — best measured spin T₁ ~ ms at 300 K | memory row; microwave clock transition, echo-refocused |
| Emitter creation | group-IV: implant Si/Ge/Sn + high-T anneal; NV⁻: 2 MeV e⁻ irradiation ~10¹⁷ e/cm² + 800–1000 °C vacuum anneal ~2 h | yield/binning (§12) |
| Surface passivation | **H-termination + 5–10 nm ALD Al₂O₃ or HfO₂**; thin **hBN spacer** between emitter and cavity wall | D3 charge noise/spectral diffusion; quenching < 100 nm |
| Isotope engineering | ¹²C diamond (kills ¹³C nuclear-spin bath), ¹⁵N | spin T₂, spectral diffusion |
| Interconnects | SiN waveguides on-chip; tapered/lensed **fibers**; **Faraday isolators + narrowband filters** on every fiber feedthrough | ambient-light row (§6); back-reflection isolation |
| Packaging | light-tight, EMI-shielded box; **mu-metal** shields around spin-memory region; vibration-isolation mounts; filtered electrical feedthroughs | RF/EMI row, vibration row, magnetic noise on clock states |
| Single-photon detectors | **Si SPADs** (room temperature, visible/near-IR — pick emitter λ to stay off telecom-InGaAs) — or **SNSPDs** if a small cryostat is used *for readout only* | D4 rule: SNSPDs allowed as detectors (absorption intended, no state held); readout row ~10⁻⁷ dark counts |
| Per-site cavity tuning | thermal microheaters or free-carrier (electro-optic) tuning, steered by control light; MEMS in Si | sets J per link (§4 knobs); drift recalibration |
| Control chain | CW lasers locked to ULE/atomic references, EOMs, AWGs, FPGA for the surface-code decoder | phase-noise row ~10⁻⁴/gate (§12); **all non-superconducting** |
| A1 variant only | UHV chamber ~10⁻¹¹ torr, tweezer optics (Rb/Cs D lines), nanofiber or chip traps | blackbody row on hyperfine memory; atom loss |
| **Excluded by design** | **no superconducting films/junctions anywhere in the optical path** (D4: 385 THz photon breaks ~4400 Cooper pairs in Al) | categorical, §6.1 D4 |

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

### 6.1 In-band / material error channels — precise definitions

The gap stack (§5) only blocks *radiative, out-of-band* perturbations. Four
channels are **in-band or non-radiative** and therefore need their own
definitions and mitigations. These are the channels the design must be honest
about.

**D1 — Spontaneous emission (radiative decay of the emitter).** An excited
two-level emitter in vacuum decays at the Wigner–Weisskopf rate
γ_rad = ω_q³|μ|²/(3πε₀ℏc³), which scales as ω³. At the qubit frequency
ω_q/2π ≈ 385 THz with |μ| ~ 5 D this gives γ_rad/2π ~ 10–20 MHz (e.g. NV⁻:
τ ≈ 12 ns → ~13 MHz); the *same* emitter at 6 GHz would radiate ~10⁸× slower.
So the qubit transition itself radiates — this is **in-band by definition** (it
is the qubit frequency) and no spectral gap can remove it. In our design it is
the intended, *heralded* erasure channel: a lost excitation is detectable (no
photon in the expected channel), so it converts to an erasure the
erasure-biased code handles (threshold ~40 %). Controls: the photonic band gap
suppresses decay into all non-cavity modes (Purcell suppression F_p < 1), while
the cavity Purcell-enhances decay into the readout waveguide
(F_p = 3Q(λ/n)³/(4π²V) ~ 10²–10³ at Q = 10⁷, V ≈ 0.5(λ/n)³), and idle qubits
park in spin clock states whose radiative rate is ~0 (T₁ ~ hours). Residual:
quantum efficiency of the ZPL (Debye–Waller factor, see D2) — budgeted in the
emitter-decay row ~10⁻⁶–10⁻⁷ (atoms) / ~10⁻²–10⁻¹ sideband loss (defects).

**D2 — Solid-state phonons at 300 K.** Electron–phonon coupling (Huang–Rhys)
acts on the emitter in two ways: (i) **homogeneous broadening** of the
zero-phonon line via one-/two-phonon Raman scattering, γ_phonon(T). At 300 K,
phonon modes up to kT = 25.8 meV = 6.2 THz are thermally occupied (n ≈ 1), so
any defect coupled to acoustic phonons in that range sees an effective thermal
bath: measured γ_phonon/2π ~ 1 GHz (NV⁻) up to 100+ GHz (TMDC vacancies, hBN
V_B⁻) at 300 K. This is why the emitter study found **g > γ_phonon is the
binding constraint** on blockade. (ii) **Phonon sideband**: only the
Debye–Waller fraction of emission stays in the ZPL; the rest leaves as ZPL +
phonon and carries no qubit information — lowering gate/readout QE. **Why the
gap stack doesn't cover it:** phonons are lattice vibrations inside the host
crystal, not photons — a photonic band gap does nothing to them. The optical
window empties *radiative* modes only; phonons are the always-present,
non-radiative in-band channel at 300 K. Mitigation is the emitter choice +
margin (NV⁻/¹²C: calc g/γ ≈ 11), not shielding. Budget rows: emitter linewidth
γ and gate Pauli ~ γ/g.

**D3 — Charge noise (surface/interface charge traps, TLS).** Trapped charges
at surfaces, dangling bonds and adsorbates produce a fluctuating local field
E(t); the defect line shifts by the Stark effect δω ≈ Δμ·E(t) and the cavity
mode shifts via the same two-level systems (ε modulation). Observable
consequences: **spectral diffusion** (ZPL wanders ~GHz over ms–s at 300 K; the
< 100 nm surface layer dominates), **blinking / charge-state switching**
(e.g. NV⁻ ↔ NV⁰), and cavity frequency drift (recalibration cadence). It also
causes **quenching**: an emitter within ~100 nm of a lossy surface loses
quantum efficiency to surface modes. **Why the gap stack doesn't cover it:**
it is quasi-static (DC–MHz) *local field* noise acting directly on the
emitter/cavity — there is no frequency to gap. Mitigation is chemical and
structural, not photonic: H-termination, 5–10 nm ALD Al₂O₃/HfO₂ passivation,
isotope engineering (¹²C diamond, ¹⁵N hBN), charge-state control (gating /
chemical potential), hBN spacer layers, and operating at first-order
field-insensitive (clock) points. Budget rows: spectral diffusion + cavity drift
~10⁻⁴/round (see `research/D-state-emitter-memo.md` recipes).

**D4 — Superconductors vs 385 THz light ("shattering").** A superconductor has
a pairing gap 2Δ; a photon with ℏω > 2Δ breaks a Cooper pair into two
quasiparticles. At 385 THz, ℏω = 1.59 meV ≫ 2Δ_Al ≈ 0.36 meV (≡ 88 GHz,
T_c = 1.2 K): every optical photon absorbed in aluminum breaks pairs, and the
excess energy relaxes into a quasiparticle cascade. Quasiparticles tunnel
across Josephson junctions and flip the qubit — T₁ collapse ("quasiparticle
poisoning"). Even Nb (2Δ ≈ 2.4 meV ≡ 585 GHz) suffers from multi-photon and
sub-gap processes. **Design rule:** no superconducting element (qubit,
junction, resonator) may ever be exposed to the optical path — 385 THz light
is effectively ionizing for Cooper pairs. Our architecture satisfies this by
being all-optical (control = lasers, readout = photon counting); note that
superconducting *detectors* (SNSPDs) are fine — absorption is their function
and they hold no quantum state between clicks. This is a categorical
incompatibility excluded by routing/isolation, not a suppressible noise row:
optical-band qubits and superconducting qubits cannot share a volume.

| # | Channel | Mechanism / scale at 300 K | Attacks | Covered by gap stack? | Budget row / mitigation |
|---|---|---|---|---|---|
| D1 | Spontaneous emission | γ_rad = ω³μ²/3πε₀ℏc³; ~10–20 MHz at 385 THz | emitter qubit directly | No — it IS the qubit frequency | heralded erasure (κ + γ)·t_round; band-gap Purcell suppression; spin memory |
| D2 | Phonons | kT = 6.2 THz thermal phonons; γ_phonon ~ 1–100+ GHz | emitter linewidth, QE (sideband) | No — non-radiative | emitter choice (g/γ ≈ 11 calc for NV⁻/¹²C); gate Pauli ~ γ/g |
| D3 | Charge noise / TLS | fluctuating surface E-fields, DC–MHz | line position (spectral diffusion), charge state, cavity frequency | No — quasi-static local field | passivation/ALD/isotopes/spacers; clock points; ~10⁻⁴/round |
| D4 | Superconductors + 385 THz | ℏω = 1.59 meV ≫ 2Δ (pair breaking) | any superconducting qubit in the optical path | No — categorical incompatibility | routing rule: no superconducting elements in optical volume; SNSPDs OK as detectors |

### 6.2 Mitigations / optimizations for D1–D4 (with sim evidence `sim/exp5_inband.py`)

**D1 spontaneous emission → make it heralded, then let the code eat it.** The band
gap suppresses free-space decay (F_p,fs < 1) while the cavity Purcell-enhances
decay into the readout waveguide (F_p ~ 10²–10³ at Q = 10⁷, V ≈ 0.5(λ/n)³), so a
lost excitation almost always produces a *detected* photon in the output — a
heralded erasure, which the erasure-biased surface code tolerates up to ~40 %
(vs ~1 % for Pauli). Sim exp5(B): heralded fraction of lost excitations reaches
~100 % already at band-gap suppression F_bg ≈ 10³ (g = 10κ). Memory qubits park
in spin clock states where
γ_rad ≈ 0 (T₁ ~ hours). Net effect: D1 is not "reduced" — it is *converted* into
the dominant-but-manageable erasure row κ·t_round ≈ 0.5–4 %.

**D2 phonons at 300 K → choose the emitter to maximize the usable margin, and
keep gates short.** γ_phonon cannot be shielded, so optimize two numbers:
(i) **g/γ_phonon** — sim exp5(A) with 300 K phonon dephasing γ_phonon = g/11
(NV⁻ calc margin): g²(0) crosses 0.5 at g/κ ≈ 5 (vs ≈ 3 without dephasing in
exp1) and falls to 0.045 at g/κ = 30 — in-band dephasing shifts the threshold
but does not destroy the gate when g ≫ γ_phonon, it only adds a floor to g²(0); gate time
~π/g ≪ 1/γ_phonon when g ≫ γ_phonon, so the qubit rarely sees the bath during a
gate. (ii) **Debye–Waller / Huang–Rhys** — the ZPL fraction exp(−S) sets how
much emission is coherent: sim exp5(D) gives NV⁻ S ≈ 3.2 → ~4 % ZPL, SiV⁻
S ≈ 0.23 → ~79 %, GeV/SnV ~ 80 %. **Consequence (refines §7): for the optical
gate/readout/entangling layer, centrosymmetric group-IV emitters (SiV/GeV/SnV)
are preferred at 300 K — strong ZPL *and* inversion symmetry (helps D3) — while
NV⁻/¹²C (best measured spin T₁ ~ ms at 300 K, g/γ ≈ 11) or 4H-SiC V_Si serves
as the spin memory layer.** Per-candidate optical gate Pauli ≈ (1 − DW) + γ_phonon/g.

**D3 charge noise / spectral diffusion → chemistry + symmetry + refocusing.**
Passivation (H-termination, 5–10 nm ALD Al₂O₃/HfO₂, hBN spacer) cuts the
surface charge-trap density; ¹²C/¹⁵N isotope engineering removes nuclear-spin
noise; **inversion-symmetric (group-IV) emitters have no first-order Stark
shift**, so charge noise acts only in second order — sim exp5(C) at T = 4/σ:
Ramsey coherence 0.001, spin echo 0.92 (fully refocuses static detuning),
second-order point (effective noise σ/20) 0.91 — i.e. echo/clock operation
recovers essentially all the quasi-static charge noise (limited only by T₂).
Charge-state stability (gating /
chemical-potential control) prevents blinking. Residual budgeted ~10⁻⁴/round.

**D4 superconductors vs 385 THz → hard routing rule, quantified.** One 385 THz
photon carries 1.59 meV ≈ 4400 × 2Δ_Al, i.e. breaks thousands of Cooper pairs;
quasiparticle poisoning then flips any nearby superconducting qubit. Therefore:
**zero superconducting qubits/junctions/resonators in the optical volume** —
control is all-optical (lasers), readout is photon counting; SNSPDs are allowed
*as detectors* (absorption is their function; they hold no state between
clicks). The light-tight box + Faraday-filtered fibers (§6) is simultaneously
the superconductor-protection measure. This is a categorical exclusion, not a
noise row.

**Combined in-band Pauli estimate per round (concept level):** optical gate
≈ (1 − DW) + γ_phonon/g + γ_rad/g·F_bg; memory ≈ spectral-diffusion residual +
echo-refocused; erasure = (κ + γ_fs)·t_round (heralded). With group-IV optical
layer (DW ≈ 0.8, g/2π ~ 6–14 GHz, γ_phonon/2π ~ 1–5 GHz) → gate Pauli ~ 10⁻²,
erasure ~ 0.5–4 % → same d ≈ 9–13 conclusion as §8, now with D1–D4 explicitly
priced in.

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

- The four in-band/material channels (spontaneous emission, 300 K phonons,
  charge noise, superconductor–optical incompatibility) are **defined in §6.1**
  — they are not covered by the gap stack and drive the emitter choice,
  passivation chemistry, and the all-optical routing rule.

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
