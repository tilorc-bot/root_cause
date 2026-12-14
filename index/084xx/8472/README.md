# 8472: Solving Eq(floor(x), n)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8472](https://github.com/sympy/sympy/issues/8472) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `solvers`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2014-11-19 |
| **Updated** | 2019-03-24 |

## Body

This is somewhat related to #8413.

In what follows, `x` is real.
It would be nice if equations like `Eq(floor(x), n)` could be solved. There are few cases to consider:
- if `n` is not an integer, the solution set should be empty
- if `n` is an explicit integer (7, say), the solution should be the half-closed interval `[n, n+1)`
- if `n` is a symbol but is known to be an integer, the half-closed interval `[n, n+1)` should be returned
- if `n` is a symbol but is not known to be an integer, an unevaluated `Eq` should be returned
- if `n` is a symbol but is known not be an integer, the empty solution set should be returned

Similarly, equations like `Eq(ceiling(x), n)` could be solved.

Some more:
- equations like `Eq(floor(x), ceiling(x))` should return the empty solution set (we should decide about `oo` in this case; since `oo` is real at the moment, everything I said so far should be reconsidered for these cases.
- similarly for equations like `Eq(floor(x), x+1)`

Finally, but perhaps this is not really related, integrals of floor functions may/should be somehow converted to infinite sums. This is more related to #8420, I guess.

