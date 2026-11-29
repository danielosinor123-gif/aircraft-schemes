# Maximum-Thrust Propulsion: A First-Principles Architecture Study

**Status:** speculative, pre-conceptual research. No hardware implied, no fabrication data, no safety claims.
**Team:** propulsion physicist, thermodynamicist, combustion researcher, turbomachinery engineer, materials scientist, computational scientist, skeptical reviewer.
**Tooling note:** live literature search (websearch) was unavailable during this study (HTTP 402/429). All prior-art citations below were obtained by direct retrieval of accessible reference pages (Wikipedia article last-edited dates and primary citations listed in-line). **A formal patent and worldwide-literature search was NOT performed.** All novelty statements are therefore "not found in the sources consulted", never "never proposed."

---

## 1. Executive verdict

**No fundamentally original architecture was found that defensibly exceeds the thrust ceiling implied by ambient-air thermodynamics and 20th-century materials science, within any finite envelope we were willing to accept.**

The defensible result is negative, and it is quantitative rather than rhetorical:

1. **Absolute thrust is unbounded** in an unrestricted problem (thrust is linear in mass flow and in energy input). A comparison envelope must be fixed before a winner exists.
2. Within a fixed airbreathing envelope (static sea level, frontally bounded, onboard chemical energy only, atmospheric air as working fluid), **maximum sustained thrust is set by three hard limits**: the specific turbine/material temperature ceiling (~2.2–2.6 ×10³ K), the resulting upper bound on exhaust velocity (~2.0–2.3 km/s, derived in §8), and the frontal-area/compressor-ingestion limit. Every architecture that obeys these three is a permuted arrangement of compressor + combustor + nozzle, and each permutation already exists in the literature ≥40 years old.
3. If stored oxidizer is permitted, a **staged-combustion liquid rocket (RD-170 class, 7.25 MN sea level)** beats every airbreather by a factor of ~3–10, because it removes the air-ingestion limit and carries its own energy. This is emphatically **not** an original architecture (first flight 1985, patents and flight articles long public).
4. The single candidate that produces a **substantive, quantified, and non-cosmetic difference** is a **rotating-detonation (pressure-gain) combustion core substituted for the combustor of a max-thrust low-bypass afterburning engine**. It fails a strict originality test: rotating detonation exists since the 1950s (Voitsekhovskii; Nicholls) and turbine-integrated detonation combustors have now been demonstrated (NASA, 2023; GE/Lockheed TBCC with rotating-detonation dual-mode ramjet, 2023; KIT-ITES turbine-integrated RDC, 90 s, 2025).
5. **Verdict on the original-architecture requirement: not met.** We select the detonation-core concept as the strongest *recombination* and report its expected benefit as **15–25 % in fuel-per-thrust and thrust-per-core-size, not in absolute thrust**, with low-to-moderate confidence (§7, §9).

---

## 2. Exact optimization objective and resource envelope

### 2.1 Definitions kept distinct

| Quantity | Meaning | Used here |
|---|---|---|
| Static thrust | Engine at V₀=0, sea level, on stand | **Primary objective (Scenario A)** |
| Net thrust at flight condition | After ram drag at stated M, p, T | Scenario B (Mach 2.5) |
| Peak transient | Short-overload (e.g., overboost) | Not an objective; excluded |
| Sustained | Duration at stated thrust with material survival | **Required modifier** |
| Thrust / engine mass | T/W | Reported, not optimized |
| Thrust / frontal area | kN/m² | Reported, optimized (envelope cap) |
| Thrust / supplied power | kN per MW of chemical or shaft power | Reported |

**Optimized objective:** maximum *sustained net static sea-level thrust*, frontally and mass bounded, all energy carried onboard, atmospheric air as principal working fluid. Net thrust at Mach is reported as a secondary metric and is never used to inflate the static result.

### 2.2 Scenario A — static, airbreathing, onboard energy (primary)

- Ambient: 101.325 kPa, 288.15 K, ρ=1.225 kg/m³, 78 % N₂ / 21 % O₂ / 1 % Ar.
- **Maximum propulsion-system installed frontal (capture) area: 12 m².**
- **Maximum propulsion-system dry mass: 60 t** (fuel, airframe, and vectoring excluded; counted separately).
- Energy: chemical only, carried onboard (LHV ≈ 43 MJ/kg hydrocarbon basis). No oxidizer, no beamed power, no nuclear.
- Required duration: **120 s at full thrust** (launch-assist duty; 600-s endurance variant reported).
- Material ceiling: 2 200–2 600 K gas-side; turbine metal ≤ 1 350 K with cooled-blade technology equivalent to current state of practice.
- Counted toward mass: all turbomachinery, combustor, nozzle, cooling system, fuel system, control system, start system.

### 2.3 Scenario B — same caps, flight condition

- Reference: 12 km, Mach 2.5, 27 kPa-free-stream, ram drag included.
- Same 12 m² / 60 t caps. Purpose: show a winner can silently change if the operating point moves.

