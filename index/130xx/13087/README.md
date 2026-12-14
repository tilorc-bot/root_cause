# 13087: rref wrong on this matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13087](https://github.com/sympy/sympy/issues/13087) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2017-08-04 |
| **Updated** | 2019-03-01 |

## Body

    S = Matrix([[-1/sqrt(2),-1/sqrt(6),1/sqrt(3)],[0,2/sqrt(6),1/sqrt(3)],[1/sqrt(2),-1/sqrt(6),1/sqrt(3)]])
    T = Matrix([[sqrt(3)/2,-1/2,0],[1/2,sqrt(3)/2,0],[0,0,1]])
    M = S*T*S.T
    P, D = M.diagonalize()
    N = (M - D[1,1]*eye(3))
    R = N.rref()

Clearly, N is singular (by definition of what an eigenvalue is) so its N.rref() is not I, but R[0] is I.

Here is the example https://goo.gl/58wkW9
