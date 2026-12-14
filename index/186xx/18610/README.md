# 18610: Quasi-diagonalization

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18610](https://github.com/sympy/sympy/issues/18610) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-02-09 |
| **Updated** | 2020-02-09 |

## Body

```python3
from sympy import *
from sympy.matrices.common import MatrixError


def _real_and_conj_pair_eigenvals(eigenvals, size):
    real_evs = dict()
    pair_evs = dict()

    count = 0
    while eigenvals:
        lamda, mul = eigenvals[0]
        if count >= size:
            raise NotImplementedError
        if lamda.is_real:
            real_evs[lamda] = mul
            count += mul
            eigenvals = eigenvals[1:]
        elif lamda.is_real is False and lamda.is_complex:
            pair_evs[lamda] = mul
            conj = conjugate(lamda)
            eigenvals.remove((conj, mul))
            count += mul*2
            eigenvals = eigenvals[1:]
        else:
            raise MatrixError
    return real_evs, pair_evs


def _eigenspace(M, eigenval, mult):
    I = M.eye(M.rows)
    eigenspace = (M - I * eigenval).nullspace()
    if len(eigenspace) == 0:
        raise NotImplementedError
    elif len(eigenspace) > mult:
        raise NotImplementedError
    return eigenspace


def quasi_diagonalize(M):
    """Diagonalize a real matrix into a quasi-diagonal form.
    
    References
    ==========
    
    .. [1] http://www.wright.edu/~chaocheng.huang/lecture/mth255/mth255lect13.pdf
    """
    from sympy.matrices.eigen import _is_diagonalizable_with_eigen
    
    if not all(x.is_real for x in M):
        raise MatrixError
    
    eigenvals = M.eigenvals()
    eigenvals = list(eigenvals.items())
    
    real_evs, pair_evs = \
        _real_and_conj_pair_eigenvals(eigenvals, M.rows)

    P, D = list(), list()
    for val, mult in real_evs.items():
        eigenvects = _eigenspace(M, val, mult)
        if len(eigenvects) != mult:
            raise MatrixError
        P.extend(eigenvects)
        D.extend([Matrix([[val]])] * mult)

    for val, mult in pair_evs.items():
        eigenvects = _eigenspace(M, val, mult)

        if len(eigenvects) != mult:
            raise MatrixError

        a, b = re(val), im(val)
        D.extend([Matrix([[a, b], [-b, a]])] * mult)
        for vect in eigenvects:
            P.extend([re(vect), im(vect)])
    
    P = M.hstack(*P)
    D = BlockDiagMatrix(*D).as_explicit()
    return P, D


A = Matrix([[1, 2, 4], [3, 5, 2], [2, 6, 1]])
P, D = quasi_diagonalize(A)
display(Eq(MatMul(P, D, Inverse(P)), MatMul(P, D, Inverse(P)).doit()))

A = Matrix([[-1, 3, -1], [-3, 5, -1], [-3, 3, 1]])
P, D = quasi_diagonalize(A)
display(Eq(MatMul(P, D, Inverse(P)), MatMul(P, D, Inverse(P)).doit()))

A = Matrix([[2, 9, 0, 2], [-1, 2, 1, 0], [0, 0, 3, 0], [0, 0, 1, -1]])
P, D = quasi_diagonalize(A)
display(Eq(MatMul(P, D, Inverse(P)), MatMul(P, D, Inverse(P)).doit()))
```

![image](https://user-images.githubusercontent.com/34944973/74098378-c277ea80-4b5a-11ea-8fd7-3eff9ad38eb1.png)
![image](https://user-images.githubusercontent.com/34944973/74098381-cefc4300-4b5a-11ea-879c-211911f9d13e.png)
![image](https://user-images.githubusercontent.com/34944973/74098386-d91e4180-4b5a-11ea-9406-44b2f2e4512f.png)

For real matrices, there is an another way to diagonalize without complex numbers, by using 2*2 blocks where conjugate pairs of eigenvalues appear, by using 'block' eigenvectors.

I'd consider introducing some more decompositions like this to sympy, as computing these stuff are tedious by hand. 
But I haven't found a sturdy way to collect a conjugate pair of roots from the sympy result.
