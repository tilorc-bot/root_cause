# 8453: Piecewise simplification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8453](https://github.com/sympy/sympy/issues/8453) |
| **State** | open |
| **Labels** | `Enhancement`, `functions.elementary.piecewise`, `simplify` |
| **Opened** | 2014-11-15 |
| **Updated** | 2022-08-22 |

## Body

``` python
>>> from sympy import *; x = var('x')

>>> Piecewise((1,x>0),(2,x>=0),(3,True))
Piecewise((1, x > 0), (2, x >= 0), (3, True)) --could give--> Piecewises((1, x > 0), (2, x == 0), (3,True))

>>> Piecewise((1,x>0),(2,x>2),(3,True))
Piecewise((1, x > 0), (2, x > 2), (3, True)) --could give--> Piecewise((1, x > 0), (3, True))
```

