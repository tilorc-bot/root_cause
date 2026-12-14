# 6831: Integration of Piecewise function should also be continuous

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6831](https://github.com/sympy/sympy/issues/6831) |
| **State** | open |
| **Labels** | `Bug`, `Needs Decision`, `imported`, `integrals` |
| **Opened** | 2013-04-05 |
| **Updated** | 2015-04-17 |

## Body

```
Currently,

>>> from sympy import *
>>> from sympy.abc import x
>>> q = Piecewise((0, x<-1), (1, x<0.5), (0, True))
>>> integrate(q, x)
Piecewise((0, x < -1), (x, x < 0.5), (0, True))


Desired,

>>> from sympy import *
>>> from sympy.abc import x
>>> q = Piecewise((0, x<-1), (1, x<0.5), (0, True))
>>> integrate(q, x)
Piecewise((0, x < -1), (x, x < 0.5), (1.5, True))
```

Original issue for #6831: http://code.google.com/p/sympy/issues/detail?id=3732
Original author: https://code.google.com/u/110118527174861881051/

