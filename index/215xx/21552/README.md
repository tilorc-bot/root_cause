# 21552: Incomplete simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21552](https://github.com/sympy/sympy/issues/21552) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-05-31 |
| **Updated** | 2021-06-13 |

## Body

`simplify(2*((2*x - 3*y**2)*(3*x - (3*x**2 - 2*y)/(2*x - 3*y**2)) + (3*x**2 - 2*y)*(3*y*(3*x**2 - 2*y)/(2*x - 3*y**2) - 1))/(2*x - 3*y**2)**2)` returns `2*x*y*(27*x**3 - 54*x*y + 27*y**3 + 8)/(8*x**3 - 36*x**2*y**2 + 54*x*y**4 - 27*y**6)`.
But `8*x**3 - 36*x**2*y**2 + 54*x*y**4 - 27*y**6` is `(2*x - 3*y**2)**3`.
