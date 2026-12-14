# 7025: solve(x/y < 0) doesn't work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7025](https://github.com/sympy/sympy/issues/7025) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solve` |
| **Opened** | 2013-07-03 |
| **Updated** | 2020-03-07 |

## Body

solve can't handle multivariate inequalities, but I wonder if a special case could be made if each factor is univariate. A simple case of this is `x/y < 0` or `x*y < 0`. In general `a1*...*an/(b1*...*bn) > 0` if each ai and bi is independently univariate.
