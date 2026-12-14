# 31288: sympy/sets and sympy/concrete: code review and bug hunt, 69 verified defects (set operations, Range, image sets, sums, products, guess)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31288](https://github.com/sympy/sympy/issues/31288) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-23 |
| **Updated** | 2026-12-09 |

## Body

> **AI disclosure.** This issue text and the review behind it were produced by an AI agent (Claude Code, models Claude Opus 5.5 and Claude Fable 5.2) at the request of the account owner. Each finding was reproduced twice, first by the pass that found it and then by an independent re-run of its reproducer.

This is a code review and bug hunt of `sympy/sets` and `sympy/concrete`, listing **69 verified defects**: set operations that include or drop the wrong points, wrong `Range` indexing and slicing, wrong subset/disjointness answers, wrong image sets and set arithmetic, wrong sums and products, wrong index manipulations, wrong sequence guesses, crashes on valid input, and hangs. It follows the reviews of `sympy/core` (#31279), `sympy/functions` (#31281), `sympy/series` + `sympy/calculus` (#31282), `sympy/simplify` (#31283), `sympy/solvers` (#31286) and `sympy/integrals` (#31287) and leaves out what is already listed there and in #31275. It is one umbrella issue so the items can be triaged together and split out as needed.

All links and line numbers refer to commit 2542c76f56 (master, 2026-11-20).

### Method

- The packages were split by module and each part was read in full. Hypotheses were confirmed with a minimal reproducer before being kept, and the reproducers were re-run afterwards.
- Set results were checked by membership of many sample points (endpoints, points just inside and outside, rationals and irrationals) against the definition, and symbolic answers by substituting values consistent with the assumptions. `Range` was compared with Python's `range`, image sets with brute-force enumeration, set arithmetic by dense sampling. Sums and products were compared with brute-force evaluation at concrete limits (following the documented Karr convention for reversed limits) and with `mpmath.nsum`/`mpmath.nprod`; sequence guesses were checked against every input term and further terms.
- Fuzzing covered more than 100000 interval pairs, about 5000 `Range` intersections, 3300 random set pairs, 400 product closed forms and 180 finite sums. About 85 hypotheses were checked and refuted; they are not listed.
- Each item was searched for in the existing issues and PRs. Two are already reported, at least in part: H9 = #28577 and P10 = #19220 / #14796 (Integral only; this item covers Sum and Product too). Open PR #31120 appears to fix F10. Another 19 items have a related issue or PR, noted in the item. They are kept here so the cases can be checked when those are resolved.

### Summary

| Area | Items | Examples |
|---|---|---|
| sets/sets.py | 11 (A1-A11) | `Complement({x, 1}, {1})` gives `{x}`; `[0, 1/2) ∪ (0.5, 1]` gives `[0, 1]` (Float and Rational endpoints compared structurally); `Interval(0, x).is_disjoint(Interval(1, 2))` is False; `Interval(0, 1) ^ S.UniversalSet` gives `Interval(0, 1)` |
| sets/fancysets.py, ordinals.py, contains.py | 10 (F1-F10) | `Range(0, oo)[:2]` gives `Range(0, 1)`; `Range(10)[10]` returns 10; `Range(x, x - 5, -2)` drops an element; `Contains(2*y, Interval(0, 1)).as_set()` gives `[0, 1]`; `omega == 1 + omega` with different hashes |
| sets/handlers, conditionset.py, setexpr | 12 (H1-H12) | `{n**2 : n ∈ C} ∩ R` claims to contain `2*I`; `{n + I : n ∈ Z} ∩ Z` is not empty; `[1, 2)**-1` gives `[1/2, 1)`; `[0, 1] - (-oo)` gives `{-oo}`; `imageset(sqrt, [-1, 1])` crashes |
| concrete/summations.py | 11 (S1-S11) | `Sum(1/k, (k, -oo, -1)).doit()` recurses forever; `Sum(k**3, (k, -oo, 0))` gives `oo`; `Sum(exp(-100/k)/k**2, (k, 1, oo)).evalf()` gives 0 (true 0.01), also with `strict=True` |
| concrete/products.py, expr_with_limits.py, expr_with_intlimits.py | 14 (P1-P14) | `Product(sqrt(k - 5), (k, 1, n))` has the wrong sign at n = 2; `doit` leaks the bound variable into limits (`6**k` instead of `6**Abs(k)`); `change_index` changes the value (302400 instead of 2880); `subs` of a function class crashes for every Sum/Product/Integral |
| concrete/guess.py, delta.py, gosper.py | 11 (G1-G11) | Kronecker-delta products lose a range guard; `Sum(KroneckerDelta(2*k, j), (k, 0, 3))` is 1 at j = 1; `rationalize(0.5)` crashes; `guess([1, 1, 2, 1, 1])` returns `[1]` |

Several items name the root cause of an item already filed elsewhere (H9 explains a `function_range` crash noted in #31282; P11 extends P12 of #31282 / C3 of #31017); they are linked in the item.

Each item gives the location, a severity label, a reproducer with the output it produced, the expected result and how it was checked, and the root cause when identified. The items are in the comments below, one collapsible block per item:

- [Comment 1](https://github.com/sympy/sympy/issues/31288#issuecomment-7110673265): A1-H12 (sets/sets.py; sets/fancysets.py, ordinals.py, contains.py; sets/handlers, conditionset.py, setexpr)
- [Comment 2](https://github.com/sympy/sympy/issues/31288#issuecomment-7110675420): S1-G11 (concrete/summations.py; concrete/products.py, expr_with_limits.py, expr_with_intlimits.py; concrete/guess.py, delta.py, gosper.py)

