# 6805: Hyperexpand of tan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6805](https://github.com/sympy/sympy/issues/6805) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2013-03-19 |
| **Updated** | 2021-11-19 |

## Body

```
We can not simplify the formula for tan(z):

In [47]: 8*z/(pi**2-4*z**2) * hyper([1, S.Half-z/pi, S.Half+z/pi], [3*S.Half-z/pi, 3*S.Half+z/pi], 1)
Out[47]: 8*z*hyper((1, -z/pi + 1/2, z/pi + 1/2), (-z/pi + 3/2, z/pi + 3/2), 1)/(-4*z**2 + pi**2)

In [48]: hyperexpand(_)
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
[...]
ValueError: too many values to unpack
```

Original issue for #6805: http://code.google.com/p/sympy/issues/detail?id=3706
Original author: https://code.google.com/u/107490137238222069432/

