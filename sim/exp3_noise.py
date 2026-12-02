"""Exp 3 - the immunity claim, in silico.

(a) Thermal noise at the operating frequency: Planck occupation n(f, T).
    Blackbody-induced transition rate of a qubit W ~ n(f0, T).
    At 300 K: microwave (6 GHz) -> n ~ 1e3  (why microwave qubits need cryo)
              optical (385 THz) -> n ~ 1e-27 (why ours needs nothing)
(b) Spectral selectivity of errors: slow LOW-frequency LONGITUDINAL detuning noise
    dephases an idle qubit but is refocused by a spin echo, while TRANSVERSE noise
    with spectral weight AT the transition frequency causes real population transfer
    that echo cannot fix. (The in-silico analog of IBM exp2, on the optical side.)

Implementation note: QuTiP 5 list-H parsing is finicky with multiple array
coefficients, so the echo protocol is evolved in segments (free -> pi pulse ->
free) using pair-only lists [[op, array]], which are robust.
"""
import json
from pathlib import Path

import numpy as np
import qutip as qt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from numpy.fft import rfft, irfft, rfftfreq

H_PLANCK = 6.62607015e-34
K_B = 1.380649e-23

OUT = Path(__file__).parent
FIG = OUT / "figures"; FIG.mkdir(exist_ok=True)
RES = OUT / "results"; RES.mkdir(exist_ok=True)

F0 = 0.5  # qubit frequency in cycles per time unit (well below Nyquist)


def planck_n(f, T):
    x = H_PLANCK * f / (K_B * T)
    return 1.0 / np.expm1(x) if x < 700 else 0.0


def blackbody_rates():
    f_mw, f_opt = 6e9, 385e12
    rows = []
    for T in (300.0, 0.02):
        rows.append({"T_K": T, "n_6GHz": planck_n(f_mw, T), "n_385THz": planck_n(f_opt, T)})
    for r in rows:
        print(f"  T={r['T_K']:>6} K:  n(6 GHz)={r['n_6GHz']:.3e}   n(385 THz)={r['n_385THz']:.3e}")
    return {"f_mw": f_mw, "f_opt": f_opt, "rows": rows}


def ou_noise(rng, M, dt, tau, sigma):
    """Ornstein-Uhlenbeck (low-pass) noise, generated in the frequency domain:
    S(f) ~ 1/(1+(2 pi f tau)^2), then normalized to std sigma. Robust for any tau."""
    white = rng.standard_normal(M)
    F = rfft(white)
    freqs = rfftfreq(M, dt)
    S = 1.0 / (1.0 + (2 * np.pi * freqs * tau) ** 2)
    x = irfft(F * np.sqrt(S), M)
    return x / np.std(x) * sigma


def resonant_noise(rng, M, dt, f0, bw, sigma):
    """White noise band-passed around f0 (spectral weight AT the transition)."""
    white = rng.standard_normal(M)
    F = rfft(white)
    freqs = rfftfreq(M, dt)
    F[np.abs(freqs - f0) > bw] = 0
    x = irfft(F, M)
    return x / np.std(x) * sigma


def qubit_coherence(xi, tlist, echo, omega=2 * np.pi * 0.02):
    """Idle qubit with LONGITUDINAL (detuning) noise xi(t); optional pi echo at T/2.
    Returns (times, complex coherence <sx>+i<sy>). Rotating frame. Segmented evolution."""
    dt = tlist[1] - tlist[0]
    psi = (qt.basis(2, 0) + qt.basis(2, 1)).unit()
    e_ops = [qt.sigmax(), qt.sigmay()]
    if not echo:
        res = qt.sesolve([[0.5 * qt.sigmaz(), xi]], psi, tlist, e_ops=e_ops)
        return tlist, np.array(res.expect[0]) + 1j * np.array(res.expect[1])
    mid = int(np.argmin(np.abs(tlist - tlist[-1] / 2)))
    tg = np.pi / (2 * omega)  # H=omega*sx -> rotation 2*omega*t; pi pulse: tg=pi/(2*omega)
    tp = np.arange(0, tg, dt)
    r1 = qt.sesolve([[0.5 * qt.sigmaz(), xi[:mid]]], psi, tlist[:mid])
    r2 = qt.sesolve(omega * qt.sigmax(), r1.states[-1], tp)
    res = qt.sesolve([[0.5 * qt.sigmaz(), xi[mid:]]], r2.states[-1], tlist[mid:], e_ops=e_ops)
    return tlist[mid:], np.array(res.expect[0]) + 1j * np.array(res.expect[1])


def qubit_population(xr, tlist):
    """Ground-state qubit with TRANSVERSE noise xr(t) (0.5*sx couples |g><->|e>);
    spectral weight at f0 causes REAL transitions. Returns (times, P_e(t))."""
    w0 = 2 * np.pi * F0
    H = [0.5 * w0 * qt.sigmaz(), [0.5 * qt.sigmax(), xr]]
    res = qt.sesolve(H, qt.basis(2, 0), tlist, e_ops=[qt.sigmaz()])
    return tlist, (1 - np.array(res.expect[0])) / 2