### 2.4 Scenario C — oxidizer permitted (control case)

- Same caps relaxed on oxidizer only; propellant onboard.
- Purpose: demonstrate the size of the advantage that stored oxidizer buys, and that its winner is a rocket — i.e. prior art.

### 2.5 Assumptions with the strongest effect on the result

1. **Gas-side temperature ceiling (2.6 K-class assumption)** — dominates everything (see §8.1). If uncooled CMC/oxide single crystals ever allowed 3 200 K sustained, all airbreathing numbers rise ~6 % in velocity and ~12 % in thrust per unit airflow; conclusions unchanged in ranking.
2. **Whether atmospheric air may be the principal working fluid** — if expendable onboard working fluid is allowed (e.g., liquid water or hydrogen as reaction mass heated by a closed-cycle onboard reactor), the compressor-ingestion limit is removed but the material temperature limit is not, and thrust-per-frontal-area falls because hydrogen/water cannot be compressed from 1 atm at 12 m² face at ≥1 kg/s/m² without a compressor.
3. **Duration and whether fuel counts against mass.** Fuel mass is the real constraint on 600-s operation (afterburning TSFC, §8.3).
4. **Escaping the frame entirely** — if the vehicle body must not envelop the engine, airframe drag is uncounted; we explicitly exclude airframe drag and note this makes flight-condition numbers optimistic and static numbers unaffected.

---

## 3. Physical limits and why the objective is or is not bounded

Thrust for any reaction machine obeying mass conservation:

$$F = \dot m_e V_e - \dot m_0 V_0 + (p_e-p_0)A_e$$

**The objective is bounded only if ṁ₀ and the energy supplied are bounded.** With unrestricted ṁ₀ and energy, F is unbounded (an "unlimited-mass-flow heater" is not a concept, it is a fire hose). Within Scenario A the binding limits are:

1. **Working-fluid acquisition (static):** air must be drawn through the face from quiescent ambient. Capture stream-tube area is finite and grows with ṁ; with fixed 12 m² of installed face, ṁ₀ is bounded by compressor pressure-rise loading and surge limits, not by the atmosphere itself.
2. **Energy-addition ceiling per unit airflow:** heat that can be added before gas-side material temperature kills the engine (see §8.1 for the derivation): Δh ≈ cp·(2600−288) ≈ 2.7 MJ/kg max, giving an ideal exhaust velocity ceiling
 $$V_{e,\max} \approx \sqrt{2 c_{p,h}\Delta T} \approx 2.0\text{–}2.3 \text{ km/s},$$
 before turbine bleed, nozzle losses, and pressure terms. Demonstrated machines sit at 1.55 km/s (F135, augmented) and 0.48 km/s (GE9X record, high bypass) per unit mass flow.
3. **Frontal area:** thrust per unit face area is roughly 3× higher for a low-bypass augmented engine (205 kN/m²) than for a high-bypass transport engine (66 kN/m²).
4. **Heat rejection and cooling:** hot-section coolant (compressor air, fuel) must be counted; cooling flow that bypasses the combustor reduces specific thrust by the same fraction it saves the materials.
5. **Structural/rotor limits:** fan tip speed and disk hoop stress cap ṁ per unit annulus area; scaling diameter raises ṁ/A quadratically with radius but tip speed caps it linearly.
6. **Scenario C's bound:** for a rocket, F = C_f·P_c·A_throat, so the limit becomes chamber pressure (≈25 MPa demonstrated, RD-170) and turbopump power per unit thrust (RD-170: ~192 MW of pump shaft power for 7.25 MN).

So the objective is bounded — by materials temperature, frontal area/ingestion, and charger power — and **the same limits bind every candidate family**; there is no family-specific exemption.

---

## 4. Prior-art map (sources consulted; not an exhaustive search)

