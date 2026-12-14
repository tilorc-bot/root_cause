# 6867: Printing oddness

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6867](https://github.com/sympy/sympy/issues/6867) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2013-04-19 |
| **Updated** | 2021-11-19 |

## Body

```
>>> i = integrate(x**x**x, (x, 0, 4)).evalf()
>>> i
0.e+151
>>> log(i)
3.e+2

I'm sure there is a better example triggering this behavior. The printing of 0.e+151 is unexpected here. Clearly, it's not 0, since taking the log gives a finite result.
```

Original issue for #6867: http://code.google.com/p/sympy/issues/detail?id=3768
Original author: https://code.google.com/u/111461499536629158271/

