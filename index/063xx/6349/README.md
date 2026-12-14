# 6349: simplify() results in loss of precision

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6349](https://github.com/sympy/sympy/issues/6349) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys`, `simplify` |
| **Opened** | 2012-04-28 |
| **Updated** | 2021-11-19 |

## Body

```
In [2]: simplify(pi.evalf(100)*x)
Out[2]: 3.14159265358979⋅x

The output should have the 100 digit precision of the input.
```

Original issue for #6349: http://code.google.com/p/sympy/issues/detail?id=3250
Original author: https://code.google.com/u/asmeurer@gmail.com/