| # | Mechanism / family | Source & date | Operating principle | Demonstrated / predicted result | Overlap with this study | Difference |
|---|---|---|---|---|---|---|
| 1 | Turbojet + afterburner | Whittle patent 1930; Ohain 1935; F135 spec, PW/DoD, 2010s | Turbomachine + constant-pressure reheat | F135: 191 kN AB, T/W 6.7, F/A 205 kN/m² | Baseline for all airbreathing candidates | None (prior art) |
| 2 | High-bypass turbofan | GE9X / GE90-115B, GE press 2002–2020 | Bypass air for propulsive efficiency | GE9X record 597 kN at 3.4 m fan → 66 kN/m²; 10:1 bypass | Frontal-area counterpoint | None |
| 3 | Pulse detonation | Hoffmann 1940; AFRL *Borealis* Long-EZ flight 31 Jan 2008 (4 tubes, 80 Hz, 890 N) | Isochoric detonation, valved purge | Sustained flight 10 s at low speed; no production PDE | Detonation family | None |
| 4 | Rotating detonation | Voitsekhovskii (1950s); Nicholls (UMich); Wolański review, *Proc. Combust. Inst.* 34, 2013 | Continuous CJ wave on annulus; self-sustaining | NASA RDRE 26 kN full-scale, 251 s (Marshall, 2023); JAXA S-520-31 in-space RDE, 518 N, Isp 290 s (2021); IN Space/AFRL 22 kN LOX/CH₄ (2021) | **Core of the selected recombination** | None at mechanism level |
| 5 | Turbine-integrated RDC | KIT-ITES, Jul 2025 (90 s combustor, 60 s turbine); GE Aerospace/Lockheed RD-DMRJ TBCC (2023); GE–LM hypersonic missile RDE (announced 2026) | Pressure-gain combustor driving/feeding machinery | First credible integration demos; no thrust benchmark published | Same family as our candidate | None |
| 6 | Scramjet | Ferri 1964 (517 N net); CIAM/NASA Kholod (1991–98, >M6.4); X-43A Mach 9.6 (2004); X-51A 210 s at ~M5 (2010–13); BPMI RDE+ODWE hybrid demo (2023) | Supersonic combustion, no moving parts | Flight-proven to M9.6, seconds-long | Flight-envelope upper bound | None |
| 7 | Shcramjet / ODWE | Pratt, Humphrey, Glenn, *JPP* 7(5), 1991; Sislian group (2000s); UCF ODW 3 s stabilization (2021) | Standing oblique detonation | Lab seconds; predicted >M12 benefit | Detonation family | None |
| 8 | Air-augmented rocket / ducted rocket | Brevig, *J. Spacecraft & Rockets* 5(4), 1968; NASA GTX (2002); Meteor missile IOC 2016 (ducted rocket, production) | Fuel-rich rocket exhaust entrains air; secondary combustion | Isp 260 s → >500 s class claims; Meteor in production | Candidate C3 | None |
| 9 | Nuclear thermal rocket | Project Rover/NERVA 1955–1973; NRX/XE 334 kN, 1 100 MW, 1968; Phoebus-2A 4 GW (1968) | Fission heat into H₂, then nozzle | NERVA T/W ≈3–7; Isp 850 s | Rejected candidate | None |
| 10 | Precooled airbreather | Carmichael 1955; LACE (1960s); RB545/HOTOL; SABRE (Reaction Engines) HTX: 1 000 °C→100 °C in <1/20 s (2019); >10 MW thermal (FCT, AFRL, 2022); company bankruptcy 2024 | Helium-loop precooler + rocket chamber | Heat exchanger validated at scale; engine never built | Rejected for static objective | None |
| 11 | Pulsejet family | V-1 (1940s) | Valveless/acoustic self-aspiration | Production, low thrust | Analogue for detonation self-aspiration | None |
| 12 | Adaptive-cycle turbofan | YF120/ADVENT (1970s–2000s); XA100/XA101 | Variable geometry for multi-point efficiency | AETP flight demos 2020s | Not thrust-maximizing (efficiency objective) | None |
| 13 | MHD energy-bypass (Ajax-style) | Russian group, 1990s | Ionize + extract/redirect inlet energy | Papers, no hardware | Rejected | None |

**Separate "not found" from "never proposed":** nothing in §5–§6 was located in the sources above, but a worldwide patent search was not performed; "not found here" is not proof of novelty.

---

## 5. Candidate concepts (generated from the constraints, not from a catalogue)

Each candidate is evaluated against the governing limits of §3 before aesthetics.

### C1 — Scaled low-bypass afterburning turbojet (baseline, *not original*)
- **Description:** turbofan, BPR ~0.3–0.6, EPR ~25–30, annular combustor, LP/LP turbine, convergent–divergent nozzle with upstream-facing flameholders.
- **Energy flow:** fuel → combustor (Tₜ4 ≈ 2 250 K) → turbine bleeds ~25 % compressor flow → nozzle; afterburner adds ~2–4× core fuel to ~2 500 K before the nozzle.
- **Working fluid/momentum:** 100 % atmospheric air; momentum exit ṁₑVₑ ~1.55 km/s per kg/s at static.
- **Architectural difference vs prior art:** none. It is the incumbent.
- **Why it could win:** highest demonstrated thrust per unit face area (205 kN/m²) and per unit mass (T/W 6.7).
- **Why it could fail:** unbounded only by caps; Tₜ4 ceiling and stability margin set its wall.
- **Prior-art overlap:** complete. **Originality: FAILS.**

