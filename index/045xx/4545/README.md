# 4545: Logical Expression seem to drop left hand side when rhs includes symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4545](https://github.com/sympy/sympy/issues/4545) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2009-05-29 |
| **Updated** | 2021-11-19 |

## Body

```
In [67]: sympy.simplify('abs(x)>=3*y and 2>z')
Out[67]: z < 2
```

Original issue for #4545: http://code.google.com/p/sympy/issues/detail?id=1446
Original author: https://code.google.com/u/110078974596186779257/

