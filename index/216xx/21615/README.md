# 21615: Core-Nilpotent Decomposition, Drazin Inverse, Index

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21615](https://github.com/sympy/sympy/issues/21615) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2021-06-14 |
| **Updated** | 2021-06-14 |

## Body

I have made up some basic algorithms to compute the Core-Nilpotent Decomposition (Meyer, C. D. 2000. Matrix analysis and applied linear algebra.), [Drazin Inverse](https://en.wikipedia.org/wiki/Drazin_inverse), and [Index](https://en.wikipedia.org/wiki/Nilpotent_matrix).
This can be implemented if this is optimized or have some requests.

```python3
from sympy import *


def core_nilpotent_decomposition(M):
    if not M.is_square:
        raise NonSquareMatrixError
    
    if M.rank() == M.rows:
        X = Matrix.eye(M.rows)
        Y = Matrix.zeros(M.rows, 0)
        Q = BlockMatrix([[X, Y]])
        
        C = M
        N = Matrix.zeros(0, 0)
        B = BlockDiagMatrix(C, N)
        return Q, B
    
    A = M
    while True:
        X = Matrix.hstack(Matrix.zeros(A.rows, 0), *A.columnspace())
        Y = Matrix.hstack(Matrix.zeros(A.rows, 0), *A.nullspace())
        Q = Matrix.hstack(X, Y)
        if Q.rank() == A.rows:
            break
        A *= M
    
    Q = BlockMatrix([[X, Y]])
    Qexp = Q.as_explicit()
    B = Qexp.inv() * M * Qexp
    
    C = B[:X.cols, :X.cols]
    N = B[X.cols:, X.cols:]
    B = BlockDiagMatrix(C, N)
    
    return Q, B


def nilpotent_index(M):
    if not M.is_square:
        raise NonSquareMatrixError
    
    if M.rank() == M.rows:
        return 0
    
    A = M
    for k in range(1, M.rows + 1):
        X = Matrix.hstack(Matrix.zeros(A.rows, 0), *A.columnspace())
        Y = Matrix.hstack(Matrix.zeros(A.rows, 0), *A.nullspace())
        Q = Matrix.hstack(X, Y)
        if Q.rank() == A.rows:
            break
        A *= M
    return k


def drazin_inverse(M):
    if not M.is_square:
        raise NonSquareMatrixError
    
    Q, B = core_nilpotent_decomposition(M)
    X, Y = Q.blocks
    C, N = B.get_diag_blocks()
    
    D = Matrix.hstack(X*C.inv(), Matrix.zeros(Q.rows, Q.cols - X.cols))
    D = D * Q.as_explicit().inv()
    return D
```

```python3
# inputs
A = Matrix([[-2, 0, -4], [4, 2, 4], [3, 2, 2]])

Q, B = core_nilpotent_decomposition(A)
pprint(Q, use_unicode=False)
pprint(B, use_unicode=False)
k = nilpotent_index(A)
pprint(k, use_unicode=False)
D = drazin_inverse(A)
pprint(D, use_unicode=False)
```
```
# outputs
[[-8]  [-1  0]]
[[  ]  [     ]]
[[12]  [1   0]]
[[  ]  [     ]]
[[8 ]  [0   1]]
[[2]     0   ]
[            ]
[     [-2  4]]
[ 0   [     ]]
[     [-1  2]]
1
[-1   -1   0]
[           ]
[3/2  3/2  0]
[           ]
[ 1    1   0]
```

