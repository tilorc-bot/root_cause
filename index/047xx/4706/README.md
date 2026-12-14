# 4706: evaluating functions with singularity should not return a number

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4706](https://github.com/sympy/sympy/issues/4706) |
| **State** | open |
| **Labels** | `Bug`, `Wrong Result`, `core.evalf`, `imported`, `integrals.meijerg` |
| **Opened** | 2009-08-19 |
| **Updated** | 2026-09-05 |

## Body

```
In [71]: e = Integral(sin(x)/x, (x, -1, 1))

In [72]: e.evalf()
Out[72]: 1.9
```

Original issue for #4706: http://code.google.com/p/sympy/issues/detail?id=1607
Original author: https://code.google.com/u/104039945248245758823/
Original owner: https://code.google.com/u/104039945248245758823/

Note, too, that `integrate(sin(x)/x, (x, -1, 0) -> -Si(1)` instead of `Si(1)`

