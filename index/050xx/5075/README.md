# 5075: Add is_one attribute to Basic (or Expr)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5075](https://github.com/sympy/sympy/issues/5075) |
| **State** | open |
| **Labels** | `Enhancement`, `assumptions`, `imported` |
| **Opened** | 2010-07-12 |
| **Updated** | 2021-11-19 |

## Body

```
This would make it consistent with the Polys:

In [14]: Poly(1, x).is_one
Out[14]: True

In [15]: S(1).is_one
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)

/Users/aaronmeurer/Documents/python/sympy/sympy/<ipython console> in <module>()

AttributeError: 'One' object has no attribute 'is_one'
```

Original issue for #5075: http://code.google.com/p/sympy/issues/detail?id=1976
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

