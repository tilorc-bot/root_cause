# 16860: MatrixExpr.from_index_summation wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16860](https://github.com/sympy/sympy/issues/16860) |
| **State** | open |
| **Labels** | `Wrong Result`, `matrices.expressions` |
| **Opened** | 2019-05-18 |
| **Updated** | 2020-02-29 |

## Body

```python3
>>> from sympy import *

>>> k = Symbol('k', integer=True)
>>> a, b = symbols('a, b')
>>> A = MatrixSymbol('A', k, k)

>>> expr = Sum(A[a, a], (a, 0, k-1))
>>> expr = MatrixExpr.from_index_summation(expr)
>>> print(expr)
Trace(A)

>>> expr = Sum(A[a, a], (a, 0, k-1), (b, 0, 1))
>>> expr = MatrixExpr.from_index_summation(expr)
>>> print(expr)
Trace(A)
```

Both are giving `Trace(A)`, however, should the latter one give `2*Trace(A)`?
