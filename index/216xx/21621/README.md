# 21621: URV decomposition

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21621](https://github.com/sympy/sympy/issues/21621) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2021-06-15 |
| **Updated** | 2021-06-15 |

## Body

(Truncated) URV decomposition is a decomposition of the form <img src="https://render.githubusercontent.com/render/math?math=A = U R V^{H}"> where `U, V` are semi-unitary matrices and `R` is a full rank lower triangular matrix.
I have made this algorithm to see if this can be used in place to improve symbolic computation of singular value decomposition.

```python3
from sympy import *
from sympy.matrices.decompositions import _QRdecomposition_optional


def urv_decomposition(M, normalize=True):
    U, R = _QRdecomposition_optional(M, normalize=False)
    V, R = _QRdecomposition_optional(R.T, normalize=False)
    R = R.T
    
    if normalize:
        D = U.H * U
        D = [sqrt(D[i, i]) for i in range(D.rows)]
        for i in range(len(D)):
            U[:, i] /= D[i]
            R[i, :] *= D[i]
        
        D = V.H * V
        D = [sqrt(D[i, i]) for i in range(D.rows)]
        for i in range(len(D)):
            V[:, i] /= D[i]
            R[:, i] *= D[i]
        
    return U, R, V
```
```python3
A = Matrix([[2, 1, 1], [-1, -1, 0], [-2, -1, -1]])
U, R, V = urv_decomposition(A, normalize=True)
pprint(U, use_unicode=False)
pprint(R, use_unicode=False)
pprint(V, use_unicode=False)
```
```
[          ___  ]
[       -\/ 2   ]
[2/3    ------- ]
[          6    ]
[               ]
[           ___ ]
[      -2*\/ 2  ]
[-1/3  ---------]
[          3    ]
[               ]
[          ___  ]
[        \/ 2   ]
[-2/3    -----  ]
[          6    ]
[  _____           ]
[\/ 122            ]
[-------      0    ]
[   3              ]
[                  ]
[  ____       _____]
[\/ 61    3*\/ 183 ]
[------   ---------]
[ 183         61   ]
[    _____      _____  ]
[9*\/ 122    -\/ 366   ]
[---------   --------- ]
[   122         366    ]
[                      ]
[    _____       _____ ]
[5*\/ 122   13*\/ 366  ]
[---------  ---------- ]
[   122        366     ]
[                      ]
[    _____       _____ ]
[2*\/ 122   -7*\/ 366  ]
[---------  -----------]
[    61         183    ]
```