def fit_decay(times, y, floor=0.05):
    y = np.clip(np.abs(y), 1e-9, None)
    m = y > floor
    if m.sum() < 5:
        return None
    slope = np.polyfit(times[m], np.log(y[m]), 1)[0]
    return float(-1.0 / slope) if slope < 0 else None


def run_noise_sim(ntraj=60, T=300.0, dt=0.5, sigma_slow=0.1, tau_slow=1e6,
                  sigma_res=0.3, bw=0.1):
    rng = np.random.default_rng(0)
    tlist = np.arange(0, T, dt)
    M = len(tlist)
    c_ram_list, c_echo_list, pe_list = [], [], []
    t_echo = None
    for _ in range(ntraj):
        # quasi-static (low-frequency) detuning noise: one random offset per trajectory.
        # This is inhomogeneous broadening - the classic T2* vs echo demo, no filter needed.
        xi = np.full(M, sigma_slow * rng.standard_normal())
        t_r, c_r = qubit_coherence(xi, tlist, echo=False)
        t_e, c_e = qubit_coherence(xi, tlist, echo=True)
        t_echo = t_e
        c_ram_list.append(c_r)
        c_echo_list.append(c_e)
        xr = resonant_noise(rng, M, dt, F0, bw, sigma_res)
        _, pe = qubit_population(xr, tlist)
        pe_list.append(pe)
    C_ram = np.abs(np.mean(c_ram_list, axis=0))
    C_echo = np.abs(np.mean(c_echo_list, axis=0))
    Pe_res = np.mean(pe_list, axis=0)
    out = {"t_ramsey": tlist.tolist(), "C_ramsey": C_ram.tolist(),
           "t_echo": t_echo.tolist(), "C_echo": C_echo.tolist(),
           "t_pe": tlist.tolist(), "Pe_resonant": Pe_res.tolist(),
           "T2star_ramsey": fit_decay(tlist, C_ram),
           "T2_echo": fit_decay(t_echo, C_echo),
           "C_ramsey_final": float(C_ram[-1]), "C_echo_final": float(C_echo[-1]),
           "Pe_resonant_final": float(Pe_res[-1]),
           "params": {"ntraj": ntraj, "T": T, "dt": dt, "sigma_slow": sigma_slow,
                      "noise_model": "quasi-static per trajectory (tau >> T)",
                      "sigma_res": sigma_res, "bw": bw, "f0": F0}}
    print(f"  slow noise:  T2* (Ramsey) = {out['T2star_ramsey']:.1f}   T2 (echo) = {out['T2_echo']}")
    print(f"    final coherences: C_ramsey(T) = {out['C_ramsey_final']:.3f}   C_echo(T) = {out['C_echo_final']:.3f}")
    print(f"  resonant noise: P_e(T) = {out['Pe_resonant_final']:.3f}  (real transitions; echo cannot fix)")
    return out


def run():
    print("exp3a: blackbody occupation at the qubit frequency")
    bb = blackbody_rates()

    print("exp3b: slow (low-frequency) noise vs resonant noise, echo demo")
    sim = run_noise_sim()

    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    f = np.logspace(6, 15, 400)
    for T, ls in [(300.0, "-"), (0.02, "--")]:
        axes[0].loglog(f, [planck_n(x, T) for x in f], ls, label=f"T = {T} K")
    axes[0].axvline(6e9, color="gray", ls=":", label="6 GHz (microwave qubit)")
    axes[0].axvline(385e12, color="r", ls=":", label="385 THz (optical)")
    axes[0].set_xlabel("frequency (Hz)"); axes[0].set_ylabel("thermal photon number n(f,T)")
    axes[0].set_title("At 300 K the optical band is empty (n ~ 1e-27)")
    axes[0].legend(fontsize=8); axes[0].grid(alpha=0.3, which="both")

    axes[1].plot(sim["t_ramsey"], sim["C_ramsey"], label=f"Ramsey, slow noise (T2* = {sim['T2star_ramsey']:.0f})")
    axes[1].plot(sim["t_echo"], sim["C_echo"], label=f"spin echo, same noise (T2 = {sim['T2_echo']})")
    axes[1].plot(sim["t_pe"], sim["Pe_resonant"], "r-", label=f"resonant transverse noise: P_e(T) = {sim['Pe_resonant_final']:.2f}")
    axes[1].set_xlabel("time"); axes[1].set_ylabel("signal")
    axes[1].set_title("Echo refocuses low-frequency noise; resonant noise causes real transitions")
    axes[1].legend(fontsize=8); axes[1].grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIG / "exp3_noise.png", dpi=120, bbox_inches="tight")

    out = {"blackbody": bb, "noise_sim": sim}
    (RES / "exp3_noise.json").write_text(json.dumps(out))
    print(f"saved {FIG / 'exp3_noise.png'} and {RES / 'exp3_noise.json'}")
    return out


if __name__ == "__main__":
    run()
