# 31287: sympy/integrals: code review and bug hunt, 78 verified defects (wrong antiderivatives and definite integrals, transforms, Risch, meijerint)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31287](https://github.com/sympy/sympy/issues/31287) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-23 |
| **Updated** | 2026-11-23 |

## Body

> **AI disclosure.** This issue text and the review behind it were produced by an AI agent (Claude Code, models Claude Opus 5.5 and Claude Fable 5.2) at the request of the account owner. Each finding was reproduced twice, first by the pass that found it and then by an independent re-run of its reproducer.

This is a code review and bug hunt of `sympy/integrals`, listing **78 verified defects**: wrong antiderivatives, wrong definite integrals (including wrong signs), wrong or too weak convergence conditions, wrong Laplace/Mellin/Fourier transforms, false "non-elementary" answers from Risch, wrong polytope integrals, crashes on valid input, and hangs. It follows the reviews of `sympy/core` (#31279), `sympy/functions` (#31281), `sympy/series` + `sympy/calculus` (#31282), `sympy/simplify` (#31283) and `sympy/solvers` (#31286) and leaves out what is already listed there and in #31275. It is one umbrella issue so the items can be triaged together and split out as needed.

All links and line numbers refer to commit 2542c76f56 (master, 2026-11-20).

### Method

- The package was split by module and each part was read in full. Hypotheses were confirmed with a minimal reproducer before being kept, and the reproducers were re-run afterwards.
- Every antiderivative was differentiated and compared with the integrand numerically at random real and complex points (both sides of poles and branch points, and at random allowed parameter values for Piecewise results). Every definite integral and transform was compared with `mpmath.quad` (or `mpmath.invertlaplace` and forward transforms for inverses), and convergence conditions were tested at parameter values where they claim validity. Risch was fed derivatives of known elementary functions, so a "non-elementary" answer is provably wrong. Quadrature rules were checked for exactness on polynomial moments, polytope integrals against exact nested integration.
- Fuzzing covered about 1600 random definite integrals, 1000 antiderivatives through `manualintegrate`, 3200 Risch tower integrands, 750 `meijerint` integrals and 1000 parameter points, and several hundred Laplace and Mellin transforms. About 110 hypotheses were checked and refuted; they are not listed.
- Each item was searched for in the existing issues and PRs. Seven are already reported, at least in part, and are marked in the item: I1 = #29792, M6 = #26502, M8 = #29327, G1 = #30685, G8 = #27586, R6 = #7882 (exponent part), T4 = #16114. Judging from their diffs (not run), open PR #30221 appears to fix R1, R2, R3, R4, R7 and M6, and open PR #31224 appears to fix T1, T4 and T10. Another 30 items have a related issue or PR, noted in the item. They are kept here so the cases can be checked when those are resolved.

### Summary

| Area | Items | Examples |
|---|---|---|
| integrals.py, deltafunctions.py, singularityfunctions.py | 15 (I1-I15) | `integrate(sqrt(x+1)*(x+2), (x, -1/2, 0))` gives -0.7603 instead of +0.7603; the integration variable survives in a definite integral of a `Sum`; `Integral(cos(x+y), (x, 0, 1)).subs(y, x)` captures the bound variable; `Integral(exp(I*x), (x, 0, 2*pi)).is_zero` is False |
| manualintegrate.py | 10 (M1-M10) | `manualintegrate(1/sqrt(3*sin(x)**2 - 1), x)` has derivative `-f`; `1/sqrt(a + x**2)` is `zoo` for x < 0 at a = 0; `log(1/x)/x**2` is wrong for x < 0; an exp-argument substitution loops |
| meijerint.py | 10 (G1-G10) | `integrate((sqrt(x+4)-2)**(3/2)/x**(2/3), (x, 1/2, 2))` gives -12.32i instead of 0.1998; `integrate(sin(x)/((x+1)*(x+2)), (x, 0, oo))` gives -1.348; spurious `I*pi` from `Ei(-x)`; unsound condition simplification accepts divergent integrals |
| risch.py, rde.py, prde.py | 8 (R1-R8) | `risch_integrate` returns `NonElementaryIntegral` for the derivative of `exp(x)*log(exp(x)+1)/x`; `integrate(log(-x)*log(x)/x, x)` is wrong; crash for `log(x + 1)` towers |
| heurisch.py, rationaltools.py, trigonometry.py | 6 (H1-H6) | `integrate(exp(x)*exp(x*sin(a)), x)` is `zoo` at a = 7*pi/2; `integrate(1/((x-a)*(x-1)*(x+2)), x)` is nan at a = 4; `ratint(1/(x**3 - x**2 - 1), x)` takes more than 10 minutes |
| laplace.py | 13 (L1-L13) | wrong table rules for `(a*t + b)**(-3/2)` and `(a*t + b)**n` when a != 1; `t*DiracDelta(t**2 - 1)` gives `s*exp(-s)/2`; the inverse of `s/sqrt(s**2 + 1)` drops `DiracDelta(t)`; crashes after shifts |
| transforms.py, quadrature.py, intpoly.py | 16 (T1-T16) | 3D `polytope_integrate` returns nan for every non-homogeneous polynomial; unexpanded polynomials are integrated wrongly; `inverse_mellin_transform` misses a scaling; Fourier transform at negative k uses the other branch with condition True |

Several items name the root cause of a wrong test expectation already filed in #31275 (G4 for V133/V134) or of another item here (G5 for T7); they are linked in the item.

Each item gives the location, a severity label, a reproducer with the output it produced, the expected result and how it was checked, and the root cause when identified. The items are in the comments below, one collapsible block per item:

- [Comment 1](https://github.com/sympy/sympy/issues/31287#issuecomment-7109115053): I1-M10 (integrals.py, deltafunctions.py, singularityfunctions.py; manualintegrate.py)
- [Comment 2](https://github.com/sympy/sympy/issues/31287#issuecomment-7109117221): G1-H5 (meijerint.py; risch.py, rde.py, prde.py; heurisch.py, rationaltools.py, trigonometry.py)
- [Comment 3](https://github.com/sympy/sympy/issues/31287#issuecomment-7109119221): L1-T16 (laplace.py; transforms.py, quadrature.py, intpoly.py)

