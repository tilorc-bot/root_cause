# 4843: incorporated named arguments into nprint() function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4843](https://github.com/sympy/sympy/issues/4843) |
| **State** | open |
| **Labels** | `Bug`, `Needs Better Patch`, `external`, `imported`, `matrices` |
| **Opened** | 2009-12-05 |
| **Updated** | 2021-11-19 |

## Body

```
Basically what I've done is modified a patch from the mpmath issues page
< http://code.google.com/p/mpmath/issues/detail?id=158 >.  This allows
printing matrices with a fixed accuracy without scientific notation (if so
desired).

Example:
>>> from sympy.mpmath import *
>>> m = matrix([[0.75, 0.190940654, -0.0299195971],
...             [0.190940654, 0.65625, 0.205663228],
...             [-0.0299195971, 0.205663228, 0.64453125]])
>>> nprint(m, n=4, min_fixed=-inf, max_fixed=inf)
[    0.75  0.1909  -0.02992]
[  0.1909  0.6563    0.2057]
[-0.02992  0.2057    0.6445]

I've also attached a test file named sympy-matstr-test.py

Please provide feedback (positive or negative) related to this patch.  I
must also admit... this is my first patch.  Please read over it carefully
before implementing.  I hope this is useful to others.

Thanks,
~~archery~~
```

Original issue for #4843: http://code.google.com/p/sympy/issues/detail?id=1744
Original author: https://code.google.com/u/archeryguru2000/

