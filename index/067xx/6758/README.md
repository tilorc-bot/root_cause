# 6758: Issues with Ei from integrate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6758](https://github.com/sympy/sympy/issues/6758) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2013-02-21 |
| **Updated** | 2021-11-19 |

## Body

```
In [60]: integrate(exp(x)/x, (x, -oo, oo))
RuntimeError: maximum recursion depth exceeded

In [61]: integrate(exp(I*x)/x, (x, -oo, oo))
Out[61]:
    ⎛    ⅈ⋅π⎞     ⎛   ⅈ⋅π⎞
    ⎜    ───⎟     ⎜   ───⎟
    ⎜     2 ⎟     ⎜    2 ⎟
- Ei⎝-∞⋅ℯ   ⎠ + Ei⎝∞⋅ℯ   ⎠

In [62]: integrate(exp(I*x)/x, (x, 0, oo))
Out[62]:
  ⎛   ⅈ⋅π⎞
  ⎜   ───⎟
  ⎜    2 ⎟
Ei⎝∞⋅ℯ   ⎠ - Ei(0)

In [63]: integrate(exp(n*x)/x, (x, 0, oo))
Out[63]: Ei(∞⋅n) - Ei(0)
```

Original issue for #6758: http://code.google.com/p/sympy/issues/detail?id=3659
Original author: https://code.google.com/u/asmeurer@gmail.com/

