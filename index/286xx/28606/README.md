# 28606: Computing eigenvectors with irrational numbers in a matrix is slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28606](https://github.com/sympy/sympy/issues/28606) |
| **State** | open |
| **Labels** | `domainmatrix`, `matrices`, `polys` |
| **Opened** | 2025-11-16 |
| **Updated** | 2025-12-08 |

## Body

```
from sympy import Matrix, sqrt

mat = Matrix([
    [sqrt(3), 4, sqrt(19)],
    [sqrt(62), sqrt(14), 5],
    [sqrt(7), sqrt(59), 5]
])
sympy\sympy\matrices\eigen.py:361, in _eigenvects_DOM(M, **kwargs)
    360 def _eigenvects_DOM(M: Tmat, **kwargs) -> list[tuple[Expr, int, list[Tmat]]] | None:
--> 361     DOM = DomainMatrix.from_Matrix(M, field=True, extension=True)


```
Time is spending in here I wait couple of minutes using extension = True is very slow
