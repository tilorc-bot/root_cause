# 21262: Matrix determinant and simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21262](https://github.com/sympy/sympy/issues/21262) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2021-04-08 |
| **Updated** | 2021-04-11 |

## Body

I want to calculate eigenvalues "manually", so I form the following matrix:
`m=Matrix([[Rational(1,2)-x, sqrt(3)/2, 0,0], [1, sqrt(3)-x,0,0],[-sqrt(3)/2, Rational(1,2), -x, 0],[-2,0,0,-x]])`
`m.det()` gives `(4*x**5 - 8*sqrt(3)*x**4 - 4*x**4 + 4*sqrt(3)*x**3 + 13*x**3)/(4*x - 4*sqrt(3) - 2)`, when, in fact, it should be a polynomial and I can't find a way to simplify it: `factor` and `cancel` don't work.
