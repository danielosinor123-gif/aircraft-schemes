# BUGS / provenance log

## PROV-2026-11-21-07 — [E] figures verified via web search; several corrected; ECON-1 verdict flipped

The first draft of concept.md / passenger-first.md was written when web search was
unavailable and said so. On 2026-11-21 the sources were actually checked:

- X-66/TTBW: "up to 30%" is a SYSTEM-level number (truss alone is 5-10%, NASA SFNP);
  the X-66 flight demonstrator was paused 2025-04 in favor of a thin-wing testbed.
  concept.md corrected.
- D8: "40-50%" was wrong for current tech — configuration alone ~21-30%, up to ~49%
  incl. BLI, ~71% only with N+3 advanced tech. Corrected.
- STARC-ABL: ~12% fuel burn (coupled aeropropulsive model), not "single-digit to 10%". Corrected.
- MAVERIC: "up to 20%" confirmed (Airbus 2020); added the U. Toronto 2016 caveat that
  the BWB fuel advantage is mainly at large sizes — matters for our 76-seat NOVA-BWB.
- ECON-1 inputs updated to Nov-2026 prices (EIA Jet A spot $4.48/gal = $0.124/kWh;
  industrial electricity 9.64 c/kWh Aug 2026). VERDICT FLIPPED: electric energy is now
  0.78x jet fuel per mission (was 1.37x at the old $0.70/L assumption) — energy-cost
  now favors electric at industrial rates; the ~48x battery mass penalty still blocks
  all-battery 1,500 nm. passenger-first.md updated. Prices move — recompute before use.
- Turbulence/boarding/cabin/noise rows in passenger-first.md now carry verified 2025-2026
  statistics (NTSB 2008-2023 injury study; Reading CAT +55%/+41% since 1979; ICAO Ch. 14;
  Heart X1 Jul 2026 flight; 787 6,000 ft cabin). Sources listed in the doc.


## BUG-2026-11-20-06 — stale force-integrator copy reported an unprojected, non-monotonic α sweep

While packaging the refined-mesh α sweep, the scratch copy of
`tools/calc_forces.py` in `/root/cfd-cases/` predated the α-aware update, so the
sweep runs were first reported with forces projected on the **body** x/z axes
instead of the flow-aligned drag/lift axes. That made Cl *decrease* with α
(0.037 → 0.003 over −2°..+6°), which is physically backwards — the alarm that
caught it. **Fix:** repo `tools/calc_forces.py` takes an optional
`alpha_deg` argument (drag dir = (cosα, 0, sinα), lift dir = (−sinα, 0, cosα));
all five α points were recalculated from the saved fields with the fixed
integrator. Deeper diagnosis (logged in `docs/cfd-results.md`): even correctly
projected, Cl stays ≈ 0.003–0.037 because the wing is under-resolved on this
mesh (~1–2 cells across the airfoil) — so the sweep is packaged in
`cfd/drag-polar.json` as **INVALID as a polar**, with Cd kept as fuselage-dominated
[M] and the [T] L/D left UNCONFIRMED. Cold-start α=6 confirmed the lift deficit
is mesh-related, not warm-start.

## BUG-2026-11-19-05 — thin-airfoil integrator: wrong grid spacing flipped the lift sign

First version of `lib/morph.py` sampled the camber slope on a uniform-xi grid
but integrated the Glauert integrals assuming uniform-theta spacing. Result:
NACA 2412 self-test gave alpha_L0 = -1.53 deg (published -2.07) and droop gave
NEGATIVE dCl — physically impossible. Caught by the self-test assertion before
any number was committed. **Fix:** trapezoid over the actual per-interval
dtheta. After fix: alpha_L0 = -2.077 deg (err 0.007 deg, pass), droop A=0.03c
gives dCl = +0.363. The self-test stays in `run()` permanently.

## BUG-2026-11-19-04 — CFD case used nu = 3.27e-5; ISA at 25,000 ft gives 2.805e-5

The first OpenFOAM cases (`tools/cfd-template/constant/transportProperties`,
and the committed `schemes/*/cfd/results.json`) used nu = 3.27e-5 m²/s. Proper
ISA + Sutherland at 25,000 ft gives nu = 2.805e-5 (the old value is ~14% high,
so Re was ~14% low). Impact on the committed [M] results: small — the reported
forces are pressure-dominated at these bluff geometries, and the skin-friction
estimate scales only weakly with Re. **Fix:** template now uses 2.805e-5;
`results.json` is kept as the historical record of the runs as executed
(its `Re` fields used the old nu), with this entry as the provenance note.
Found while writing `lib/wake_filling.py`, which computes ISA properly.

## BUG-2026-11-19-03 — generated blockMeshDict had duplicate/missing faces

`tools/export_mesh.py` emitted a `sides` boundary with faces `(0 3 2 1)` and
`(4 5 6 7)` — those are the z-min and z-max planes (duplicating `bottom`/`top`),
while the actual y-min/y-max faces were missing, so the block would not close.
Found when the first real case needed a hand-written blockMeshDict anyway.
**Fix:** six distinct faces (inlet/outlet/back/front/bottom/top). The runnable
case template now lives in `tools/cfd-template/`.

## BUG-2026-11-19-01 — mirror plane wrong axis: model span 20.5 m instead of 35 m

`Shape.mirror("YZ")` reflects across the YZ plane, which flips **x**, not the span
axis y. The first KESTREL-X1 build therefore had both "wings" on the same side
(measured bbox span 20.5 m vs the 35 m the concept doc claimed).

- **Caught by:** bounding-box check against the documented span (the doc claimed
  35 m; the model said 20.5 m — the mismatch was the alarm).
- **Fix:** `mirror_span()` in `lib/aero.py` uses `mirror("XZ")` (y → −y).
- **Regression gate:** CI asserts both schemes' `*-report.json` bbox span is in
  [34, 36] m on every push.

## PROV-2026-11-19-02 — AI image render unavailable → three-views are model-derived

The three-view render via a paid image API failed (account has no credits). The
`view-*.svg` drawings are instead **orthographic projections exported from the CAD
model itself** — stronger provenance, since they cannot diverge from the model.

## PROV-2026-11-28-01 — labeled 3-D turntable is a software render of the model STL

`schemes/kestrel-x1/view-turntable.gif` (40 frames, 760x560) is produced by
`tools/render_turntable.py`, which reads the committed-source `kestrel-x1.stl`
(regenerated by `model.py`), rotates it about the vertical axis, and draws
painter's-algorithm shaded triangles plus label leader lines anchored at the
`geom.py`/`model.py` coordinates. It is a **deterministic render of the scheme
model — not an AI-generated image** — so it inherits the model's provenance and
cannot show anything the model does not contain. Regenerate any time with:
`/mnt/c/cad-playground/venv/bin/python tools/render_turntable.py` (~2 min,
42,044 triangles).
