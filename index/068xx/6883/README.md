# 6883: finite field numbers sympify to normal numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6883](https://github.com/sympy/sympy/issues/6883) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `matrices`, `parsing`, `polys` |
| **Opened** | 2013-04-29 |
| **Updated** | 2021-11-19 |

## Body

```
In [168]: sympify(FF(2)(1))
Out[168]: 1

This is making it impossible to work with these in the matrices.

The fix is to make FF(2)(1) subclass from Basic.
```

Original issue for #6883: http://code.google.com/p/sympy/issues/detail?id=3784
Original author: https://code.google.com/u/asmeurer@gmail.com/

