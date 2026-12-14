# 5376: integrate(3 + exp(1/x**2), x) doesn't return successful parts.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5376](https://github.com/sympy/sympy/issues/5376) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2011-04-14 |
| **Updated** | 2026-07-01 |

## Body

integrate takes and all or nothing approach. Wouldn't it be good to return the parts of the integral that were doable so the above would give the following?

```
    3*x + Integral(exp(1/x**2), x)
```

Original issue for #5376: http://code.google.com/p/sympy/issues/detail?id=2277
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

