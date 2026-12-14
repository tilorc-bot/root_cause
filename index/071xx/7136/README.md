# 7136: Product(1 - 1/(2*k)**2, (k,1,oo)).doit() returns nan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7136](https://github.com/sympy/sympy/issues/7136) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2013-09-29 |
| **Updated** | 2019-04-16 |

## Body

```
k = symbols('k', integer=True, positive=True)
Pr = Product(1 - 1/(2*k)**2, (k,1,oo))
T = Pr.doit() # returns nan
assert T.simplify() == 2/pi # T.simplify() should return 2/pi
```

Original issue for #7136: http://code.google.com/p/sympy/issues/detail?id=4037
Original author: https://code.google.com/u/118279007905392951376/

