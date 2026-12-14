# 21962: ArrayContraction.split_multiple_contractions() suppresses trivial dimensions in case of contractions with vectors

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21962](https://github.com/sympy/sympy/issues/21962) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2021-08-27 |
| **Updated** | 2021-08-27 |

## Body

Consider the following code:

```python
from sympy.tensor.array.expressions.array_expressions import ArrayDiagonal, ArrayTensorProduct, ArrayContraction, OneArray
from sympy.tensor.array.expressions.conv_array_to_matrix import convert_array_to_matrix

A = MatrixSymbol("A", 3, 3)
B = MatrixSymbol("B", 3, 3)
x = MatrixSymbol("x", 3, 1)

expr1 = ArrayContraction(ArrayTensorProduct(A, B, x), (0, 2, 4))
expr2 = expr1.split_multiple_contractions()
# ===> ArrayContraction(ArrayTensorProduct(DiagMatrix(x), A, B), (0, 2), (1, 4))
assert expr1.as_explicit().reshape(3, 3) == expr2.as_explicit()
```
The last assertion works because the shape `(3, 3, 1)` is reshaped into `(3, 3)`. There is a trivial dimension that has been suppressed.

The correct result should be `ArrayContraction(ArrayTensorProduct(DiagMatrix(x), A, B, OneArray(1)), (0, 2), (1, 4))`

That is, when a vector gets diagonalized (like `x` in this case), the trivial dimension should still be there after `ArrayContraction.split_multiple_contractions()` is called.