### C2 — Detonation-core augmented turbofan (selected recombination)
- **Description:** replace the annular combustor (and, in the strongest variant, the afterburner) with a rotating-detonation combustor; a turbine-integrated, pressure-gain core feeding a ventilated/nozzle exhaust. Same inlet, nozzle, shafts, and auxiliaries as C1.
- **Energy flow:** fuel injected into an annular channel, CJ wave periodically converts the charge at near-constant volume; measured pressure gain relative to deflagration raises compressor-exit state or reduces required compressor work for equal thrust.
- **Working fluid/momentum:** atmospheric air only; identical momentum book to C1 with a better internal state.
- **Architectural difference:** *combustion topology*, not fuel, not shroud, not nozzle, not control law — detonation replaces deflagration so that a given heat addition produces a higher stagnation pressure. It changes how the state is made, not where momentum leaves.
- **Minimum assumptions:** fuel/air premixing achievable in the annulus at engine-relevant pressure; blade fatigue survival of the pulsing; a driver stage to start and a purging strategy for high-power starts.
- **Strongest reason to help:** cycle-theory gain 15–25 % in pressure per unit heat; practical translation = higher Tₜ for the same metal temperature, or same Tₜ with less compressor work, or the same thrust with a smaller core (higher thrust/mass).
- **Strongest reason to fail:** wall heat flux and turbine-inlet pulsing cause cooling penalties that swallow the gain; F135-class history (turbine cracks, 2013) shows materials margins are consumed first.
- **Closest prior art:** items 4–5 above (RDE, turbine-integrated RDC, RD-DMRJ). **Overlap: near-complete at the mechanism level; the only claimed novelty is the integration scale and duty cycle, i.e. a recombination. Originality: FAILS the strict test.**

### C3 — Ducted-rocket/ejector static layer on top of a ramjet core
- **Description:** a fuel-rich rocket/generator exhaust entrains atmospheric air in a duct; secondary combustion; transitions to ramjet/turbojet as V rises.
- **Energy flow:** rocket chemical power → entrainment + ignition of added air → second heat release in the duct.
- **Momentum:** stationary air is picked up to mixed exhaust velocity.
- **Architectural difference:** *acquisition* of working fluid by entrainment rather than compressor.
- **Strongest reason it wins at static:** removes the compressor stall floor, gives real thrust at V₀=0, and can use a small rocket to move a much larger air mass.
- **Strongest reason it fails the static envelope:** an honest momentum-conservation analysis (§8.4) shows that **loss-free mixing alone multiplies mass flow but not thrust (×1.00)** — all historical ducted-rocket gains come from secondary combustion and diffuser recovery, both of which consume the same temperature ceiling as C1/C2 and require carried oxidizer.
- **Prior art:** item 8 (Brevig 1968, NASA GTX 2002, Meteor 2016). **Originality: FAILS.**

### C4 — Nuclear-thermal airbreathing hybrid (solid-core NTR heating ingested air)
- **Description:** fission reactor in an atmospheric working-fluid loop (open cycle) feeding a nozzle.
- **Why considered:** removes the ~43 MJ/kg chemical energy ceiling per unit working fluid; allows long duration.
- **Why rejected:** T limited by ~2 900 K refractory fuel/cladding, so Ve ≤ ~2.9 km/s at best with H₂; reactor power-density mass and shielding drive thrust/mass below F135-class; open-cycle atmospheric emission of fission products violates the stated ethical/safety envelope of a research concept and the "immediate surroundings" clause of the brief. Prior art: Rover/NERVA, 1955–1973. **Originality: FAILS (and disqualified on grounds of consequence, not physics).**

### C5 — SABRE-type precooled airbreather
- **Description:** helium-loop precooler + turbo-compressor + rocket chamber, airbreathing then LOX-closed.
- **Why considered for the objective:** high thrust per unit mass (T/W target ~14), and altitude reach.
- **Why rejected for *static* thrust:** the precooler's advantage exists because air is *hot* at Mach 3–5 (1 000 °C class at M5); at static, the inlet air is already 288 K and the precooler is parasitic mass and a large entropy source. Declared objective is static. Prior art: LACE/HOTOL/SABRE, item 10; bankruptcy 2024. **Originality: FAILS.**

### C6 — MHD energy-bypass / electromagnetic acceleration of inlet flow
- **Description:** ionize and accelerate the inlet stream electromagnetically, bypassing thermal limits.
- **Why rejected:** F/P for electromagnetic acceleration at static requires either enormous onboard power (reactor + power conditioning, kW/kg limits) or external infrastructure (excluded by envelope). Prior art: Russian Ajax school, papers only. **Originality: mechanism is textbook (Lorentz force); novelty claim not supported.**

### C7 — Onboard-power working-fluid accelerator (nuclear-electric open-cycle steam)
- **Description:** reactor → electric heaters → inject and expand onboard water as reaction mass.
- **Analysis:** thermal ceiling again caps Ve at ~2 km/s; electric heater mass/power is worse than a gas turbine for the same thrust; water density does help packaging but not F/A. No demonstrated result at any scale. **Originality: it is a familiar thermal rocket; rejected.**

### C8 — Turbine-less self-aspirating detonation array (pulsejet-function PDE)
- **Description:** valveless tubes that self-aspirate air at static, detonate, and exhaust; repetition frequency fixes ṁ.
- **Analysis:** legitimately removes the compressor; measured thrust per unit face is at least an order of magnitude below C1 at 120-s duty because the mean pressure ratio of an acoustic/pulsed cycle is low and vibration loads are severe. Prior art: V-1 pulsejet (1940s), *Borealis* PDE flight (2008). **Rejected on performance, not novelty. Originality: FAILS.**

