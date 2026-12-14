# 29966: convert_array_to_matrix does not fully convert ArrayDiagonal over ArrayTensorProduct

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29966](https://github.com/sympy/sympy/issues/29966) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-06-27 |
| **Updated** | 2026-06-27 |

## Body

## Summary

`convert_array_to_matrix` does not fully convert certain diagonalized array tensor products back into matrix expressions.

Instead, it returns an unevaluated `ArrayDiagonal`, leaving the result as an array expression rather than a `MatrixExpr`. Consequently, the returned object cannot be used with standard matrix-expression operations such as `.det()`.

While investigating this behavior, I noticed that the SymPy test suite already contains a TODO indicating that `convert_array_to_matrix(cg)` currently returns the wrong result, but I could not find a corresponding GitHub issue tracking it.

---

## Reproduction

```python
from sympy import Symbol, MatrixSymbol
from sympy.matrices.expressions.special import Identity
from sympy.tensor.array.expressions.array_expressions import (
    _array_diagonal,
    _array_tensor_product,
)
from sympy.tensor.array.expressions.from_array_to_matrix import convert_array_to_matrix

k = Symbol("k")

I = Identity(k)
x = MatrixSymbol("x", k, 1)
A = MatrixSymbol("A", k, k)
B = MatrixSymbol("B", k, k)

cg = _array_diagonal(
    _array_tensor_product(I, x, A, B),
    (1, 2),
    (5, 6),
)

result = convert_array_to_matrix(cg)

print(result)
print(type(result))
print(hasattr(result, "det"))
print(result.det())
```

---

## Actual Output

<img width="862" height="346" alt="Image" src="https://github.com/user-attachments/assets/fa0acec9-fd6f-4f5d-80bf-46ba7e33643e" />

---

## Expected Behavior

`convert_array_to_matrix` should fully convert the expression into an equivalent `MatrixExpr` whenever such a conversion is possible.

Although the exact resulting expression depends on the intended simplification rules, the returned object should be a matrix expression (for example involving `DiagMatrix` and matrix multiplication) rather than an `ArrayDiagonal`.

This would allow the result to participate in standard matrix-expression operations such as `.det()`, `.inv()`, and matrix multiplication.

---

## Additional Context

While tracing the implementation, I found that `_array_diag2contr_diagmatrix` intentionally falls back to returning an `ArrayDiagonal` when it cannot completely resolve the diagonalization.

The corresponding test file (`sympy/tensor/array/expressions/tests/test_convert_array_to_matrix.py`) also contains the following TODO:

```python
cg = _array_diagonal(_array_tensor_product(I, x, A, B), (1, 2), (5, 6))
assert _array_diag2contr_diagmatrix(cg) == _array_diagonal(
    _array_contraction(
        _array_tensor_product(I, OneArray(1), A, B, DiagMatrix(x)),
        (1, 7),
    ),
    (5, 6),
)

# TODO: this is returning a wrong result:
# convert_array_to_matrix(cg)
```

This suggests that the current behavior is already recognized as incomplete, but I could not find an open GitHub issue tracking this missing conversion.

---

## Environment

- SymPy: 1.15.0.dev (current master)
- Python: 3.11.0 
- OS: Windows 11
