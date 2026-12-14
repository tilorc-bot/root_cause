# 21511: Solve simple quadratic equation (symbol vs complex generators)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21511](https://github.com/sympy/sympy/issues/21511) |
| **State** | open |
| **Labels** | `polys`, `solvers.solveset` |
| **Opened** | 2021-05-24 |
| **Updated** | 2021-10-10 |

## Body

`solveset(y**2 - y*exp(x/7) - y*exp(x/2) + exp(9*x/14), y)` should output `exp(x/7), exp(x/2)`, but it outputs very long roots.
