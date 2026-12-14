# 28633: convert_array_to_matrix( ) ==> more diagonal recognitions?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28633](https://github.com/sympy/sympy/issues/28633) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2025-11-23 |
| **Updated** | 2026-01-07 |

## Body

Should this expression be converted to `A.T` ?

```python
In [1]: from sympy.tensor.array.expressions import *

In [2]: from sympy import *

In [3]: A = MatrixSymbol("A", 3, 3)

In [4]: I = Identity(3)

In [5]: expr = ArrayDiagonal(ArrayTensorProduct(I, A), (0, 2))

In [8]: expr.as_explicit()
Out[8]: 
⎡⎡A₀₀  0  0⎤  ⎡0  A₁₀  0⎤  ⎡0  0  A₂₀⎤⎤
⎢⎢         ⎥  ⎢         ⎥  ⎢         ⎥⎥
⎢⎢A₀₁  0  0⎥  ⎢0  A₁₁  0⎥  ⎢0  0  A₂₁⎥⎥
⎢⎢         ⎥  ⎢         ⎥  ⎢         ⎥⎥
⎣⎣A₀₂  0  0⎦  ⎣0  A₁₂  0⎦  ⎣0  0  A₂₂⎦⎦

In [9]: convert_array_to_matrix(expr).as_explicit()
Out[9]: 
⎡⎡A₀₀  0  0⎤  ⎡0  A₁₀  0⎤  ⎡0  0  A₂₀⎤⎤
⎢⎢         ⎥  ⎢         ⎥  ⎢         ⎥⎥
⎢⎢A₀₁  0  0⎥  ⎢0  A₁₁  0⎥  ⎢0  0  A₂₁⎥⎥
⎢⎢         ⎥  ⎢         ⎥  ⎢         ⎥⎥
⎣⎣A₀₂  0  0⎦  ⎣0  A₁₂  0⎦  ⎣0  0  A₂₂⎦⎦

In [10]: convert_array_to_matrix(expr)
Out[10]: ArrayDiagonal(ArrayTensorProduct(I, A), (0, 2))
```

The same expression is returned. In other instances the algorithm collapses the diagonal dimensions. Indeed, the 2nd and 3rd axes are diagonal and contain info that could be represented on a single axis only.