---

## 6. Equal-basis comparison matrix

Envelope for all rows: 12 m² capture, 60 t propulsion-system mass cap, 120 s full-thrust static, onboard chemical energy, air principal working fluid (Scenario A), and the same stated flight point for Scenario B.

| Candidate | Status of number | Net static thrust | System mass | F/A | F/mass | Input power | Working-fluid use | Thermal burden | Structural demand | Duration | Dominant limit | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 scaled AB turbojet (reference) | Derived from demonstrated engines (F135 scaled) | **≈2.4 MN** | ≈37 t | 205 kN/m² | T/W 6.6 | 467 MW chem. (afterburn) | 123→600 kg/s class, all air | High (nozzle + turbine) | Fan disk tip speed, case | 120 s (fuel-limited) | Tₜ4 ceiling, ṁ/face | High |
| C2 detonation-core AB turbofan | **Analytical estimate** | **≈2.6–3.0 MN** (if gain realized as thrust at fixed area) | ≈32–37 t | 220–240 kN/m² | T/W 7–8 (projected) | 12–25 % less fuel at equal thrust | same as C1 | Higher wall heat flux (detonation) | Pulsing fatigue at HPT | 120 s speculative | Wall heat flux + blade fatigue | **Low–moderate** |
| C3 ducted-rocket layer | Analogy + momentum analysis | ≈1.5–2.5 MN (secondary-combustion dependent) | 30–50 t | 130–210 kN/m² | T/W 3–5 | rocket fuel + secondary fuel | entrained air (λ≈2–4) | Very high (duct) | duct vibration | 120 s | mixing losses, carried oxidizer | Moderate |
| C4 NTR airbreathing | Historical data, scaled | ≈0.7–1.3 MN | >60 t (shielding) | 60–110 kN/m² | T/W 1.5–4 | 0.5–1.1 GW-thermal (NERVA) | air + leakage risk | no chemical heat; neutrons | 2 900 K fuel | hours | power density & mass | Moderate (fails policy) |
| C5 SABRE static | Derived (off-design) | <0.5 MN parasitically degraded | >60 t | — | — | precooler parasitics | air | HX frosting/blockage | HX 16 800 tubes | — | wrong duty point | Moderate |
| C6 MHD bypass | Speculative, unquantified | not estimable | >60 t | — | — | GW-class electric | air | electrode ablation | magnetic containment | — | power density | Very low |
| C7 nuclear-electric water jet | Speculative, unquantified | ≈1–1.8 MN | >60 t | 80–150 kN/m² | <1 | GW-electric | onboard water | moderate | boiler pressure vessel | minutes | heater kW/kg | Very low |
| C8 pulsejet PDE array | Measured (Borealis) × scale | ≈0.2–0.6 MN at 12 m² | 20–40 t | 20–60 kN/m² | <1 | fuel | self-aspirated air | severe acoustic | vibration | seconds | low specific thrust | Moderate |
| Scenario C control: RD-170-class rocket | Demonstrated | **7.25 MN** | 9.75 t | ~470 kN/m² equivalent | T/W 74 | 28.6 GW chem. | onboard propellant | extreme (chamber) | pump power 192 MW | 150 s | P_c × A_throat | High |

**Mismatch warning:** C2's row is an *idealized cycle estimate* compared against C1's *demonstrated performance*; if C2 is derated to its demonstrated state (lab-scale, seconds, no turbine), it falls below C1. No row's ideal bound was compared against another row's demonstrated practice without flagging it here.

**What the matrix says:** the ranking inside the airbreathing envelope is stable: C1 > C2(projected) > C3 > C8, with nuclear and electromagnetic families failing on mass or power density, not principle. The rocket control row wins Scenario C by a factor of ~3 in thrust at 1/4 the engine mass — and is pure prior art.

---

## 7. Selected concept and conceptual operating description

**Selected: C2 — a rotating-detonation pressure-gain core in a max-thrust low-bypass augmented turbofan.** It is selected not for originality (it has none at the mechanism level) but because it is the only candidate that combines (a) a defensible non-zero benefit on the stated objective, (b) all mechanisms at demonstrated scale somewhere in the literature, and (c) no new physics and no new materials claim.

### 7.1 Operating sequence
1. **Ground hold / vent:** all combustion devices dumped, fuel isolated; inlet anti-flap set; compressor allowed to windmill-check.
2. **Start:** electric or APU spool-up of HP core; igniter initates a DDT run-up in the RDC annulus through a transient driver tube (as done in RDE rigs since the 1950s, now routinely).
3. **Wave capture:** injection ratio fixed so that the detonation becomes self-sustaining; FADEC then regulates by throttling mixture around the capture boundary, not by aerodynamic staging.
4. **Steady state:** detonation wave circulates; HPT inlet sees pressure-amplified flow; LP spool drives a bypass stream in an auxiliary duct to modulate specific thrust from ~0.5 to ~1.5 km/s; nozzle area scheduled with nozzle pressure ratio.
5. **Afterburner (optional augmentation):** fuel into the turbine exit for reheat, as in C1; expected to be partially redundant if RDC gain reaches its target.
6. **Shutdown:** fuel cut; wave decays; turbine runs down on shaft inertia; purge and drain.

