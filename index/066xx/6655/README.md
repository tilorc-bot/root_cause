# 6655: Inconsistency with variable names in stats

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6655](https://github.com/sympy/sympy/issues/6655) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `stats` |
| **Opened** | 2012-12-12 |
| **Updated** | 2021-11-19 |

## Body

```
In [44]: density(Normal('X', 0, 1))
Out[44]: 
 ⎛            2⎞
 ⎜          -X ⎟
 ⎜          ───⎟
 ⎜     ___   2 ⎟
 ⎜   ╲╱ 2 ⋅ℯ   ⎟
Λ⎜X, ──────────⎟
 ⎜        ___  ⎟
 ⎝    2⋅╲╱ π   ⎠

In [45]: density(Pow(Normal('X', 0, 1), 2))
Out[45]: 
 ⎛             -z   ⎞
 ⎜             ──   ⎟
 ⎜        ___  2    ⎟
 ⎜      ╲╱ 2 ⋅ℯ     ⎟
Λ⎜z, ───────────────⎟
 ⎜       ___ │  ___│⎟
 ⎝   2⋅╲╱ π ⋅│╲╱ z │⎠

Why is the first one in X and the second one in z?
```

Original issue for #6655: http://code.google.com/p/sympy/issues/detail?id=3556
Original author: https://code.google.com/u/asmeurer@gmail.com/

