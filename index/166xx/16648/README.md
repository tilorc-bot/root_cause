# 16648: Does solveset account domain of functions?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16648](https://github.com/sympy/sympy/issues/16648) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-04-14 |
| **Updated** | 2019-04-15 |

## Body

`solveset((x**2-4)*sqrt(x),x,S.Reals)` outputs `{-2, 0, 2}`.
Is it possible to exclude `-2` to account domain of `sqrt(x)`?
