# 21157: Cannot solve equation which requires log to solve if result is too high

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21157](https://github.com/sympy/sympy/issues/21157) |
| **State** | open |
| **Labels** | `solvers.solve`, `solvers.solveset` |
| **Opened** | 2021-03-24 |
| **Updated** | 2021-08-21 |

## Body

When you have an equation for example: `1.03**x-12000=0`
solving it with `sympy.solve(1.03**x-12000)` returns no value and `sympy.solveset(1.03**x-12000)` returns `{x∣x∈C∧1.03x−12000=0}` which isn't the optimal solution

The Problem doesn't appear when you enter `sympy.solve(1.1**x-12000)` or `sympy.solve(1.03**x-2)`
