# 20029: Singular value decomposition

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20029](https://github.com/sympy/sympy/issues/20029) |
| **State** | open |
| **Labels** | `Enhancement`, `matrices` |
| **Opened** | 2020-09-01 |
| **Updated** | 2021-01-05 |

## Body

I have a draft to compute the singular value decomposition with semi-orthogonal U and V, which shows rank-revealing property and which can reduce down a lot of redundant computations
I would want to implement this if there are further ideas to reduce the expression blowup issues. (Like skipping normalization)

```python3
from sympy import *


def singular_value_decomposition(A):
    AH = A.H
    m, n = A.shape
    if m >= n:
        V, S = (AH * A).diagonalize()
        
        S_diag = [S[i, i] for i in range(S.rows)]
        ranked = []
        for i, x in enumerate(S.diagonal()):
            if not x.is_zero:
                ranked.append(i)
        
        V = V[:, ranked]
        S = Matrix.diag([sqrt(S[i, i]) for i in range(S.rows) if i in ranked])
        
        V, _ = V.QRdecomposition()
        U = A * V * S.inv()
    else:
        U, S = (A * AH).diagonalize()

        S_diag = [S[i, i] for i in range(S.rows)]
        ranked = []
        for i, x in enumerate(S.diagonal()):
            if not x.is_zero:
                ranked.append(i)
                
        U = U[:, ranked]
        S = Matrix.diag([sqrt(S[i, i]) for i in range(S.rows) if i in ranked])
        
        U, _ = U.QRdecomposition()
        V = AH * U * S.inv()

    return U, S, V
```
