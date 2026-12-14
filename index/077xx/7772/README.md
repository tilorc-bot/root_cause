# 7772: solve takes forever to solve a quadratic with complicated coefficients

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7772](https://github.com/sympy/sympy/issues/7772) |
| **State** | open |
| **Labels** | `polys`, `simplify`, `solvers.solve` |
| **Opened** | 2014-07-23 |
| **Updated** | 2025-03-07 |

## Body

See http://stackoverflow.com/q/24882720/161801. I think the problem is that Poly is really slow with highly multivariate polynomials. 

