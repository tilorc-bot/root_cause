# 15651: Derivatives of expressions with symbolic matrices mixed with explicit matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15651](https://github.com/sympy/sympy/issues/15651) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2018-12-16 |
| **Updated** | 2018-12-18 |

## Body

They are not supported:
```python
In [45]: expr
Out[45]: 
⎡X₀₀  X₀₁  X₀₂⎤  
⎢             ⎥  
⎢X₁₀  X₁₁  X₁₂⎥⋅X
⎢             ⎥  
⎣X₂₀  X₂₁  X₂₂⎦  

In [46]: expr.diff(X)
```
we get
```
AttributeError: ImmutableDenseMatrix has no attribute _eval_derivative_matrix_lines.
```
