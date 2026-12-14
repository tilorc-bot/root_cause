# 25709: solveset returns spurious solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25709](https://github.com/sympy/sympy/issues/25709) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2023-09-20 |
| **Updated** | 2023-11-20 |

## Body

I tried to find the roots of the equation: `- 2*x / (3*real_root(x**2 - 1, 3)**2) + (2 * real_root(x, 3)**2) / (3*x) = 0`, using solveset and solve.

The equation has 2 solutions `{1/sqrt(2), -1/sqrt(2)}`

`solveset` also returns 0.

Note: originally, the expression used `root` instead of `real_root` and for that there is no solution returned (for reasons indicated by @oscarbenjamin ).
