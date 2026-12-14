# 18796: Integrate: Takes long time and produces unevaluated output

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18796](https://github.com/sympy/sympy/issues/18796) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-03-07 |
| **Updated** | 2020-03-08 |

## Body

```
>>> from sympy import *
>>> from sympy.abc import x
>>> integrate(cos(pi*x/2)*cos(x)/(1-x**2), (x, 0, oo))
-Integral(cos(x)*cos(pi*x/2)/(x**2 - 1), (x, 0, oo))
>>> integrate(cos(pi*x/2)*cos(x)/(1-x**2), (x, 0, oo)).doit()
-Integral(cos(x)*cos(pi*x/2)/((x - 1)*(x + 1)), (x, 0, oo))
```
Expected Output:
`pi*cos(1)/2`
