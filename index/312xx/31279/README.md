# 31279: sympy/core: code review and bug hunt, 90 verified defects (wrong results, crashes, broken invariants)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31279](https://github.com/sympy/sympy/issues/31279) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2026-11-23 |
| **Updated** | 2026-11-23 |

## Body

> **AI disclosure.** This issue text and the review behind it were produced by an AI agent (Claude Code, models Claude Opus 5.5 and Claude Fable 5.2) at the request of the account owner. Each finding was reproduced twice, first by the pass that found it and then by an independent re-run of its reproducer.

This is a code review and bug hunt of `sympy/core`, listing **90 verified defects**: wrong results (values and True/False answers), crashes on valid input, hangs, and broken invariants (`==` vs `hash`, ordering, pickling, results that depend on argument order). It is one umbrella issue so the items can be triaged together and split out as needed.

All links and line numbers refer to commit 2542c76f56 (master, 2026-11-20).

### Method

- `sympy/core` was split by module and each part was read in full. Hypotheses were confirmed with a minimal reproducer before being kept, and every reproducer was re-run afterwards.
- Values were checked independently: with mpmath at much higher precision, with exact Python arithmetic (`fractions.Fraction`, `int`, `Decimal`), and for assumption queries with concrete values that satisfy the symbols' assumptions.
- Invariants were fuzzed: hash/eq/`compare` consistency, pickle round trips, simultaneous `subs` vs `xreplace`, `match` round trips, `as_independent`/`as_numer_denom` recombination, assumption answers against concrete witnesses, and `evalf` at n digits against mpmath at 3n digits. About 140 hypotheses were checked and refuted; they are not listed.
- Each item was searched for in the existing issues. Three were already reported (R2 = #29413, P7 = #30718, R4 = #17555, which A4 shares a root cause with); B5 shares its root cause with #22142 and #21773, and E3, E7, A5, F7 and P12 link related issues.

### Summary

| Area | Items | Examples |
|---|---|---|
| numbers.py, intfunc.py | 18 (N1-N18) | `divmod(Rational(-2,3), Rational(1,3))` gives `(-3, 1/3)`; `Float(1e20) % Float(3)` gives `0`; `Rational(float('nan'))` gives `0`; `zoo**oo` gives `0`; `comp(1, 1.5)` is True |
| expr.py | 13 (E1-E13) | `int(-3 - pi/10**20)` gives `-4`; `round()` wrong just off a tie; `atan2(x, x).is_constant()` is True; `(sin(x)**2 + cos(x)**2).lseries(x)` hangs |
| function.py, containers.py, multidimensional.py | 16 (F1-F17, no F13) | `f(g(x), g(x)).diff(x)` is twice the true value; `Lambda` captures bound variables; `Subs.doit` drops a substitution; equal `Dict`s give different lookups |
| basic.py and infrastructure | 12 (B1-B12) | `f(f(f(x))).replace(f, lambda t: t)` gives `f(f(x))`; `is_same` stops at the first pair of numbers (so a test in test_integrals.py checks nothing); results depend on input order for same-name symbols with different assumptions; pickled `Wild` loses `exclude` |
| add.py, mul.py, exprtools.py | 7 (A1-A7) | `Max(1/(p*q), 1)` returns `1/(p*q)` for positive integers p, q; `(n/3).is_integer` is False for even n; `(f(oo) - oo).subs(oo, y)` leaves `f(oo)` |
| power.py, mod.py, evalf.py | 15 (P1-P15) | `Sum((-40)**n/factorial(n), (n, 0, oo)).evalf()` gives `2.25e-5` instead of `4.25e-18`, also with `strict=True` (regression from #30591); wrong digits with `strict=True` for huge exponents, trig of complex arguments, and near the negative real axis; false `is_*` answers for powers |
| relational.py, assumptions | 9 (R1-R10, no R7) | `Eq(zoo, z)` is False, so `solveset(Eq(z, zoo), z)` is `EmptySet`; `Ge(0, ie)` is True for an infinite real `ie` of unknown sign; impossible assumption sets accepted |

Cross-links: A4 and R4 share a root cause in `Mul._eval_pos_neg`. B6 was found from both the basic.py and the symbol.py side.

Each item gives the location, a severity label, a reproducer with the output it produced, the expected result and how it was checked, and the root cause when identified. The items are in the comments below, one collapsible block per item:

- [Comment 1](https://github.com/sympy/sympy/issues/31279#issuecomment-7097858544): N1-N18, E1-E13, F1-F17
- [Comment 2](https://github.com/sympy/sympy/issues/31279#issuecomment-7097860624): B1-B12, A1-A7, P1-P15, R1-R10