### 7.2 Subsystems and transfers
- **Acquisition:** variable-axis inlet (like C1); no precooler (that is C5's mistake at static).
- **Compression:** HP compressor partially unloaded by RDC — anticipated trade is <compression work> for <cooling of pulsating walls>.
- **Energy conversion:** CJ wave → high-pressure, high-Tₜ flow → turbine (reduced by the RDC's pressure gain) + LP spool + nozzle kinetic.
- **Momentum exit:** single common nozzle to ambient; all pressure terms attributed to the external control surface at the nozzle exit and counted as F, nothing internal double-counted.
- **Thermal management:** the honest part. Detonation-wall heat flux and periodic thermal shock on the first HPT row require a coolant budget; the plan is to take ~20–25 % of compressor flow as film + convective coolant (same share as C1) and to accept the resulting specific-thrust debit rather than claim it for free.
- **Start/stability:** the RDC has no demonstrated surge line but has a demonstrated failure boundary (wave collapse, "detonation quench" under low mass flux); throttling map must be built empirically.
- **Failure modes:** wave quench at low power (catastrophic thrust loss); blade-root thermal fatigue cracks of the class seen on F135 HPT (2013); combustor wall thermal-shakeout; acoustic resonance with the LP spool.

### 7.3 Why it is reported honestly as a recombination
The mechanism (rotating detonation), the integration (turbine downstream of a detonation combustor), the fuel (kerosene), the nozzle (CD), and the airframe role are each individually demonstrated, cited, and decades older than this document. Nothing at the *system operating principle* level is new. The honest statement of "difference from prior art" is: **a change in combustion topology (deflagrative → detonative) integrated at turbofan scale, with the benefit quantified as a cycle gain rather than as a new effect.**

---

## 8. Governing equations and transparent estimates

All numbers reproducible from `calc_thrust_bounds.py` in this repository (run: `python calc_thrust_bounds.py`). It does arithmetic only; it is not a CFD simulation and establishes nothing about flow physics.

### 8.1 Control volume and the temperature ceiling (the key derivation)
Steady CV around the engine, control surface at nozzle exit:

$$F = \dot m_i (V_e - V_0) + (p_e - p_0)A_e, \qquad \dot m_i=\dot m_0$$

Energy balance with the useful shaft/coolant work extracted W_s and heat rejected Q̇_loss:

$$\dot m_i\!\left(h_{t4}-h_{t0}\right) = \tfrac12\dot m_i\!\left(V_e^{2}-V_0^{2}\right) + W_s + \dot Q_{loss}$$

At static (V₀=0) with W_s minimized for the given stage set and Q̇_loss bounded by what the walls can radiate, the ceiling on exit velocity is dominated by the enthalpy drop available, not by losses:

$$V_{e,\max} \approx \sqrt{2 c_{p,h}(T_{t,\max}-T_0)},\qquad T_{t,\max}\simeq 2\,000\text{–}2\,600\ \mathrm{K}$$

giving **1 984 / 2 151 / 2 306 m/s** for the three Tₜ values. Demonstrated F135 augmented achieves 1 553 N/(kg/s) → 68 % of the 2 300 K ideal — i.e., turbine bleed, cooling, nozzle non-ideality, and fuel-for-air-fraction consume roughly a third. This single limit explains why **no airbreathing architecture can produce order-of-magnitude more thrust from the same air**: ṁVₑ with Vₑ capped at ~2 km/s.

### 8.2 Frontal area results (measured data)
- F135 augmented: 191 kN / 0.933 m² = **205 kN/m²**.
- GE9X record: 597 kN / 9.08 m² = **66 kN/m²**.
→ **low bypass wins frontal area by 3.1×.** Any claim that a high-bypass or "efficiency-first" engine maximizes static thrust is arithmetically wrong.

### 8.3 Benchmarks used as caps
- TSFC conversions and thrust per unit chemical power (§ table): cruise 1.37 kN per MW of fuel LHV; dry 1.17; afterburning 0.41; kerolox SL 0.66 kN per MW of *jet* power, 0.25 kN per MW of fuel LHV.
- RD-170: 7.25 MN, 2 393 kg/s propellant, 11 GW of jet power, 0.169 m² total throat at 24.5 MPa chamber pressure. Thrust of a rocket is therefore bounded by (chamber pressure × throat area × C_f) and pump power, both demonstrated at scale, and neither is improvable by architecture.
- Scenario A sized result: 12 m² × 205 kN/m² = **2.46 MN** at T/W 6.6 → 37 t, fuel ≈ 16.4 t for 120 s at afterburning TSFC. Clean, finite, and entirely prior art.

### 8.4 The ejector result (why C3 does not "cheat" the temperature limit)
Momentum-conservation ideal: primary mass m_r at V_r, stagnant entrained air λ·m_r, perfect loss-free mixing:

$$F = \dot m_e V_e = \frac{(1+\lambda)m_r V_r}{(1+\lambda)} = m_r V_r \quad\Rightarrow\quad \text{multiplier} = 1.00$$

for λ = 2, 4, and 7 (computed). **Entrainment alone buys mass, not thrust.** All observed ducted-rocket gains are secondary combustion and diffuser recovery — both confined to the same ΔT ceiling as §8.1 and requiring carried oxidizer. This is the exact point at which "add an ejector" stops being a loophole.

### 8.5 Compressor vs ceiling at static (Tₜ budget)
At compressor pressure ratio π, exit temperature T_c = T₀π^0.286 (10 → 556 K, 30 → 761 K, 50 → 881 K), leaving 1 719–2 044 K of allowable combustor rise. So the compressor costs at most ~12 % of the ideal velocity budget at π = 50 and ~10 % at π=10 — the *materials*, not turbomachinery, set the wall. That is why turbo/ram-jet recombinations cannot beat the ceiling by clever staging.

### 8.6 Flight Ceiling
Heat release per unit air ≈1.7 MJ/kg; ram kinetic energy ½M²a² equals that near Mach 8, and recombination losses push the practical global ceiling of hydrocarbon/hydrogen airbreathers to roughly **Mach 8–12**, consistent with the shcramjet literature ("beyond Mach 12 predicted better" at increasing uncertainty).

---

## 9. Skeptical review and potential disqualifying findings

An independent reviewer's attacks, and the team's honest replies.

1. **"You just renamed an afterburning turbofan."** For C2: largely true. Admitted in §7.3. The defense is that we *required* the selection to satisfy the objective first and originality second, and that the honest report of failure is the deliverable.
2. **"Your thrust-per-fuel-power metric makes rockets look bad because you ignored oxidizer mass."** Fair; we label it a *jet-power* metric and also report the fuel-LHV rocket figure (0.25 kN/MW) which is the stricter measure. Conclusion unchanged.
3. **"Your frontal-area comparison conflates capture area with fan area."** True and conservative: capture area at static is larger than fan area, so real F/(capture m²) is lower than reported; the *ranking* between low- and high-bypass engines is unaffected.
4. **"Scenario A's 60 t mass cap is arbitrary; with a 600 t engine, thrust is 25 MN."** Correct, and that is exactly why §2.2 caps are stated to be the envelope. The problem is that then holds for any idea.
5. **"Scenario C is unwinnable-by-design in favor of rockets."** Scenario C is a *control*, included to make explicit that allowing stored oxidizer moves the winning architecture to one that is 80 years old — which is itself the strongest evidence against the "original architecture" premise.
6. **"A 15–25 % cycle gain for detonation is literature-known, but you used it as thrust."** Partly flagged. We restate it as: gain in thrust-per-core-mass or fuel-per-thrust; only if realized as thrust at fixed frontal area does it move the headline number, which is an assumption, not a result. **Three assumptions most likely to invalidate the proposal:**
   (i) *the RDC 15–25 % gain survives turbine integration at engine pressure* — evidence for: KIT-ITES turbine-integrated 60–90 s run (2025); evidence against/lacking: no thrust-benchmarked engine exists; falsifier: turbine-integrated RDC demonstrates thrust-per-airflow ≥1.1× a deflagrative combustor at >10 bar. If it fails, C2 = C1, report is a null result.
   (ii) *wall heat flux does not consume the gain through cooling* — evidence for: NASA 251-s full-scale run shows survival is possible; falsifier: coolant budget >35 % of compressor flow at same thrust would erase it.
   (iii) *mechanical survival of pulsating HPT at full-power duty for 120 s* — evidence for: F135-class metal design tolerates high Tₜ; evidence against: F135 HPT cracking at 2013; falsifier: fatigue test at engine-relevant pressure amplitude for 10× full-power pulses shows no detectable crack initiation.
7. **"You assert no prior art without a patent search."** Accepted and stated. Our web bibliographic search was partially blocked (HTTP 402/429 on the search tool), and no Espacenet/USPTO/DPMA/J-PlatPat query was run. The novelty claim is therefore **unverified, not negative**.

**Disqualifying findings overall:** (a) The objective is unbounded without the stated caps, so no "winner" exists absent envelope. (b) The selected concept fails the strict originality requirement. (c) Our thrust-per-fuel-power figure assumes constant combustion efficiency and no ignition loss — not verified for RDC at scale.

---

## 10. Validation plan (research-only; no hardware construction)

| Stage | Content | Evidence it produces | Gate to next stage |
|---|---|---|---|
| V0 | Formal prior-art & patent search (Espacenet, USPTO, J-PlatPat, CNIPA), claim scoping, freedom-to-operate | "not found" upgraded or downgraded | At least two independent searchers, query logs retained |
| V1 | Conservation-law & dimensional checks of §8 equations; symbolic model audit | Reproducible `calc_thrust_bounds.py` output; dimensional consistency | Peer review by an outside propulsion physicist |
| V2 | Closed-form cycle model of C1/C2 with explicit efficiencies, coolant budget, and correction factors | Bounded F, ṁ, TSFC; sensitivity to η_c, η_t, η_b, Tₜ, coolant split | Uncertainty bands that contain the demonstrated F135 rows |
| V3 | Sensitivity & Monte-Carlo across all optimistic parameters (Tₜ, mixing, coolant split, wave capture fraction) | Probability that C2 ≥ C1 at fixed area; if P ≈ 0, stop | Probability distribution, not point value |
| V4 | CFD: 1) axisymmetric deflagration baseline validation vs. published data; 2) unsteady RDC model with stated turbulence/chemistry closure and its validation limits; 3) coupled rotor-stator thermal-fatigue model | Spatial resolution and grid-independence report; comparison with published rig data before prediction | Validation-only mode must pass |
| V5 | Independent specialist review: combustionist, rotating-machinery stress analyst, materials (thermal fatigue), acoustics, licensing counsel | Written findings, not verbal | All three "disqualifying assumptions" (§9) explicitly addressed |
| V6 | *Only after V5:* ground-rig research program at a professional facility — closed-loop, blowdown/instrumented test cells with formal hazard assessment (detonation overpressure, fuel handling, fragmentation, noise), material qualification coupons, non-flight-article. This study does not provide, and must not be read as providing, fabrication-ready data or an experimental procedure. |

