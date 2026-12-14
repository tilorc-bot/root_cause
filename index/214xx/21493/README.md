# 21493: Non full-rank least squares problem

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21493](https://github.com/sympy/sympy/issues/21493) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2021-05-19 |
| **Updated** | 2021-05-19 |

## Body

For <img src="https://render.githubusercontent.com/render/math?math=m \times n"> matrix <img src="https://render.githubusercontent.com/render/math?math=A">, the solution to the least squares problem <img src="https://render.githubusercontent.com/render/math?math=A^{T}Ax=A^{T}b"> is unique only when <img src="https://render.githubusercontent.com/render/math?math=\rank(A) = n">.
For other cases, the solution is not unique and can be parametrized by the nullspace of <img src="https://render.githubusercontent.com/render/math?math=A^{T} A">, or <img src="https://render.githubusercontent.com/render/math?math=A"> since both nullspaces are identical.

The current behavior of sympy doesn't handle this exceptional case well
```python3
>>> A = Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])
>>> b = Matrix([1, 2, 3, 4])
>>> A.solve_least_squares(b, method='CH')
TypeError: Matrix must be non-singular.
>>> A.solve_least_squares(b, method='LDL')
Matrix([[nan], [nan], [nan]])
```
But I think that the problem can be solved in a right way, and a better `matrices` or `solver` API for parametrized least squares solution can be made from this, or at least the original function should be adjusted to give either a correct exception or a particular solution for the least squares problem with rank deficiency.
