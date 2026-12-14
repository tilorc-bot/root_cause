# 6991: powdenest won't denest a product base (even with force=True)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6991](https://github.com/sympy/sympy/issues/6991) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2013-06-15 |
| **Updated** | 2021-11-19 |

## Body

```
In [19]: var('a b c', positive=True)
Out[19]: (a, b, c)

In [22]: powdenest((a*a**b)**c)
Out[22]:
      c
⎛   b⎞
⎝a⋅a ⎠

In [23]: powdenest((a*a**b)**c, force=True)
Out[23]:
      c
⎛   b⎞
⎝a⋅a ⎠

I expected a**c*a**(b*c).
```

Original issue for #6991: http://code.google.com/p/sympy/issues/detail?id=3892
Original author: https://code.google.com/u/asmeurer@gmail.com/

