# 31282: sympy/series and sympy/calculus: code review and bug hunt, 65 verified defects (limits, Order, fps, Fourier, ranges)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31282](https://github.com/sympy/sympy/issues/31282) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-23 |
| **Updated** | 2026-12-07 |

## Body

> **AI disclosure.** This issue text and the review behind it were produced by an AI agent (Claude Code, models Claude Opus 5.5 and Claude Fable 5.2) at the request of the account owner. Each finding was reproduced twice, first by the pass that found it and then by an independent re-run of its reproducer.

This is a code review and bug hunt of `sympy/series` and `sympy/calculus`, listing **65 verified defects**: wrong limits, wrong order terms and residues, wrong formal power series, wrong sequence and Fourier series results, wrong ranges/extrema/monotonicity answers, crashes on valid input, and hangs. It follows the reviews of `sympy/core` (#31279) and `sympy/functions` (#31281) and leaves out what is already listed there and in #31275. Wrong limits whose root cause is a leading-term bug already filed in #31281 are not repeated here. It is one umbrella issue so the items can be triaged together and split out as needed.

All links and line numbers refer to commit 2542c76f56 (master, 2026-11-20).

### Method

- The packages were split by module and each part was read in full. Hypotheses were confirmed with a minimal reproducer before being kept, and the reproducers were re-run afterwards.
- Values were checked independently: limits by evaluating the expression with mpmath at high precision along points approaching the limit from the right side, residues by numerical contour integrals, power series against `series()` and `mpmath.taylor`, Fourier coefficients with `mpmath.quad` over the given interval, Padé approximants by solving the defining linear system, ranges and monotonicity by dense sampling and concrete counterexamples.
- About 70 groups of hypotheses were checked and refuted, including fuzzing of about 2000 random limits, 700 Order absorption pairs, 2000 AccumBounds operations and 110 random `fps` inputs; they are not listed.
- Each item was searched for in the existing issues and PRs. Two are already reported: L15 = #18543, and P12 = item C3 of #31017. Open PRs already fix O3 (#30843) and S1 (#30922). Another 25 items have a related issue or PR, noted in the item. They are kept here so the cases can be checked when those are resolved.

### Summary

| Area | Items | Examples |
|---|---|---|
| limits.py, gruntz.py, limitseq.py | 17 (L1-L17) | `limit((sqrt(1+y+y*exp(-1/y)) - sqrt(1+y))/y, y, 0)` gives 1/2 instead of 0; `limit_seq(Sum(1/k**2)/Sum(1/k**3), n)` gives `oo` instead of 1.368; for negative `m`, `limit(m + sqrt(m**2 + 1), m, -oo)` gives `-oo`; branch cuts ignored (`I*pi` instead of `-I*pi`) |
| order.py, residues.py, approximants.py, acceleration.py | 12 (O1-O12) | `residue(x**2*exp(1/x), x, 0)` gives 0 instead of 1/6; `pade_approximant(1/(1-x), x, 0, 1, 1)` gives `x**2 + x + 1`; `O(x + y, (x, oo), (y, oo))` absorbs `x*y`; `O(sqrt(x**2+1) - x, (x, oo))` is not `O(1/x)` |
| formal.py | 16 (P1-P16) | `fps((1+x)**3).truncate()` gives `O(x**6)`; halved coefficients (`Ci`: `x**4/192` instead of `x**4/96`); wrong coefficients for `1/(x**2+x+1)`; free constants in `fps(sin(x)**3)`; `fps(2**x)` crashes |
| sequences.py, fourier.py | 9 (S1-S9) | `RecursiveSeq` with `start=5` gives `[0, 1, 13, 2, 3]`; adding Fourier series in different variables mixes them; `s.shiftx(1) - s.shift(1)` gives 0 for two different series |
| sympy/calculus | 11 (U1-U11) | `function_range(sqrt(x**2), x, Interval(-1, 1))` gives `{1}`; `is_decreasing(acot(x), Interval(-1, 1))` is True; `is_convex(tan(x), x, domain=Interval(0, 1))` hangs; `euler_equations` crashes when the Lagrangian contains `exp` or `sin` |

Several limit findings (L3, L7, L8, L9 and part of L1) and P12 have their root cause outside these packages (concrete, functions, core); the item names the location.

Each item gives the location, a severity label, a reproducer with the output it produced, the expected result and how it was checked, and the root cause when identified. The items are in the comments below, one collapsible block per item:

- [Comment 1](https://github.com/sympy/sympy/issues/31282#issuecomment-7103071561): L1-O12 (limits.py, gruntz.py, limitseq.py; order.py, residues.py, approximants.py, acceleration.py, kauers.py)
- [Comment 2](https://github.com/sympy/sympy/issues/31282#issuecomment-7103074232): P1-U11 (formal.py (fps); sequences.py, fourier.py; sympy/calculus: util.py, accumulationbounds.py, singularities.py, euler.py)

