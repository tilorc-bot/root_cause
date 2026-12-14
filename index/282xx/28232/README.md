# 28232: Add method in Matrix for full rank conditions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28232](https://github.com/sympy/sympy/issues/28232) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2025-07-11 |
| **Updated** | 2025-07-24 |

## Body

In PR #27986 I need to check conditions to ensure a matrix is full rank.
I wrote a possible method to do this by checking subdeterminants:
```python
  def _get_full_rank_conditions(self, M):
      rows, cols = M.shape
      if rows == 0 or cols == 0:
          return []

      square_size = min(rows, cols)
      determinant_conditions = []

      num_iterations = max(rows, cols) - square_size + 1

      vertical_scan = rows >= cols
      for i in range(num_iterations):
          if vertical_scan:
              submatrix = M[i:i + square_size, :]
          else:
              submatrix = M[:, i:i + square_size]

          determinant_conditions.append(Unequality(submatrix.det(), 0))

      rank_evaluation = fuzzy_or(determinant_conditions)

      if rank_evaluation is False:
          # if every determinant is zero numerically, the system is not
          # full rank
          return False
      if rank_evaluation is True:
          # if any determinant is non-zero numerically, the system is
          # full rank
          return True

      # if we cannot determine conditions because of symbolic expressions,
      # we return the list of conditions
      return determinant_conditions
```
For this matrix:

```
⎡b₁  b₃  a₀⋅b₁ + a₁⋅b₂  a₀⋅b₃ + a₁⋅b₄⎤
⎢                                    ⎥
⎣b₂  b₄  a₂⋅b₁ + a₃⋅b₂  a₂⋅b₃ + a₃⋅b₄⎦
```
The output is:
```
[b₁⋅b₄ - b₂⋅b₃ ≠ 0, -a₀⋅b₁⋅b₄ - a₁⋅b₂⋅b₄ + a₂⋅b₁⋅b₃ + a₃⋅b₂⋅b₃ ≠ 0, a₀⋅a₃⋅b₁⋅b₄ - a₀⋅a₃⋅b₂⋅b₃ - a₁⋅a₂⋅b₁⋅b₄ + a₁⋅a₂⋅b₂⋅b₃ ≠ 0]
```
It could be really useful to include a similar method in the `Matrix` class.
