# 7037: Solving Integrals that have Elliptic Integrals in Solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7037](https://github.com/sympy/sympy/issues/7037) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `integrals` |
| **Opened** | 2013-07-10 |
| **Updated** | 2021-11-19 |

## Body

Integrals that decompose into elliptic integrals cannot be solved. For example:
```
>>> from sympy import integrate, sin, cos,sqrt, Symbol
>>> x = Symbol('x')
>>> integrate(1/sqrt(1+sin(x)**2),x)
Integral(1/sqrt(sin(x)**2 + 1), x)
```

A potentially simpler case to implement might be an integral that can be decomposed into complete elliptics, such as the definite integral of the above from 0 to Pi.

Some discussion occurred here: http://stackoverflow.com/questions/16991997/decomposing-integral-into-elliptic-integrals/17013218?noredirect=1#comment25499503_17013218


Original issue for #7037: http://code.google.com/p/sympy/issues/detail?id=3938
Original author: https://code.google.com/u/107505124445315447330/

