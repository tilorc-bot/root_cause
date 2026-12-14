# 6557: Simultaneous subs fails on non-exprs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6557](https://github.com/sympy/sympy/issues/6557) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported`, `matrices.expressions` |
| **Opened** | 2012-10-26 |
| **Updated** | 2021-11-19 |

## Body

```
Simultaneous substitution uses Dummy and Symbol, causing Subs on non-Exprs to fail.

In [1]: X = MatrixSymbol('X', 2, 2)
In [2]: Y = MatrixSymbol('Y', 2, 2)
In [3]: A = MatrixSymbol('A', 3, 3)
In [4]: B = MatrixSymbol('B', 3, 3)
In [5]: expr = X*Y
In [6]: d = {X:A, Y:B}
In [7]: expr.subs(d, simultaneous = True)
AttributeError: 'MatrixSymbol' object has no attribute 'as_base_exp'

The simple solution does not work because the expression is evaluated half-way through the substitution.
In [8]: expr.subs(d)
ShapeError: Matrices A and Y are not aligned
```

Original issue for #6557: http://code.google.com/p/sympy/issues/detail?id=3458
Original author: https://code.google.com/u/109882876523836932473/

