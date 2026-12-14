# 5858: Implement the formulas from the matrix cookbook

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5858](https://github.com/sympy/sympy/issues/5858) |
| **State** | open |
| **Labels** | `Wrong Result`, `imported`, `matrices` |
| **Opened** | 2011-10-23 |
| **Updated** | 2022-09-21 |

## Body

See http://orion.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf .  These should all be implemented, e.g., with MatrixExpr.  In particular, currently differentiation with respect to matrices is wrong because it doesn't handle transposes correctly.  For example, compare the output of this to that in the cookbook:

``` python
In [88]: A = MatrixSymbol("A", n, n)

In [89]: x = MatrixSymbol("x", n, 1)

In [90]: diff(A.T*x, x)
Out[90]: A'
```

According to equation 61 in the cookbook, this should just be A.

Original issue for #5858: http://code.google.com/p/sympy/issues/detail?id=2759
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

