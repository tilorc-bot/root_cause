# 31366: matrices.expressions: BlockMatrix missing _eval_inverse() for block triangular expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31366](https://github.com/sympy/sympy/issues/31366) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-26 |
| **Updated** | 2026-12-10 |

## Body

### Problem Description

In `sympy.matrices.expressions.blockmatrix`, `BlockMatrix` defines evaluation hooks for trace (`_eval_trace`), determinant (`_eval_determinant`), and transpose (`_eval_transpose`), but does not implement `_eval_inverse()`.

Consequently:
1. Calling `M.inverse()` on a `BlockMatrix` falls back to `MatrixExpr._eval_inverse()`, returning an unevaluated `Inverse(M)`.
2. Calling `.doit()` on `Inverse(BlockMatrix)` loops back to `Inverse(BlockMatrix)` and fails to evaluate.

For block triangular matrices with square diagonal blocks `A` and `D`, the exact block inverse exists in closed form whenever `A` and `D` are invertible:

- **Block Upper Triangular:**
  `[[A, B], [0, D]]**(-1) == [[A**(-1), -A**(-1)*B*D**(-1)], [0, D**(-1)]]`

- **Block Lower Triangular:**
  `[[A, 0], [C, D]]**(-1) == [[A**(-1), 0], [-D**(-1)*C*A**(-1), D**(-1)]]`

Currently, `BlockMatrix` does not evaluate either case.

### Minimal Reproducible Example (MRE)

```python
from sympy import MatrixSymbol, BlockMatrix, ZeroMatrix, Inverse

n = 2
A = MatrixSymbol('A', n, n)
D = MatrixSymbol('D', n, n)
B = MatrixSymbol('B', n, n)
Z = ZeroMatrix(n, n)

# Block Upper Triangular Matrix: [[A, B], [0, D]]
M = BlockMatrix([[A, B], [Z, D]])

# 1. Calling .inverse()
print(M.inverse())
# Actual:   Matrix([[A, B], [0, D]])**(-1)  (unevaluated)
# Expected: BlockMatrix([[A.I, -A.I*B*D.I], [ZeroMatrix(n, n), D.I]])

# 2. Calling .doit() on Inverse
print(Inverse(M).doit())
# Actual:   Matrix([[A, B], [0, D]])**(-1)  (unevaluated)
# Expected: BlockMatrix([[A.I, -A.I*B*D.I], [ZeroMatrix(n, n), D.I]])
```

### Proposed Solution

Implement `_eval_inverse(self)` on `BlockMatrix`:
1. For `(1, 1)` blocks: return `BlockMatrix([[self.blocks[0, 0].inverse()]])`.
2. For `(2, 2)` block triangular matrices with square diagonal blocks: return the explicit block triangular inverse.
3. For generic `(2, 2)` block matrices: dispatch to block inversion via Schur complement when invertibility conditions allow.
4. If unevaluated, return `None` (or fallback to `Inverse(self)`) adhering to standard SymPy conventions.
