# 31283: sympy/simplify: code review and bug hunt, 45 verified defects (value-changing simplifications, nsimplify, sqrtdenest, hyperexpand, cse)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31283](https://github.com/sympy/sympy/issues/31283) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-23 |
| **Updated** | 2026-12-11 |

## Body

> **AI disclosure.** This issue text and the review behind it were produced by an AI agent (Claude Code, models Claude Opus 5.5 and Claude Fable 5.2) at the request of the account owner. Each finding was reproduced twice, first by the pass that found it and then by an independent re-run of its reproducer.

This is a code review and bug hunt of `sympy/simplify`, listing **45 verified defects**: simplifications that change the value of the expression, wrong `nsimplify` results, wrong denestings and rationalisations, wrong hypergeometric expansions, wrong `cse` round trips, crashes on valid input, and hangs. It follows the reviews of `sympy/core` (#31279), `sympy/functions` (#31281) and `sympy/series` + `sympy/calculus` (#31282) and leaves out what is already listed there and in #31275. It is one umbrella issue so the items can be triaged together and split out as needed.

All links and line numbers refer to commit 2542c76f56 (master, 2026-11-20).

### Method

- The package was split by module and each part was read in full. Hypotheses were confirmed with a minimal reproducer before being kept, and the reproducers were re-run afterwards.
- The main check is that a simplification must not change the value: inputs and outputs were compared with mpmath at random real and complex points that satisfy the symbols' assumptions, including points near branch cuts. Denestings were also checked exactly, hypergeometric expansions against `mpmath.hyper`/`mpmath.meijerg`, and `cse` by substituting the replacements back.
- About 2000 random expressions went through `simplify`, about 3300 through the `fu` rules and `trigsimp` methods, about 1600 through `collect`/`sqrtdenest`, about 1400 through `hyperexpand` and about 4800 through `cse` option combinations. About 100 hypotheses were checked and refuted; they are not listed.
- Each item was searched for in the existing issues and PRs. None of the 45 is already reported as such. Open PRs would fix S6 (#27984) and C10 (#31002). Another 21 items have a related issue or PR, noted in the item. The cse problems already open as #6717, #27971 and #27006 still reproduce and are not repeated here.

### Summary

| Area | Items | Examples |
|---|---|---|
| simplify.py | 9 (S1-S9) | `simplify` of a product of three `Product`s drops a factor (360 instead of 8640); a free `x` is moved into `Sum(x, (x, 1, m))`; `nc_simplify(a*b*a*b*(a+b)**2)` gives `(a*b)**4`; `nsimplify(exp(-100))` gives 0; `nsimplify` ignores `tolerance`; `logcombine(force=True)` combines logs of negative numbers |
| fu.py, trigsimp.py | 9 (F1-F9) | `simplify((exp(x) - 1)**(1/3)*exp(x))` changes the value for real x; `TR2i(..., half=True)` drops an exponent; `TR11` returns a non-equal form; `trigsimp(..., method='groebner'/'combined')` crashes |
| radsimp.py, sqrtdenest.py, ratsimp.py | 7 (R1-R7) | `sqrtdenest(sqrt(1 + sqrt(3)) + 1/sqrt(3 + 3*sqrt(3)))` changes the value; `radsimp(1/(x**(3/2) + 5))` is wrong for negative x; `radsimp(1/(1 + sqrt(1 + I)*sqrt(1 - I)))` hangs |
| powsimp.py, gammasimp.py, combsimp.py, epathtools.py | 5 (W1-W5) | `powsimp(sqrt(i)*sqrt(-i))` gives `I*i` for imaginary `i` (-1 at i = I, true value 1); `combsimp(ff(m - 1, m))` gives 0 (1 at m = 0); `gammasimp(gamma(x)*gamma(x + 0.5))` crashes |
| hyperexpand.py | 5 (H1-H5) | Meijer G at z = 0 gives 1 instead of 0; several table formulas are on the wrong sheet for Im z > 0 or z < 0 (1F1(2/7; 9/7; -7/10) gives a complex value instead of 0.8707); finite Gauss value for a divergent 2F1 at 1 |
| cse_main.py, cse_opts.py, _cse_diff.py | 10 (C1-C10) | repeated arguments of unevaluated sums collapse (`2*x + y` becomes `x + y`); generated names clash with a user `MatrixSymbol('x0')`; common terms of matrix sums are extracted as a scalar `Add`; `cse_separate` defines `x0` twice |

Several items name the root cause of a wrong test expectation already filed in #31275 (R2 for V233, F6 for V228/V229); they are linked in the item.

Each item gives the location, a severity label, a reproducer with the output it produced, the expected result and how it was checked, and the root cause when identified. The items are in the comments below, one collapsible block per item:

- [Comment 1](https://github.com/sympy/sympy/issues/31283#issuecomment-7104404650): S1-H5 (simplify.py; fu.py, trigsimp.py; radsimp.py, sqrtdenest.py, ratsimp.py; powsimp.py, gammasimp.py, combsimp.py, epathtools.py; hyperexpand.py)
- [Comment 2](https://github.com/sympy/sympy/issues/31283#issuecomment-7104406979): C1-C10 (cse_main.py, cse_opts.py, _cse_diff.py)

