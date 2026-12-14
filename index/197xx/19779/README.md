# 19779: Piecewise in sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19779](https://github.com/sympy/sympy/issues/19779) |
| **State** | open |
| **Labels** | `concrete`, `functions.elementary.piecewise` |
| **Opened** | 2020-07-15 |
| **Updated** | 2020-07-15 |

## Body

`Sum((4*x)**n,(n,0,oo)).doit()` gives `Piecewise((1/(1 - 4*x), 4*Abs(x) < 1), (Sum(4**n*x**n, (n, 0, oo)), True))`?
What is `(Sum(4**n*x**n, (n, 0, oo)), True)`? Shouldn't be it divergent when `4*Abs(x)>=1`?
The relevant code is `return Piecewise(res, (old_sum, True))` in `sympy.concrete.summations`

