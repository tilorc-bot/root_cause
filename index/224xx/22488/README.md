# 22488: PolynomialError in nonlinsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22488](https://github.com/sympy/sympy/issues/22488) |
| **State** | open |
| **Labels** | `polys`, `solvers.nonlinsolve` |
| **Opened** | 2021-11-13 |
| **Updated** | 2021-11-14 |

## Body

`nonlinsolve((2*x*(x*y**2 - 1)*(-2*x**2*(x*y**2 - 1) + (2*x*y**2 - 1)*(-x**2 + y**2 + y))*(-x**2 + y**2 + y), 2*x**2*(x*y**2 - 1)*(x**2 - y**2 - y)*(2*x**3*y - 4*x*y**3 - 3*x*y**2 + 2*y + 1)), x, y)` raises `sympy.polys.polyerrors.PolynomialError: only univariate polynomials are allowed`.
