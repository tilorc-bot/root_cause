# 20048: lambdify doesn t work for legendre polynomials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20048](https://github.com/sympy/sympy/issues/20048) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2020-09-04 |
| **Updated** | 2020-09-05 |

## Body

If I do `lambdify(x,sp.legendre(m,x),'numpy')` and plot the corresponding legendre polynomial for relative high degree (e.g. n = 44) in the interval [-1 , 1], the function diverges at the edges.
