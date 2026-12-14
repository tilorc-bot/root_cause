# 6898: Smarter simplicity criteria for Fu trigsimp

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6898](https://github.com/sympy/sympy/issues/6898) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2013-05-02 |
| **Updated** | 2021-11-19 |

## Body

```
In [3]: simplify(exp(x)*sin(x)/2 + exp(x)*cos(x)/2)
Out[3]:
  ___  x    ⎛    π⎞
╲╱ 2 ⋅ℯ ⋅sin⎜x + ─⎟
            ⎝    4⎠
───────────────────
         2

I wonder if trigsimp is being a little too smart for its own good here. I would have expected just exp(x)/2*(sin(x) + cos(x)).
```

Original issue for #6898: http://code.google.com/p/sympy/issues/detail?id=3799
Original author: https://code.google.com/u/asmeurer@gmail.com/

