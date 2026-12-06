# sim/ — QuTiP simulation of the hybrid optical-lattice concept

Free, runs on a laptop. Each experiment maps to a section of
`docs/hybrid-optical-lattice-quantum-computer.md`:

| File | Shows | Spec section |
|---|---|---|
| `jch.py` | Jaynes-Cummings-Hubbard Hamiltonian builder (chain/ring, N sites) | §4 physics model |
| `exp1_blockade.py` | JC ladder anharmonicity (~0.59 g) + driven lossy cavity g²(0) < 0.5 when g > κ → photon blockade = the microscopic interaction | §4, §8 |
| `exp2_band.py` | hopping band E(k) = −2J cos k; a detuned defect cavity pulls a localized mode outside the band (band-gap protection, IPR ≈ 1) | §5 protection stack |
| `exp3_noise.py` | (a) Planck occupation at 6 GHz vs 385 THz at 300 K vs 20 mK — why microwave qubits need cryo and optical ones don't; (b) spin echo refocuses low-frequency noise but NOT resonant noise — spectral selectivity of errors, in silico | §2, §6, §10 (IBM exp2 analog) |
| `exp4_mott.py` | Bose-Hubbard ring: density vs chemical potential — integer-filling plateaus (Mott insulator, gapped = protected storage) emerge at large U/J, smooth superfluid at small U/J | §4 phases table |
| `exp5_inband.py` | The four in-band/material channels (spec §6.1) and their mitigations, simulated: (A) blockade g²(0) survives 300 K phonon dephasing when g/γ_phonon ≈ 11; (B) Purcell split — band gap turns unheralded free-space decay into heralded cavity-output erasure; (C) spectral diffusion: echo refocuses static Stark noise, centrosymmetric (group-IV) emitters suppress it to 2nd order; (D) Debye–Waller ZPL fraction per emitter candidate | §6.1 D1–D4 |

## Run

```bash
pip install -r requirements.txt
python run_all.py
```

Outputs: `figures/*.png`, `results/*.json`.

## Ideas to extend (good science-fair material)

- Sweep J/U in the JCH chain and watch the photon Mott transition (1→2 photons/site).
- Add cavity loss κ to exp1 and compute blockade gate error vs g/κ (the budget's swing factor #2).
- Inject RF-band noise into the qubit sim at 300 K with the real Planck spectrum and measure logical error of a small code — the full falsifiable-prediction pipeline.
