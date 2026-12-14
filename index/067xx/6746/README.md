# 6746: Require explicit assumptions when integrating with manualintegrate.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6746](https://github.com/sympy/sympy/issues/6746) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported`, `integrals` |
| **Opened** | 2013-02-16 |
| **Updated** | 2021-11-19 |

## Body

```
Below, the integration code basically assumes n != 0 and y != 1.

>>> from sympy import exp, integrate
>>> from sympy.abc import n, x, y
>>> integrate(y**x, x)
y**x/log(y)
>>> integrate(y**(n*x), x)
y**(n*x)/(n*log(y))
>>> integrate(exp(n*x), x)
exp(n*x)/n

I think it should return a Piecewise if we cannot rule out the special cases n = 0 or y = 1 based on assumptions.
```

Original issue for #6746: http://code.google.com/p/sympy/issues/detail?id=3647
Original author: https://code.google.com/u/102137482174297837682/

