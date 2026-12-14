# 31281: sympy/functions: code review and bug hunt, 109 verified defects (wrong values, series, rewrites, assumptions)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31281](https://github.com/sympy/sympy/issues/31281) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-23 |
| **Updated** | 2026-11-29 |

## Body

> **AI disclosure.** This issue text and the review behind it were produced by an AI agent (Claude Code, models Claude Opus 5.5 and Claude Fable 5.2) at the request of the account owner. Each finding was reproduced twice, first by the pass that found it and then by an independent re-run of its reproducer.

This is a code review and bug hunt of `sympy/functions`, listing **109 verified defects**: wrong values and wrong True/False answers, wrong series and limits, rewrites that change the value, crashes on valid input, and hangs. It follows the review of `sympy/core` in #31279 and leaves out what is already listed there and in #31275. It is one umbrella issue so the items can be triaged together and split out as needed.

All links and line numbers refer to commit 2542c76f56 (master, 2026-11-20).

### Method

- `sympy/functions` was split by module and each part was read in full. Hypotheses were confirmed with a minimal reproducer before being kept, and the reproducers were re-run afterwards.
- Values were checked independently: with mpmath at high precision (including complex points and points near and on branch cuts), with exact arithmetic or brute force for combinatorial functions, with `sympy.polys.orthopolys` for polynomials, and for assumption queries with concrete values that satisfy the symbols' assumptions.
- Rewrites, expansions, derivatives and series were fuzzed against numerical evaluation. About 170 hypotheses were checked and refuted; they are not listed.
- Each item was searched for in the existing issues and PRs. Seven are already reported, at least in part: T5 = #30722, H15 (exp part) = #28141, K4 (composite modulus) = #19082, K11 (binomial part) = #19030, Z13 = #27109, J9 = #23548, J11 = #23970. Open PRs already fix J1 and M6 (PRs #30348 and #30938). Another 30 items have a related issue or PR, noted in the item. They are kept here so the cases can be checked when those are resolved.

### Summary

| Area | Items | Examples |
|---|---|---|
| trigonometric.py | 8 (T1-T8) | `tan(x + pi*o/2)` gives `tan(x)` for odd `o`; `sinc(n*pi/2)` gives `I/pi` at n = 2; `asec`/`acsc` series with the wrong sign; `sin(2*x + 3*y).period()` depends on the hash seed |
| hyperbolic.py, exponential.py | 16 (H1-H16) | `limit(sinh(log(x - 1))/x, x, 0)` gives 0 instead of 1; inverse hyperbolic series off by about `pi*I`; `sinh(acoth(x))` has the wrong sign on (-1, 0); wrong `LambertW` `is_real`/`is_finite` |
| complexes.py, piecewise.py | 6 (C1, C1b, C2-C5) | Piecewise integral with a symbolic limit gives 9 instead of 11/2; `sign(1 + I)**2` gives 1; `Abs(sqrt(1 + sqrt(1 + I)))` hangs |
| miscellaneous.py, integers.py, delta/singularity/tensor functions | 12 (M1-M12) | `Max`/`Min` drop the argument that is the extremum; `floor(x) <= 2.0` gives `x < 2`; `DiracDelta` expansion loses roots; `LeviCivita(1, 2, 4)` gives 3 |
| combinatorial | 14 (K1-K14) | `binomial(-3, k)` gives `zoo`; `motzkin(n)` returns M(n-1); `Mod(binomial(10, 8), 100)` gives 5; `binomial(n, k).is_negative` True for odd k |
| error_functions.py, zeta_functions.py | 13 (Z1-Z13) | `zeta(s, oo)` gives 0; `limit(expint(2, x)*x*exp(x), x, oo)` gives `-oo*I` instead of 1; `N(erfcinv(1/10**20))` gives `oo`; `exp_polar`-based rewrites off by `2*pi*I` in half the plane |
| bessel.py, hyper.py, elliptic, Mathieu | 20 (J1-J20) | `hn1(...).rewrite(hankel1)` uses the wrong order; wrong Bessel limits at 0 and oo; `expand_func` gives a finite value for a divergent 2F1 at 1; wrong `meijerg` parameter derivative; `elliptic_pi(1/2, 2, 0)` gives -1.409 instead of 3.034 |
| gamma, beta, orthogonal polynomials, spherical harmonics, B-splines | 20 (G1-G20) | `assoc_legendre(1, -1/2, 3/7)` gives an imaginary value instead of 0.5555; `gegenbauer(n, -1, x)` gives 0; `jacobi(2, -1, -1, x)` gives nan; `assoc_laguerre(5/2, 1, x)` truncates n |

Cross-links: C1 goes wrong inside the Min/Max simplification and is very likely the same defect as M1. A core defect found during this review (`Subs.evalf` recursion) was added to #31279 instead.

Each item gives the location, a severity label, a reproducer with the output it produced, the expected result and how it was checked, and the root cause when identified. The items are in the comments below, one collapsible block per item:

- [Comment 1](https://github.com/sympy/sympy/issues/31281#issuecomment-7101164024): T1-C5 (trigonometric.py; hyperbolic.py, exponential.py; complexes.py, piecewise.py)
- [Comment 2](https://github.com/sympy/sympy/issues/31281#issuecomment-7101166163): M1-K14 (miscellaneous.py, integers.py, delta_functions.py, singularity_functions.py, tensor_functions.py; combinatorial/numbers.py, combinatorial/factorials.py)
- [Comment 3](https://github.com/sympy/sympy/issues/31281#issuecomment-7101168526): Z1-J20 (error_functions.py, zeta_functions.py; bessel.py, hyper.py, elliptic_integrals.py, mathieu_functions.py)
- [Comment 4](https://github.com/sympy/sympy/issues/31281#issuecomment-7101170746): G1-G20 (gamma_functions.py, beta_functions.py, polynomials.py, spherical_harmonics.py, bsplines.py)

