# 28617: Gradient of matrix not containing deriving variable is not evaluated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28617](https://github.com/sympy/sympy/issues/28617) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2025-11-19 |
| **Updated** | 2025-11-24 |

## Body



```python
In [4]: X = MatrixSymbol("X", 3, 3)

In [5]: a = MatrixSymbol("a", 3, 1)

In [6]: expr = sqrt(a.T*a)

In [7]: expr.diff(X)
Out[7]: 
  ⎛      1/2⎞
d ⎜⎛ T  ⎞   ⎟
──⎝⎝a ⋅a⎠   ⎠
dX           

In [8]: expr = a.T*a

In [9]: expr.diff(X)
Out[9]: 
d ⎛ T  ⎞
──⎝a ⋅a⎠
dX 
```
