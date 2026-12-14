# 5201: Bug in the printer with -log(x**2 - 1) - 2*x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5201](https://github.com/sympy/sympy/issues/5201) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2010-11-14 |
| **Updated** | 2023-06-29 |

## Body

```
In [13]: -log(x**2 - 1)
Out[13]: 
    ⎛      2⎞
-log⎝-1 + x ⎠

In [14]: -log(x**2 - 1) - 2*x
Out[14]: 
     ⎛      2⎞      
- log⎝-1 + x ⎠ - 2⋅x

Notice the extra space after the first negative sign in [14].
```

Original issue for #5201: http://code.google.com/p/sympy/issues/detail?id=2102
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

