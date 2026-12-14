# 6982: powdenest should not do too much

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6982](https://github.com/sympy/sympy/issues/6982) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2013-06-12 |
| **Updated** | 2021-11-19 |

## Body

```
Maybe there's a good reason for it, but why does powdenest also call powsimp?

In [28]: powdenest(x*(x**y)**z, force=True)
Out[28]:
 y⋅z + 1
x

I would have expected just x*x**(y*z).  This way, the simplification functions are modular. If you want the powsimp behavior, you call it too. If you don't, you don't call it, and you don't get it.
```

Original issue for #6982: http://code.google.com/p/sympy/issues/detail?id=3883
Original author: https://code.google.com/u/asmeurer@gmail.com/

