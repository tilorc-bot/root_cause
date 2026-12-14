# 5362: series() function shadows package sympy.series

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5362](https://github.com/sympy/sympy/issues/5362) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `series` |
| **Opened** | 2011-04-08 |
| **Updated** | 2021-11-19 |

## Body

```
Because of this, the only way I can find of getting hold of the module object for sympy.series is sys.modules['sympy.series'].

Given that this function is just a wrapper and that its name is rather ambiguous, I think the solution is just to delete sympy/series/series.py.
```

Original issue for #5362: http://code.google.com/p/sympy/issues/detail?id=2263
Original author: https://code.google.com/u/101272611947379421629/
Original owner: https://code.google.com/u/101272611947379421629/

