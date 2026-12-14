# 21798: Rational Computation of Arnoldi Iteration and Hessenberg Decomposition

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21798](https://github.com/sympy/sympy/issues/21798) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2021-07-29 |
| **Updated** | 2021-07-29 |

## Body

For any square matrix ![image](https://user-images.githubusercontent.com/34944973/127556516-212f76d5-80c7-4c44-97f9-0b2696f66546.png), there is a decomposition in the form of ![image](https://user-images.githubusercontent.com/34944973/127556491-e1b12aed-b745-47cc-90b8-adbe084091ca.png) where ![image](https://user-images.githubusercontent.com/34944973/127556601-5411fbe4-3500-4c11-8fc9-537f2a447d72.png) is an upper hessenberg matrix and ![image](https://user-images.githubusercontent.com/34944973/127556575-02b9170f-898c-4b16-9619-23950deff152.png) is a diagonal matrix with positive entries.

I present an algorithm to compute the [Arnoldi iteration](https://en.wikipedia.org/wiki/Arnoldi_iteration) or [Hessenberg Decomposition](https://mathworld.wolfram.com/HessenbergDecomposition.html) only with rational operations (with complex conjugation), and also with the optional procedure to normalize `Q` and `H` from the known result, which can be useful for getting the symbolic result for them.

Beginning with an arbitrary vector ![image](https://user-images.githubusercontent.com/34944973/127562936-ad8781a4-36b6-4ea0-b9df-46673746faac.png) that is linearly independent with all the already found vectors,
Each orthogonal (but not necessarily orthonormal) basis ![image](https://user-images.githubusercontent.com/34944973/127562769-696fdfa7-b074-46b0-a0fd-706f8c3a54fd.png) for the Krylov space that spans ![image](https://user-images.githubusercontent.com/34944973/127562898-6ea2d9ad-7a1f-4627-ae9e-1dd814f4624b.png) can be found by the following modified Gram-Schmidt procedure:

![image](https://user-images.githubusercontent.com/34944973/127561965-2990a174-6e64-4da9-85fb-afcba9a1fadb.png)
![image](https://user-images.githubusercontent.com/34944973/127561998-e45a2cdd-1692-4c3f-b74e-49356c863fe1.png)
...
![image](https://user-images.githubusercontent.com/34944973/127562035-1b6d0720-651c-45c2-8fd8-b6aeffba5116.png)

and this process can be iterated multiple times to give the full decomposition of the matrix with each hessenberg blocks on its diagonals corresponds to each Krylov subspaces.


```python3
from sympy import *
from sympy.matrices.decompositions import _QRdecomposition_optional


def dot(u, v):
    return u.dot(v, hermitian=True)


def orthogonal_pad(Q):
    rows, cols = Q.shape
    aug = Matrix.hstack(Q, Matrix.eye(rows))
    Q, _ = _QRdecomposition_optional(aug, normalize=False)
    return Q


def arnoldi_hessenberg(A, normalize=False):
    n = A.rows
    Q = Matrix.zeros(A.rows, 1)
    Q[0, 0] = 1
    H = Matrix.zeros(*A.shape)

    for j in range(n):
        v = A * Q[:, j]
        for i in range(j + 1):
            h = dot(Q[:, i], v)
            H[i, j] = h
            h /= dot(Q[:, i], Q[:, i])
            v -= h * Q[:, i]
            
        if j == n - 1:
            break
            
        h = dot(v, v)
        
        if h.is_zero:
            pad = orthogonal_pad(Q)
            v = pad[:, Q.cols]
        else:
            H[j + 1, j] = h
        Q = Matrix.hstack(Q, v)

    if normalize:
        D = [sqrt(dot(Q[:, i], Q[:, i])) for i in range(Q.cols)]
        Q = [Q[:, j] / D[j] for j in range(Q.cols)]
        Q = Matrix.hstack(*Q)
        H = Matrix.vstack(*[H[i, :] / D[i] for i in range(H.rows)])
        H = Matrix.hstack(*[H[:, j] / D[j] for j in range(H.cols)])
        
    return Q, H
```
Usage:
```python3
A = Matrix([
    [-4, -5, -3, 1, -2, 0, 1, -2],
    [4, 7, 3, -1, 3, 0, -1, 2],
    [0, -1, 0, 0, 0, 0, 0, 0],
    [-1, 1, 2, -4, 2, 0, -3, 1],
    [-8, -14, -5, 1, -6, 0, 1, -4],
    [4, 7, 4, -3, 3, -1, -3, 4],
    [2, -2, -2, 5, -3, 0, 4, -1],
    [6, 7, 3, 0, 2, 0, 0, 3]])

Q, H = arnoldi_hessenberg(A, normalize=False)
pprint(Q.H * A * Q - H)
pprint(Q.H * Q)

Q, H = arnoldi_hessenberg(A, normalize=True)
pprint(Q.H * A * Q - H)
pprint(Q.H * Q)
```


