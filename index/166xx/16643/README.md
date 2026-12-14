# 16643: solveset: incorrect domain handling (infinite imagesets involved)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16643](https://github.com/sympy/sympy/issues/16643) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-04-13 |
| **Updated** | 2021-08-21 |

## Body

Why `solveset(x**2*sin(x), x)` outputs ConditionSet instead of `pi*n`?
 `solveset(x**2*sin(x), x, S.Reals)` gives the desired result. 
