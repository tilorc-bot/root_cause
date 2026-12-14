# 5676: preview() should use equation mode math, not inline

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5676](https://github.com/sympy/sympy/issues/5676) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2011-07-20 |
| **Updated** | 2021-11-19 |

## Body

```
If you do something like preview(Sum(1/k**2, (k, 1, oo))), it will give the summation limits inline.  This is because preview() uses latex(mode="inline") by default.  But I think it should use equation mode by default, as this is more ideal for this usage.
```

Original issue for #5676: http://code.google.com/p/sympy/issues/detail?id=2577
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

