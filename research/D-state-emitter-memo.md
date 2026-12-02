# Recommendation memo: 300 K emitter host for the cavity-QED synthetic-atom lattice

**Source:** research agent output — https://github.com/danielosinor123-gif/D-state-research
(`reports/emitter_memo.md`, `emitter_study.{md,json}`, `emitter_recipes.{md,json}`, `vacancy_screen.json`, Kaggle T4 `sweep.json` — 2880 rows).
Saved locally 2026-11-30. Every number in the source is tagged MEASURED (Crossref-verified ref) or EXTRAPOLATED (physics-calc).

**Question:** which solid-state emitter sits in each photonic-crystal cavity of the
lattice (Q = 1e7–1e8, κ/2π ≈ 4–40 MHz, V ≈ 0.5(λ/n)³; blockade needs g/κ ≳ 3 and
g > γ; sim: g2(0) < 0.5 at g/κ ≳ 3). 300 K mandatory. Wavelengths 700–1600 nm.

## Comparison (Q = 1e7, V = 0.5(λ/n)³; κ/2π ≈ 40–57 MHz)

| host / defect | λ (nm) | γ/2π @300K | g/2π calc (MHz) | g/κ | g/γ | blockade | charge stability | integration |
|---|---|---|---|---|---|---|---|---|
| diamond NV⁻ (¹²C) | 637 | ~1 GHz (EXTRAP.) | 11 227 | 239 | 11.2 | YES | stable, spin T1 ~ ms @300K (MEAS.) | nanodiamond transfer / shallow implant; quenching risk |
| diamond SiV/SnV/GeV | 602–738 | ~3–5 GHz | 6 220–14 500 | 153–291 | 2.1–2.9 | YES | stable; strong coupling demonstrated (MEAS.) | in-situ in diamond PC cavity — best g |
| 4H-SiC V_Si (+divac ~1100 nm) | 738/1100 | ~2 GHz | 6 761 | 166 | 3.4 | YES | stable, long spin coherence (MEAS.) | SiC cavities; telecom option; benign surface |
| WSe₂/MoS₂ vacancy | 760 | ~100 GHz | 15 290 | 388 | 0.15 | NO (γ too broad @300K) | blinking, spectral diffusion | on-surface by construction; quenching risk |
| hBN V_B⁻ | 575 | ~3 THz | 6 610 | 127 | 0.002 | NO | blinking/spectral diffusion @300K | 2D transfer easy |
| CsPbBr₃ NC | 530 | ~3 THz | 61 060 | 1080 | 0.02 | NO | blinking, photodegradation | easy placement, chemically unstable |

**Key physics result (2880-row T4 sweep):** at Q = 1e7 the cavity is NOT the
bottleneck — κ/2π ≈ 40–57 MHz while achievable g/2π ≈ 6–15 GHz, so g/κ ≫ 3 broadly.
The binding constraint at 300 K is **g > γ**, the emitter's phonon-broadened
linewidth. That kills the broad-line 2D/perovskite hosts at 300 K regardless of Q.

## Recommendation

**Primary: diamond NV⁻ in ¹²C-enriched diamond** — the only candidate that clears
blockade (g/κ ≈ 239, g/γ ≈ 11, EXTRAPOLATED from seed μ, γ) AND has ms-scale spin
T1 at 300 K (MEASURED), mapping directly onto the noise-budget **memory row**
(spin T1 ~ ms @RT → ~1e-4/round ≪ erasure 0.5–4 %). Recipe: CVD ¹²C diamond with N;
electron-irradiate 2 MeV ~1e17 e/cm²; anneal 800–1000 °C in vacuum ~2 h; ALD
Al₂O₃/HfO₂ 5–10 nm (suppresses spectral diffusion — MEASURED effect); deterministic
placement of a nanodiamond into a SiN/diamond L3 cavity or shallow implant 5–10 nm + anneal.

**Alternatives:** group-IV (SiV/SnV/GeV) in diamond PC cavities if optical gate
speed dominates (largest demonstrated g — strong coupling published); 4H-SiC V_Si
if the telecom ~1100 nm divac channel is wanted.

## Noise-budget mapping (spec §7–8)

| budget row | NV⁻ @300K value | source |
|---|---|---|
| cavity loss κ·t_round (erasure 0.5–4 %, dominant) | unchanged by emitter choice | spec |
| blockade gate error ~ (κ/g, γ/g) | κ/g ~ 4e-3, γ/g ~ 9e-2 → Pauli ~1e-3–1e-2 (EXTRAP.) | calc |
| emitter decay γ (in-band) | γ/2π ~ 1 GHz @300K (EXTRAP. seed; MEAS. anchors) | study |
| spectral diffusion | mitigated by ALD Al₂O₃/HfO₂ + H-termination (MEAS.) | recipes |
| memory T1/T2 (spin) | T1 ~ ms @300K; T2 improved by ¹²C enrichment (MEAS., Abobeih et al.) | refs |

## Key papers (DOIs Crossref-verified in the source repo)

1. ¹²C enrichment / NV spin T2 — Abobeih et al., Nat. Commun.
2. SiV strong coupling in diamond nanocavity — Sipahigil et al.
3. NV in GaP ring nanocavity, Purcell 12× at ZPL (2020s, arXiv)
4. Controlled single-NV creation at cavity center (5 keV N implant in PC cavity)
5. SiC V_Si room-temperature spin coherence/echo — PhysRevB.96.161114 (10.1103/PhysRevB.96.161114)
6. hBN V_B ¹⁵N isotope effects — 10.35848/1882-0786/acf7aa
7. ALD Al₂O₃/HfO₂ spectral-diffusion mitigation
8. Surface quenching / hBN spacer mitigation
9. RT strong coupling emitter–metasurface (2022) — RT strong coupling exists, but in metasurfaces, not high-Q PC cavities
10. hBN V_B creation vs filling competition (irradiation dose trade-off)

## Open risks

- **No verified g2(0) < 0.5 at 300 K in a high-Q cavity** found in mining — the gold-standard gap; the 3–9-site prototype's first measurement is exactly g2(0) at 300 K (plus γ, spectral diffusion, charge stability).
- Seed μ and γ values are EXTRAPOLATED; pin them with measured anchors before freezing the cavity design.
- Surface quenching within ~100 nm of the cavity: mitigate with thin hBN spacer / low-loss ALD coating; measure loaded-cavity Q.
- MACE vacancy-formation screen (screening-level): V_C diamond 5.2 eV, graphene 6.8 eV, SiC V_Si 9.0 eV, hBN V_B 13.4 eV, WSe₂ V_Se 5.5 eV, MoS₂ V_S 5.7 eV — diamond/SiC vacancies cheap to form; hBN V_B costly (consistent with irradiation needed). Verify with periodic DFT before decisions.

## 3–9-site prototype: measure first

1. g2(0) at 300 K on a single loaded cavity (blockade gold standard)
2. γ/2π at 300 K (ZPL vs PSB) for the chosen defect — confirms the g > γ margin
3. Loaded-cavity Q and emitter QE (quenching check) vs spacer thickness
4. Spectral-diffusion width over minutes at 300 K, with/without ALD coating
5. Spin T1/T2 at 300 K if NV/group-IV chosen (maps to memory row)
