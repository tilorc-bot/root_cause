# 31275: Unit tests: 311 test assertions with wrong expected values or that cannot fail, found by cross-checking with Mathematica

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31275](https://github.com/sympy/sympy/issues/31275) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-23 |
| **Updated** | 2026-11-23 |

## Body

> **AI disclosure.** This issue text and the review behind it were produced by an AI agent (Claude Code, model Claude Opus 5.5) at the request of the account owner. Each finding was reported by one checking pass and then confirmed by a second, independent pass that re-derived it with its own Mathematica script and with mpmath. 40 candidate findings did not survive that second pass and are not listed.

This issue lists **311 unit-test assertions that look wrong**, found by cross-checking SymPy's test suite against Wolfram Mathematica 15.0.1. Most are tests whose expected value is mathematically wrong, so the test pins a wrong result. Others are tests that can never fail: a comma in an `assert` that turns the comparison into the message, a bare list asserted for truthiness, a `map` iterator used up before the loop meant to run over it, and similar. It is one umbrella issue so the items can be triaged together and split out as needed.

All file links and line numbers refer to commit 2542c76f56 (master, 2026-11-23). "SymPy now" is what that commit returns.

### Method

- All 625 test files were covered. Most assertions that compute something mathematical (integrals, limits, series, solvers, special functions, assumptions, stats, physics, ...) were re-evaluated in Mathematica, mostly by evaluating both sides at several random real and complex points with a relative tolerance. Symbolic checks (`Simplify`, `FullSimplify`, `Reduce`) were used where numbers were not enough.
- Not every assertion went through Mathematica. In the math packages some were checked only with SymPy and mpmath, and which ones went to Mathematica was not logged per assertion. Printing, codegen, parsing and other packages that don't compute math were only read and scanned for tests that cannot fail. Tests that need pyglet or antlr4 were not run.
- Convention differences were taken into account before reporting: branch cuts, `Heaviside(0) = 1/2`, Fourier and Laplace normalisations, Condon-Shortley phase, SymPy's `acot` convention, and so on. The 8 items marked **convention-dependent** are the weakest and need a maintainer's judgement.
- Each item below gives the assertion, SymPy's current result, why it is wrong, the expected value that would be correct, and a snippet of the Mathematica input and output used to check it.

### Summary

| Kind | Count |
|---|---|
| Wrong expected value | 194 |
| Test cannot fail | 76 |
| XFAIL whose expected value is itself wrong | 31 |
| Convention-dependent, please double-check | 8 |
| Wrong numeric digits | 2 |

| Package | Findings | Package | Findings |
|---|---|---|---|
| solvers | 44 | sets | 7 |
| functions | 42 | matrices | 7 |
| physics | 38 | combinatorics | 7 |
| assumptions | 33 | concrete | 5 |
| integrals | 22 | geometry | 5 |
| stats | 19 | liealgebras | 5 |
| core | 18 | calculus | 3 |
| series | 11 | plotting | 3 |
| utilities | 11 | ntheory, vector, parsing | 2 each |
| simplify | 10 | diffgeom, tensor, crypto, printing, codegen | 1 each |
| polys | 10 | | |

The findings are in the comments below, grouped by package, one collapsible block per package and per item:

- [Comment 1](https://github.com/sympy/sympy/issues/31275#issuecomment-7094017552): V1–V49, assumptions, calculus, codegen, combinatorics, concrete
- [Comment 2](https://github.com/sympy/sympy/issues/31275#issuecomment-7094018940): V50–V69, core, crypto, diffgeom
- [Comment 3](https://github.com/sympy/sympy/issues/31275#issuecomment-7094020301): V70–V111, functions
- [Comment 4](https://github.com/sympy/sympy/issues/31275#issuecomment-7094021728): V112–V152, geometry, integrals, liealgebras, matrices, ntheory
- [Comment 5](https://github.com/sympy/sympy/issues/31275#issuecomment-7094023146): V153–V192, parsing, physics
- [Comment 6](https://github.com/sympy/sympy/issues/31275#issuecomment-7094024471): V193–V234, plotting, polys, printing, series, sets, simplify
- [Comment 7](https://github.com/sympy/sympy/issues/31275#issuecomment-7094025837): V235–V278, solvers
- [Comment 8](https://github.com/sympy/sympy/issues/31275#issuecomment-7094027158): V279–V311, stats, tensor, utilities, vector

### Already reported or addressed elsewhere

These items overlap with an open issue or PR. They are kept in the list so the tests can be checked when those are resolved.

| Item | Test | Open issue / PR |
|---|---|---|
| V1 | assumptions/tests/test_matrices.py:155 | #30900 (E4-6) |
| V5, V29 | assumptions/tests/test_query.py:1301, 2220 | PR #30339 |
| V7 | assumptions/tests/test_query.py:1314 | #30057, PR #30101 |
| V18, V19 | assumptions/tests/test_query.py:1609-1610 | PR #29976 |
| V22, V23, V25 | assumptions/tests/test_query.py:1621, 1624, 1693 | #29480, PR #29965; V23 also #31017 (W11) |
| V30 | assumptions/tests/test_query.py:2401 | #19782, PR #29555 |
| V34 | calculus/tests/test_accumulationbounds.py:185 | #31129, PR #31131 |
| V55 | core/tests/test_assumptions.py:1051 | #30722, PR #30723 |
| V83 | functions/elementary/tests/test_piecewise.py:1195 | related #27379, PR #27396 |
| V96 | functions/special/tests/test_error_functions.py:504 | #31017 (W6), PR #31213 |
| V113 | geometry/tests/test_ellipse.py:195 | #12376, PR #30920 |
| V118 | integrals/tests/test_failing_integrals.py:226 | #20370 |
| V119, V122 | integrals/tests/test_integrals.py:1468, 2083 | related #23566 |
| V141, V143 | liealgebras/tests/test_type_F.py:11, test_weyl_group.py:18 | PR #31193 |
| V142 | liealgebras/tests/test_type_G.py:16 | #30164, PRs #30166, #31193 |
| V144 | matrices/expressions/tests/test_blockmatrix.py:322 | #30900 (E3-4) |
| V146 | matrices/tests/test_eigen.py:174 | #29425, PRs #29498, #29513 |
| V152 | ntheory/tests/test_residue.py:311 | #31240 |
| V153 | parsing/tests/test_latex.py:220 | PR #30550 |
| V155, V158 | physics/continuum_mechanics/tests/test_beam.py:388, 1377 | PR #29441 |
| V188 | physics/units/tests/test_quantities.py:252 | #30810, PRs #30812, #30814 |
| V225 | simplify/tests/test_combsimp.py:36 | #14612 |
| V235 | solvers/diophantine/tests/test_diophantine.py:563 | #31243, PR #31245 |
| V270 | solvers/tests/test_solveset.py:3186 | #10864 |
| V277 | solvers/tests/test_solveset.py:3748 | #30849, PR #30856 |
| V279 | stats/tests/test_continuous_rv.py:242 | #30783, PR #30785 |
| V281 | stats/tests/test_continuous_rv.py:1235 | #30782, PRs #30786, #31085 |
| V308 | utilities/tests/test_wester.py:3013 | #7182 (this item argues the current result is correct) |
| V310, V311 | vector/tests/test_integrals.py:60, 70 | #25408 |

Other related open issues are named in the individual items. The "test cannot fail" items are related to the general issues #5136 and #16997.