**Rules for interpreting any result:** a paper, equation, or CFD printout demonstrates feasibility of *the modeled physics*, never a workable engine. Nothing here should be read as a statement that the concept is safe to construct.

---

## 11. Unresolved questions and the evidence that would change the conclusion

1. **Does pressure-gain combustion retain its advantage with a real, cooled turbine at 10–30 bar?** If a turbine-integrated RDC at engine pressure shows ≤1.05× deflagrative thrust-per-airflow, C2 collapses into C1 and the whole recommendation is voided.
2. **Can wall heat flux be absorbed inside the existing coolant budget?** Quantitative wall-flux data at stationary-turbomachinery-relevant mass fluxes and diameters does not exist in the accessible literature we saw.
3. **Is there any airbreathing hardware that exceeds ~2.2 km/s ideal, 1.6 km/s demonstrated, exit velocity?** If a refractory composite allows 2 800–3 100 K sustained, C1/C2 numbers rise ~12–15 %; the ranking stays.
4. **Is frontally-bounded static thrust actually the right objective?** If the real requirement is thrust per unit *energy* over flight, the winner moves to a high-bypass or precooled engine and the entire static framing changes.
5. **Prior art:** a thorough patent/confidential-literature sweep could reveal either (a) a turbine-integrated RDC scale claim that removes the residual integration novelty, or (b) an unexpected active concept not present in open sources; both would need reconciliation.

