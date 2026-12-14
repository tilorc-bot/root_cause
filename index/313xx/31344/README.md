# 31344: matrices.expressions: PermutationMatrix and MatrixPermute do not evaluate Trace and Determinant

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31344](https://github.com/sympy/sympy/issues/31344) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-25 |
| **Updated** | 2026-11-25 |

## Body

### Problem Description

In `sympy.matrices.expressions.permutation`, neither `PermutationMatrix` nor `MatrixPermute` implements evaluation hooks for basic algebraic invariants (`Trace` and `Determinant`):

1. **`PermutationMatrix._eval_trace()` is missing**:
   The trace of a permutation matrix $P_\pi \in \{0, 1\}^{n \times n}$ is the number of its diagonal ones, which identically equals the number of fixed points of the permutation $\pi$:
   $$\text{Tr}(P_\pi) = \sum_{i=0}^{n-1} [P_\pi]_{i, i} = n - |\text{support}(\pi)|$$
   Currently, unless $\pi$ is the identity permutation (which rewrites to `Identity`), calling `.doit()` on `Trace(PermutationMatrix(p))` leaves it unevaluated.

2. **`MatrixPermute._eval_determinant()` is missing**:
   Permuting the rows (`axis=0`) or columns (`axis=1`) of a square matrix $A \in \mathbb{C}^{n \times n}$ by a permutation $\pi$ corresponds to $P_\pi A$ or $A P_\pi^{-1}$. By the multiplicative property of determinants:
   $$\det(\text{MatrixPermute}(A, \pi, \text{axis})) = \text{sgn}(\pi) \cdot \det(A)$$
   where $\text{sgn}(\pi) \in \{+1, -1\}$ is the signature of the permutation. Currently, calling `.doit()` on `Determinant(MatrixPermute(A, p, axis))` leaves it unevaluated.

---

### Minimal Reproducible Example (MRE)

```python
from sympy import Trace, Determinant, MatrixSymbol
from sympy.combinatorics import Permutation
from sympy.matrices.expressions.permutation import PermutationMatrix, MatrixPermute

# 1. PermutationMatrix Trace
p1 = Permutation(0, 1, 2)           # 3-cycle, 0 fixed points
p2 = Permutation(0, 1, size=3)      # 2-cycle, 1 fixed point (point 2)

P1 = PermutationMatrix(p1)
P2 = PermutationMatrix(p2)

print(Trace(P1).doit())
# Actual:   Trace(PermutationMatrix((0 1 2)))
# Expected: 0  (P1.as_explicit().trace() == 0)

print(Trace(P2).doit())
# Actual:   Trace(PermutationMatrix((2)(0 1)))
# Expected: 1  (P2.as_explicit().trace() == 1)

# 2. MatrixPermute Determinant
A = MatrixSymbol('A', 3, 3)
MP_even = MatrixPermute(A, p1, axis=0)      # sgn(p1) == +1
MP_odd = MatrixPermute(A, p2, axis=0)       # sgn(p2) == -1

print(Determinant(MP_even).doit())
# Actual:   Determinant(MatrixPermute(A, (0 1 2), 0))
# Expected: Determinant(A)

print(Determinant(MP_odd).doit())
# Actual:   Determinant(MatrixPermute(A, (2)(0 1), 0))
# Expected: -Determinant(A)
```

---

### Expected Behavior

- `Trace(PermutationMatrix(p)).doit()` should return `Integer(perm.size - len(perm.support()))`.
- `Determinant(MatrixPermute(A, p, axis)).doit()` should return:
  - `Determinant(A)` if $\text{sgn}(p) = 1$
  - `-Determinant(A)` if $\text{sgn}(p) = -1$
  (when $A$ is square).

---

### Proposed Solution

1. In `PermutationMatrix` (`sympy/matrices/expressions/permutation.py`):
```python
def _eval_trace(self):
    perm = self.args[0]
    return Integer(perm.size - len(perm.support()))
```

2. In `MatrixPermute` (`sympy/matrices/expressions/permutation.py`):
```python
def _eval_determinant(self):
    from sympy.matrices.expressions.determinant import Determinant
    if not self.is_square:
        return None
    mat, perm, _ = self.args
    sign = perm.signature()
    if sign == 1:
        return Determinant(mat)
    elif sign == -1:
        return -Determinant(mat)
    return None
```
