# 31355: matrices.expressions: BlockMatrix does not evaluate determinant for block triangular matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31355](https://github.com/sympy/sympy/issues/31355) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-26 |
| **Updated** | 2026-11-26 |

## Body

### Problem Description

In `sympy.matrices.expressions.blockmatrix`, `BlockMatrix._eval_determinant()` fails to evaluate block triangular matrices (`[[A, 0], [C, D]]` and `[[A, B], [0, D]]`) when `A` and `D` are square diagonal blocks.

Mathematically, for any block triangular matrix with square diagonal blocks `A` and `D`, the determinant identity $\det(M) = \det(A)\det(D)$ holds unconditionally, even when `A` or `D` is singular or non-invertible.

Currently, `BlockMatrix._eval_determinant()` only handles `(2, 2)` blocks via the Schur complement formula, which requires `ask(Q.invertible(A))` or `ask(Q.invertible(D))`. When invertibility is unknown for generic symbolic matrices, evaluation fails and leaves the determinant unevaluated. Additionally, line 214 returns `Determinant(self)` instead of `None`, violating the standard convention for `_eval_*` methods.

### Minimal Reproducible Example (MRE)

```python
from sympy import MatrixSymbol, BlockMatrix, ZeroMatrix, Determinant

n = 2
A = MatrixSymbol('A', n, n)
D = MatrixSymbol('D', n, n)
B = ZeroMatrix(n, n)
C = MatrixSymbol('C', n, n)

# 1. Block Lower Triangular: [[A, 0], [C, D]]
M_lower = BlockMatrix([[A, B], [C, D]])
print(Determinant(M_lower).doit())
# Actual:   Determinant(Matrix([[A, 0], [C, D]]))
# Expected: Determinant(A)*Determinant(D)

# 2. Block Upper Triangular: [[A, C], [B, D]]
M_upper = BlockMatrix([[A, C], [B, D]])
print(Determinant(M_upper).doit())
# Actual:   Determinant(Matrix([[A, C], [0, D]]))
# Expected: Determinant(A)*Determinant(D)
```

### Proposed Solution

In `sympy/matrices/expressions/blockmatrix.py`:

```python
    def _eval_determinant(self):
        if self.blockshape == (1, 1):
            return det(self.blocks[0, 0])
        if self.blockshape == (2, 2):
            [[A, B],
             [C, D]] = self.blocks.tolist()
            if (A.is_square and D.is_square and
                    (isinstance(B, ZeroMatrix) or isinstance(C, ZeroMatrix))):
                return det(A)*det(D)
            if ask(Q.invertible(A)):
                return det(A)*det(D - C*A.I*B)
            elif ask(Q.invertible(D)):
                return det(D)*det(A - B*D.I*C)
        return None
```