---

## 12. Final answer to the brief's closing question

**Strongest defensible propulsion concept under the stated constraints:** a **low-bypass afterburning turbofan-class engine, scaled to the stated 12 m² / 60 t / 120 s envelope — 2.4–3.0 MN at sea level with a detonation pressure-gain core in its combustor.** If the originality condition is enforced strictly, the answer degrades to: **the best engine is simply a large low-bypass afterburning turbojet (2.4 MN class), which is seventy-year-old technology**, and the detonation variant is a predicted 15–25 % improvement at the mechanism level.

**What makes it meaningfully different from prior art:** at the mechanism level, **nothing verifiably**. The only defensible difference is the integration scale and duty of detonation combustion in a max-thrust (rather than efficiency-seeking) airbreathing core — a recombination, explicitly not a new operating principle, and explicitly unverified by patent search.

**What limits its net thrust:** the gas-side temperature ceiling (2.2–2.6 ×10³ K → ≤2.3 km/s ideal exit velocity), the compressor-ingestion/frontal-area limit (205 kN/m² is the demonstrated airbreathing record per unit face), the rotor/stator cooling budget, and — for any variant that carries oxidizer — chamber pressure and turbopump power. Static thrust is linearly limited by ṁ and the square root of allowable enthalpy rise; those are the whole story.

**Confidence:** **high** in the negative results (the envelope must be capped; the material-temperature ceiling is a real, demonstrated, and century-old wall; the rocket dominance of Scenario C; the frontal-area ranking; the ×1.00 ejector arithmetic). **Low-to-moderate** in the one positive result (15–25 % cycle gain from pressure-gain combustion, and no better than that). **Low** in any originality claim, and formally *unverified* pending a patent search. Anyone planning hardware should treat this document as a literature-and-arithmetic exercise that supports a Stage-0/V-1 program, not an engine design.