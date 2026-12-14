# 17566: Recursion error in nonlinsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17566](https://github.com/sympy/sympy/issues/17566) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solveset` |
| **Opened** | 2019-09-02 |
| **Updated** | 2021-08-21 |

## Body

```
from sympy.abc import x, y
sys = [2**x + 2**y - 3, 4**x + 9**y - 5]
nonlinsolve(sys, x,y)
```
