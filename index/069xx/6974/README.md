# 6974: evalf(subs) does not do the substitution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6974](https://github.com/sympy/sympy/issues/6974) |
| **State** | open |
| **Labels** | `Bug`, `core.evalf`, `imported` |
| **Opened** | 2013-06-10 |
| **Updated** | 2024-10-03 |

## Body

```
In [15]: (x*y).evalf(subs={y:0})
Out[15]: x⋅y

I expected 0.0.
```

Original issue for #6974: http://code.google.com/p/sympy/issues/detail?id=3875
Original author: https://code.google.com/u/asmeurer@gmail.com/

