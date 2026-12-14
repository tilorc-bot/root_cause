# 31301: sympy/physics: code review and bug hunt, 119 verified defects (control, beams, quantum, vector, mechanics, units, optics/hep, biomechanics)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31301](https://github.com/sympy/sympy/issues/31301) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-24 |
| **Updated** | 2026-11-28 |

## Body

> **AI disclosure.** This issue text and the review behind it were produced by an AI agent (Claude Code, models Claude Opus 5.5 and Claude Fable 5.2) at the request of the account owner. Each finding was reproduced twice, first by the pass that found it and then by an independent re-run of its reproducer.

This is a code review and bug hunt of `sympy/physics`, listing **119 verified defects**: wrong transfer-function interconnections and responses, wrong beam reactions and deflections, wrong quantum states, density matrices and traces, stale reference-frame orientations, wrong linearised equations of motion, wrong unit conversions and dimension checks, wrong Dirac traces and optics formulas, a wrong muscle force, crashes on valid input, and hangs. It follows the reviews of `sympy/core` (#31279), `sympy/functions` (#31281), `sympy/series` + `sympy/calculus` (#31282), `sympy/simplify` (#31283), `sympy/solvers` (#31286), `sympy/integrals` (#31287), `sympy/sets` + `sympy/concrete` (#31288), `sympy/polys` (#31289), `sympy/assumptions` + `sympy/logic` (#31291), `sympy/stats` (#31294) and `sympy/ntheory` + `sympy/combinatorics` (#31296), and leaves out what is already listed there and in #31275 and #30844 (printing). It is one umbrella issue so the items can be triaged together and split out as needed.

All links and line numbers refer to commit 2542c76f56 (master, 2026-11-20).

### Method

- The package was split into eight parts (control; continuum mechanics; quantum; vector; mechanics; units; optics, hep and the top-level modules such as wigner, hydrogen and secondquant; biomechanics) and each part was read in full. Hypotheses were confirmed with a minimal reproducer before being kept, and the reproducers were re-run afterwards.
- Results were compared with independent computations:
  - **Control:** scipy.signal, plus numerical root locations for random polynomials.
  - **Beams:** an exact piecewise-polynomial Euler-Bernoulli solver and hand statics for beams, trusses, cables and arches.
  - **Quantum and Dirac algebra:** explicit matrices and numpy for qubits, operators, density matrices, partial traces and Dirac traces; a Jordan-Wigner model for the fermion algebra.
  - **Rotations:** the standard rotation matrices for frames.
  - **Dynamics:** numerical Jacobians and Newton-Euler equations.
  - **Units:** NIST and CODATA values.
  - **Wigner symbols:** independent Racah formulas.
  - **Biomechanics:** the published De Groote 2016 equations.
- About 140 hypotheses were checked and refuted; they are not listed. Some of the core algorithms held up well against these independent checks:
  - Routh tables, the step, impulse and ramp data of strictly proper systems, and TF/state-space round trips
  - uniform-EI beams (102 random configurations)
  - CG coefficients, the Wigner 3j/6j/9j symbols and `wigner_d`
  - DCMs for all rotation orders
  - joint kinematics and Kane/Lagrange agreement
  - the unit values against NIST
  - the hydrogen functions
  - the biomechanics curves and their derivatives
- Each item was searched for in the existing issues and PRs. Six are already reported and are marked in the item: K17 = #28678, V1 and V8 = #23913 (closed, but still reproduces), E4 = #30215, U6 = #24407 (the symptom only) and Q3 = #25980. Open PRs already fix K17 (#30127), U6 and U7 (#30603, #30606) and Q3 (#25984, #26018, #28888), and partly fix B2 (#29441) and B16 (#29571). Another 35 items have a related issue or PR, noted in the item. They are kept here so the cases can be checked when those are resolved.

### Summary

| Area | Items | Examples |
|---|---|---|
| control: lti.py, control_plots.py, routh_table.py | 19 (K1-K19) | `G/(5 + G)` becomes `Feedback(G, 5)` = G/(1 + 5G); impulse responses of biproper systems lose the δ(t) term; `gain_margin` reports 26 dB for systems that never reach -180°; Bode phase unwraps only once; `phase_margin` of 1/(s(s+1)(s+2)) runs about 2 minutes and then crashes |
| continuum_mechanics: beam.py, truss.py, cable.py, arch.py, column.py | 19 (B1-B19) | indeterminate beams with varying I get the uniform-I reactions; joined beams ignore boundary conditions in `deflection()`; `Beam3D` drops point loads and moments from shear and bending; `Cable` point-load tensions wrong; tied-arch bending moment at the crown hinge is 15 instead of 0 |
| quantum | 20 (Q1-Q20) | `TensorProduct(A, B)**2` is `None`; `normal_ordered_form(c*Dagger(a))` is 1; `Density` of a state with complex coefficients is not Hermitian and has trace 0; partial traces lose all coherences; `measure_partial` merges outcomes; `represent(QFT(0, 2), nqubits=3)` disagrees with its own decomposition |
| physics.vector | 12 (V1-V12) | re-orienting a frame leaves stale DCMs and coordinate maps; `divergence(B[0]*A.x, A)` is 0 instead of `cos(q)`; dyadics from different frames with the same name are merged; `kinematic_equations` returns `None` or `[0, 0, 0]`; path search is exponential |
| physics.mechanics | 14 (E1-E14) | `KanesMethod.linearize` doubles some terms (2ω² instead of ω²); `LagrangesMethod` linearisation is wrong for cyclic coordinate orders; Lagrange multiplier signs differ between `eom` and `rhs()`; `TorqueActuator.at_pin_joint` gives √2·T for a non-unit axis |
| units | 13 (U1-U13) | `kilo/kilogram` is 1; `cgs_gauss` uses SI dimensions for `statcoulomb`; the cgs voltage dimension is wrong; 1 S converts to 100 cm/s in cgs; `exp(meter)` has dimension length; `check_dimensions(meter + sin(1))` passes |
| optics, hep, wigner, hydrogen, secondquant and the other top-level modules | 17 (O1-O17) | `gamma_trace` is wrong for 72 of 243 six-gamma traces with repeated momenta; the Mueller matrix of retarders has the wrong sign on S3; `fresnel_coefficients` at normal incidence is `nan`; `BeamParameter` times an ABCD matrix drops n; `FKet` keeps `fermi_level` on the class |
| biomechanics | 5 (I1-I5) | the rigid-tendon model uses the optimal pennation angle (tendon force 9.8% too large); `evalf()` of the De Groote curves returns an unevaluated expression; the damping coefficient `beta` is listed but unused |

Each item gives the location, a severity label, a reproducer with the output it produced, the expected result and how it was checked, and the root cause when identified. The items are in the comments below, one collapsible block per item:

- [Comment 1](https://github.com/sympy/sympy/issues/31301#issuecomment-7125729635): K1-B19 (control: lti.py, control_plots.py, routh_table.py; continuum_mechanics: beam.py, truss.py, cable.py, arch.py, column.py)
- [Comment 2](https://github.com/sympy/sympy/issues/31301#issuecomment-7125731185): Q1-E14 (quantum; physics.vector; physics.mechanics)
- [Comment 3](https://github.com/sympy/sympy/issues/31301#issuecomment-7125732792): U1-I5 (units; optics, hep, wigner, hydrogen, secondquant and the other top-level modules; biomechanics)

