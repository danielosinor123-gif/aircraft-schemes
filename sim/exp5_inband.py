"""exp5: the four in-band/material error channels (spec section 6.1) and their mitigations.

D1 spontaneous emission + D2 phonon broadening:
  (A) driven lossy Jaynes-Cummings cavity with cavity loss kappa (heralded output),
      free-space radiative decay gamma_fs (unheralded loss, suppressed by the band gap),
      and phonon dephasing gamma_ph at 300 K. Sweep g/kappa at fixed g/gamma_ph = 11
      (NV-/12C calc margin) and show photon blockade g2(0) < 0.5 survives for g/kappa >~ 3.
  (B) Purcell split: fraction of lost excitations that are HERALDED (cavity output)
      vs band-gap suppression factor F_bg of free-space decay.
D3 charge noise / spectral diffusion (quasi-static Stark detuning, Monte Carlo):
  Ramsey coherence decay vs spin echo (refocuses static detuning) vs a
  first-order-insensitive ("clock"/centrosymmetric emitter, e.g. group-IV) point
  where the Stark shift is second order -> effective noise sigma/20.
D2 phonon sideband: Debye-Waller factor exp(-S) = ZPL fraction for candidate emitters
  (NV- S~3.2, SiV S~0.23, GeV/SnV S~0.1-0.3, hBN V_B- large) -> coherent emission fraction.
"""
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import qutip as qt

HERE = Path(__file__).parent
FIG = HERE / "figures"; RES = HERE / "results"
FIG.mkdir(exist_ok=True); RES.mkdir(exist_ok=True)


# ---------- Part A+B: driven lossy JC with in-band emitter channels ----------
def jc_steady_state(g, kappa=1.0, gamma_fs=0.03, gamma_ph=None, Omega=0.5, nphot=10):
    if gamma_ph is None:
        gamma_ph = g / 11.0  # NV-/12C calc margin g/gamma_ph ~ 11
    a = qt.tensor(qt.destroy(nphot), qt.qeye(2))
    sm = qt.tensor(qt.qeye(nphot), qt.sigmam())
    sp = sm.dag()
    sz = qt.tensor(qt.qeye(nphot), qt.sigmaz())
    # same drive frame as exp1: wc = wa = -g so the |1,+> polariton is resonant with the
    # cavity drive at 0 while the two-photon state is detuned by ~0.41 g (blockade)
    H = -g * a.dag() * a - g * sp * sm + g * (a.dag() * sm + a * sp) + Omega * (a + a.dag())
    c_ops = [np.sqrt(kappa) * a, np.sqrt(gamma_fs) * sm, np.sqrt(gamma_ph) * sz]
    rho = qt.steadystate(H, c_ops)
    nbar = qt.expect(a.dag() * a, rho)
    g2 = qt.expect(a.dag() * a.dag() * a * a, rho) / nbar**2 if nbar > 1e-12 else np.nan
    pe = qt.expect(sp * sm, rho)
    flux_cav = kappa * nbar          # photons/s leaving via cavity = HERALDED erasure
    flux_fs = gamma_fs * pe          # photons/s lost to free space = unheralded
    return g2, nbar, flux_cav, flux_fs


def part_ab():
    kappa = 1.0
    gs = np.arange(1.0, 30.5, 2.0)
    g2s, herald = [], []
    # gamma_fs fixed at 0.03*kappa (free-space decay suppressed by band gap);
    # gamma_ph = g/11 (NV-/12C calc margin g/gamma_phonon ~ 11)
    for g in gs:
        g2, nbar, fc, ff = jc_steady_state(g, kappa=kappa, gamma_fs=0.03)
        g2s.append(g2)
    g2s = np.array(g2s)
    # threshold: smallest g/kappa with g2 < 0.5
    below = gs[g2s < 0.5]
    g2_threshold = float(below.min()) if len(below) else None

    # Part B: heralded fraction vs band-gap suppression F_bg, fixed g = 10*kappa
    F_bg_list = [1, 3, 10, 30, 100, 300, 1000]
    gB = 10.0
    for F in F_bg_list:
        gamma_fs = 0.3 / F  # bare free-space decay 0.3*kappa, suppressed by band gap
        _, _, fc, ff = jc_steady_state(gB, kappa=kappa, gamma_fs=gamma_fs)
        herald.append(fc / (fc + ff) if (fc + ff) > 0 else np.nan)
    return gs, g2s, g2_threshold, F_bg_list, herald


# ---------- Part C: spectral diffusion (quasi-static Stark noise) ----------
def part_c(M=4000, sigma=1.0, gamma=0.02, clock_factor=20.0, T_max=4.0, nT=25):
    rng = np.random.default_rng(7)
    deltas = rng.normal(0.0, sigma, M)          # static detuning per "device instance"
    Ts = np.linspace(0, T_max, nT)
    C_ramsey, C_echo, C_clock = [], [], []
    sigma_c = sigma / clock_factor               # second-order Stark: ~factor^2 weaker sensitivity
    for T in Ts:
        coh_r = np.mean(np.exp(1j * deltas * T)) * np.exp(-gamma * T)
        # echo: pi pulse at T/2 refocuses a STATIC detuning exactly
        coh_e = np.exp(-gamma * T) * 1.0
        coh_c = np.mean(np.exp(1j * (sigma_c / sigma) * deltas * T)) * np.exp(-gamma * T)
        C_ramsey.append(abs(coh_r)); C_echo.append(abs(coh_e)); C_clock.append(abs(coh_c))
    return Ts, np.array(C_ramsey), np.array(C_echo), np.array(C_clock)


