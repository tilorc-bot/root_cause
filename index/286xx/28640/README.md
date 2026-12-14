# 28640: NotImplementedError issues in array derive

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28640](https://github.com/sympy/sympy/issues/28640) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2025-11-23 |
| **Updated** | 2025-12-28 |

## Body

Remove `NotImplementedError` from `array_derive`

```python
In [15]: A = MatrixSymbol('A', 3, 3)

In [16]: j = symbols('j')

In [17]: expr = Determinant(A**j)

In [18]: expr.diff(A)
---------------------------------------------------------------------------
NotImplementedError
```

They should rather return `None` and then return an unevaluated expression.
