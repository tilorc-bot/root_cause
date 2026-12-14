# 7161: integrate(sqrt(x + 1/x - 2), (x, 0, 1)) not calculated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7161](https://github.com/sympy/sympy/issues/7161) |
| **State** | open |
| **Labels** | `imported`, `integrals` |
| **Opened** | 2013-10-20 |
| **Updated** | 2020-08-11 |

## Body

```
>>> integrate(sqrt(x + 1/x - 2), (x, 0, 1))
Integral(sqrt(x - 2 + 1/x), (x, 0, 1))

Should return Rational(4,3)
```

Original issue for #7161: http://code.google.com/p/sympy/issues/detail?id=4062
Original author: https://code.google.com/u/118279007905392951376/

