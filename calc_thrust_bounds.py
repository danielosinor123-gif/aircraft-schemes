import math

T0 = 288.15; p0 = 101325.0; rho0 = 1.225; R = 287.05; gamma = 1.4
cp_cold = 1005.0; cp_hot = 1150.0
g = 9.81

def pt_ratio(M, eta=1.0):
    pr = (1 + (gamma - 1) / 2 * M * M) ** (gamma / (gamma - 1))
    return 1 + eta * (pr - 1)

print("=== 1. Static airbreathing ideal specific-thrust ceiling ===")
for Tmax in [2000, 2300, 2600]:
    Ve = math.sqrt(2 * cp_hot * (Tmax - T0))
    print(f"  Tt_max={Tmax} K -> Ve_ideal={Ve:.0f} m/s -> F/m_air = {Ve:.0f} N per kg/s (no losses)")

print("\n=== 2. Demonstrated engines ===")
F135 = 191e3; mdot = 123.0; Af135 = math.pi / 4 * 1.09 ** 2
print(f"  F135 AB: F/m={F135/mdot:.0f} N/(kg/s), F/A_fan={F135/Af135/1e3:.0f} kN/m^2, Ve_eff={F135/mdot:.0f} m/s")
GE9X = 597e3; mdot_g = 1250.0; Af9 = math.pi / 4 * 3.404 ** 2
print(f"  GE9X record: F/m={GE9X/mdot_g:.0f} N/(kg/s), F/A_fan={GE9X/Af9/1e3:.0f} kN/m^2")
print(f"  ratio F/A (F135 vs GE9X): {(F135/Af135)/(GE9X/Af9):.2f}x")

print("\n=== 3. TSFC / thrust per fuel energy ===")
def tsfc_lb_to_gkNs(x):
    return x * 0.4536 / (4.4482 * 3600) * 1e6
for name, tsfc_lb in [("Turbofan cruise ~0.6", 0.6), ("Military dry ~0.7", 0.7), ("Afterburning ~2.0", 2.0)]:
    ts = tsfc_lb_to_gkNs(tsfc_lb)
    LHV = 43e6
    FperW = 1 / (ts / 1e6 * LHV)
    print(f"  {name}: TSFC={ts:.1f} g/(kN s) -> F/fuel_power = {FperW*1e3:.2f} kN per MW of fuel LHV")
for name, Isp in [("Kerolox SL Isp=310s", 310), ("Hydrolox vac Isp=450s", 450), ("Solid Isp=260s", 260)]:
    Ve = Isp * g
    print(f"  {name}: Ve={Ve:.0f} m/s -> F/jet_power = {2/Ve*1e3:.2f} kN/MW")

print("\n=== 4. Ramjet at Mach 3, sea level (rough) ===")
M = 3.0
print(f"  ram total pressure ratio (eta=0.85): {pt_ratio(M,0.85):.1f}, p2={p0*pt_ratio(M,0.85)/1e5:.1f} bar")
Tt2 = T0 * (1 + (gamma - 1) / 2 * M * M)
Tt4 = 2500.0
print(f"  Tt2 after inlet = {Tt2:.0f} K; heat add = {cp_cold*(Tt4-Tt2)/1e6:.2f} MJ/kg")
Ve = math.sqrt(2 * cp_hot * (Tt4 - T0))
print(f"  ideal Ve = {Ve:.0f} m/s; net specific thrust ~ {Ve - M*295:.0f} N/(kg/s)")

print("\n=== 5. Rocket benchmarks ===")
F = 7.25e6; Ve = 3030.0
mdot = F / Ve
print(f"  RD-170 SL: F={F/1e6:.2f} MN, propellant mdot={mdot:.0f} kg/s, jet power={0.5*mdot*Ve**2/1e9:.1f} GW")
Pc = 24.52e6; Cf = 1.75
At = F / (Cf * Pc)
print(f"  total throat area At={At:.3f} m^2; per-chamber (4) throat dia ~ {2*math.sqrt(At/4/math.pi):.2f} m")
print(f"  F/jet_power = {F/(0.5*mdot*Ve**2)*1e3:.3f} kN/MW")

print("\n=== 6. Air-augmented rocket (ejector) static, momentum-conserving ideal ===")
for lam in [2, 4, 7]:
    Ve_r = 2500.0; m_r = 1.0
    Ve_mix = (m_r * Ve_r) / (m_r * (1 + lam))
    mult = (1 + lam) * Ve_mix / Ve_r
    print(f"  entrainment lambda={lam}: thrust multiplier = {mult:.2f} (secondary combustion can add more)")

print("\n=== 7. Compressor loading vs Tt ceiling (static) ===")
for pi in [10, 30, 50]:
    Tc = T0 * pi ** ((gamma - 1) / gamma)
    rem = max(0.0, 2600.0 - Tc)
    Ve = math.sqrt(2 * cp_hot * rem)
    print(f"  pi={pi}: compressor exit T={Tc:.0f} K, residual to 2600 K = {rem:.0f} K, Ve~{Ve:.0f} m/s")