# ---------- Part D: Debye-Waller / Huang-Rhys (ZPL fraction) ----------
def part_d():
    candidates = {  # Huang-Rhys S (literature values, see research/D-state-emitter-memo.md)
        "NV- (diamond)": 3.2,
        "SiV- (diamond)": 0.23,
        "GeV (diamond)": 0.18,
        "SnV (diamond)": 0.25,
        "V_Si (4H-SiC)": 1.0,     # approx, order-of-magnitude
        "V_B- (hBN)": 3.5,       # approx, large sideband
    }
    return candidates, {k: float(np.exp(-S)) for k, S in candidates.items()}


def run():
    gs, g2s, g2_thr, F_list, herald = part_ab()
    Ts, C_r, C_e, C_c = part_c()
    cand, dw = part_d()

    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    ax = axes[0, 0]
    ax.plot(gs, g2s, "o-", ms=4)
    ax.axhline(0.5, color="r", ls="--", lw=1, label="blockade threshold g2(0)=0.5")
    if g2_thr: ax.axvline(g2_thr, color="g", ls=":", lw=1, label=f"crossing at g/kappa ~ {g2_thr:g}")
    ax.set_xlabel("g / kappa"); ax.set_ylabel("g2(0)")
    ax.set_title("A: blockade survives 300 K phonon dephasing\n(gamma_ph = g/11, gamma_fs = 0.03 kappa, resonant drive)")
    ax.legend(fontsize=8); ax.grid(alpha=0.3)

    ax = axes[0, 1]
    ax.plot(F_list, np.array(herald) * 100, "s-", ms=4, color="purple")
    ax.set_xscale("log"); ax.set_xlabel("band-gap suppression of free-space decay F_bg")
    ax.set_ylabel("heralded fraction of lost excitations (%)")
    ax.set_title("B: Purcell split — decay into cavity (heralded) vs free space\n(g = 10 kappa)")
    ax.grid(alpha=0.3)

    ax = axes[1, 0]
    ax.plot(Ts, C_r, "o-", ms=3, label="Ramsey (1st-order Stark)")
    ax.plot(Ts, C_e, "s-", ms=3, label="spin echo (static detuning refocused)")
    ax.plot(Ts, C_c, "^-", ms=3, label="clock / centrosymmetric point (2nd-order, noise/20)")
    ax.set_xlabel("T (1/sigma)"); ax.set_ylabel("coherence |<sigma->|")
    ax.set_title("C: spectral diffusion (quasi-static detuning, Monte Carlo)")
    ax.legend(fontsize=8); ax.grid(alpha=0.3)

    ax = axes[1, 1]
    names = list(dw.keys()); vals = [dw[k] * 100 for k in names]
    ax.bar(names, vals, color="teal")
    ax.set_ylabel("ZPL fraction = exp(-S) (%)"); ax.set_title("D: Debye-Waller factor — coherent (ZPL) emission fraction")
    ax.tick_params(axis="x", rotation=30, labelsize=8); ax.grid(alpha=0.3, axis="y")

    fig.tight_layout()
    fig.savefig(FIG / "exp5_inband.png", dpi=120, bbox_inches="tight")

    out = {
        "A_g2_vs_g_over_kappa": {"g_over_kappa": gs.tolist(), "g2_0": g2s.tolist(),
                                 "g2_crosses_0p5_at_g_over_kappa": g2_thr,
                                 "note": "gamma_ph = g/11 (NV/12C margin), gamma_fs = 0.03*kappa"},
        "B_heralded_fraction_vs_bandgap_suppression": {"F_bg": F_list, "heralded_pct": [100 * h for h in herald],
                                                       "note": "g = 10 kappa, bare gamma_fs = 0.3 kappa"},
        "C_spectral_diffusion": {"T_1_over_sigma": Ts.tolist(), "ramsey": C_r.tolist(), "echo": C_e.tolist(),
                                 "clock_noise_over_20": C_c.tolist()},
        "D_debye_waller_ZPL_pct": dw,
    }
    (RES / "exp5_inband.json").write_text(json.dumps(out, indent=1))
    print(f"saved {FIG / 'exp5_inband.png'} and {RES / 'exp5_inband.json'}")
    print(f"A: g2(0) crosses 0.5 at g/kappa ~ {g2_thr}; g2 at g/kappa=30: {g2s[-1]:.4f}")
    print(f"B: heralded fraction at F_bg=1000: {100 * herald[-1]:.1f}%")
    print(f"C: coherence at T=4/sigma: ramsey={C_r[-1]:.3f}, echo={C_e[-1]:.3f}, clock={C_c[-1]:.3f}")
    print("D: ZPL fraction:", {k: round(v * 100, 1) for k, v in dw.items()})
    return out


if __name__ == "__main__":
    run()
