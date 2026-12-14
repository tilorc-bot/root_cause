# 18555: Bug in poly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18555](https://github.com/sympy/sympy/issues/18555) |
| **State** | open |
| **Labels** | `matrices`, `polys` |
| **Opened** | 2020-02-03 |
| **Updated** | 2021-01-12 |

## Body

`from sympy import Poly`
`from sympy.abc import x`
`f = Poly(x**3 + 2*x - 1, x) `
`f.subs(x, Matrix([1]))`

gives `Poly(Matrix([[1]])**3 + 2*Matrix([[1]]) - 1, Matrix([[1]]), domain='ZZ')`
