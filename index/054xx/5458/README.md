# 5458: Ways to print Rationals so that they are copy-pastable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5458](https://github.com/sympy/sympy/issues/5458) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2011-05-10 |
| **Updated** | 2021-11-19 |

## Body

```
It's annoying to have sqrt(expr) print as expr**(1/2), because have to always convert that 1/2 into S(1)/2 somehow, either by passing it through S() or by editing the string (depending on what you are doing with it).  Is there a good reason to not just have

>>> print sqrt(x)
sqrt(x)

?
```

Original issue for #5458: http://code.google.com/p/sympy/issues/detail?id=2359
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

