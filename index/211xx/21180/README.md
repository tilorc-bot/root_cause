# 21180: Bug: sympy.factor doesn't work for Poly !!!

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21180](https://github.com/sympy/sympy/issues/21180) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-03-27 |
| **Updated** | 2021-03-29 |

## Body

Minimum reproduction example:

`from sympy import symbols, Poly, factor`
`x = symbols('x')`
`print(factor(Poly(x ** 4 + 6 * x ** 3 + 4 * x ** 2 - 30 * x - 45, x)))`

This outputs `Poly(x**4 + 6*x**3 + 4*x**2 - 30*x - 45, x, domain='ZZ')`, but I expect factorization into `(x+3)(x+3)(x^2−5)`

sympy version: 1.7.1
Python version: 3.7.8 (tags/v3.7.8:4b47a5b6ba, Jun 28 2020, 08:53:46) [MSC v.1916 64 bit (AMD64)]
