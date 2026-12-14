# 21834: Faster matrix inverse using fraction-free LU solve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21834](https://github.com/sympy/sympy/issues/21834) |
| **State** | open |
| **Labels** | `Performance`, `domainmatrix`, `matrices` |
| **Opened** | 2021-08-07 |
| **Updated** | 2021-08-08 |

## Body

This is an implementation of faster fraction-free LU solve and its use in computing the inverse of a matrix. Fraction-free algorithms are much faster for matrices with polynomial entries as they can eliminate the need for costly polynomial gcd calculations. This implementation should be added to `DomainMatrix` and should be used by `Matrix` for computing the inverse and for solving linear systems.

The algorithms are from:

Fraction-free algorithms for linear and polynomial equations
George C. Nakos, Peter R. Turner, Robert M. Williams
ACM SIGSAM BulletinVolume 31Issue 3Sept. 1997 pp 11–19
https://doi.org/10.1145/271130.271133

Timings for `inv` function below:
```python
In [7]: for n in [1, 2, 4, 8, 16, 32, 64]:
   ...:     print(n)
   ...:     M = randMatrix(n)
   ...:     %time inv(M)
   ...: 
1
CPU times: user 591 µs, sys: 101 µs, total: 692 µs
Wall time: 586 µs
2
CPU times: user 447 µs, sys: 0 ns, total: 447 µs
Wall time: 453 µs
4
CPU times: user 736 µs, sys: 0 ns, total: 736 µs
Wall time: 741 µs
8
CPU times: user 3.31 ms, sys: 643 µs, total: 3.95 ms
Wall time: 3.56 ms
16
CPU times: user 21.7 ms, sys: 2.15 ms, total: 23.8 ms
Wall time: 25.2 ms
32
CPU times: user 118 ms, sys: 13.5 ms, total: 131 ms
Wall time: 132 ms
64
CPU times: user 843 ms, sys: 4.82 ms, total: 848 ms
Wall time: 853 ms
```

Timings for current Matrix.inv method:
```python
In [6]: for n in [1, 2, 4, 8, 16, 32, 64]:
   ...:     print(n)
   ...:     M = randMatrix(n)
   ...:     %time M.inv()
   ...: 
   ...: 
1
CPU times: user 877 µs, sys: 12 µs, total: 889 µs
Wall time: 908 µs
2
CPU times: user 1.52 ms, sys: 120 µs, total: 1.64 ms
Wall time: 1.56 ms
4
CPU times: user 6.05 ms, sys: 45 µs, total: 6.1 ms
Wall time: 6.14 ms
8
CPU times: user 30 ms, sys: 220 µs, total: 30.2 ms
Wall time: 30.4 ms
16
CPU times: user 14.6 s, sys: 144 ms, total: 14.7 s
Wall time: 14.9 s
32
^C---------------------------------------------------------------------------
KeyboardInterrupt 
```

The timings above are for integer matrices. The difference is much more significant for matrices with symbols:
```python
In [10]: %time ok = inv(M)
CPU times: user 65.9 ms, sys: 699 µs, total: 66.6 ms
Wall time: 67.3 ms

In [11]: %time ok = M.inv()
CPU times: user 1.7 s, sys: 11.8 ms, total: 1.72 s
Wall time: 1.73 s

In [12]: M = Matrix(symbols('x:16')).reshape(4, 4)

In [13]: %time ok = inv(M)
CPU times: user 250 ms, sys: 1.59 ms, total: 252 ms
Wall time: 254 ms

In [14]: %time ok = M.inv()  # not sure how long this takes...
^C---------------------------------------------------------------------------
KeyboardInterrupt
```

The code is below along with a matrix that can be inverted in 15 seconds on this computer using the `inv` function below but takes an extremely long time (not sure how long) using the current `Matrix.inv` method:
```python
from sympy import *
from sympy.polys.matrices import DomainMatrix


def inv(M):
    assert M.is_square
    return fflu_solve(M, eye(*M.shape))


def fflu_solve(M, b):
    m, n = M.shape
    m, o = b.shape
    LU = DomainMatrix.from_Matrix(M).to_dense().rep
    b = DomainMatrix.from_Matrix(b).to_dense().rep
    K = LU.domain
    swaps = ddm_ifflu(LU, K)
    y = ddm_fffs(LU, b, swaps, K)
    x, d = ddm_ffbs(LU, y, K)
    if True:
        x_dm = DomainMatrix(x, (n, o), K).to_field()
        d_dm = x_dm.domain.convert_from(d, K)
        x_dm = x_dm.applyfunc(lambda e: e/d_dm)
        return x_dm.to_Matrix()
    else:
        return DomainMatrix(x, (n, o), K).to_Matrix() / K.to_sympy(d)


def ddm_ifflu(a, K):
    """a  <--  LU(a)"""
    if not a:
        return a
    m, n = len(a), len(a[0])

    swaps = []

    for i in range(min(m, n)):
        if not a[i][i]:
            for ip in range(i+1, m):
                if a[ip][i]:
                    swaps.append((i, ip))
                    a[i], a[ip] = a[ip], a[i]
                    break
            else:
                # M = Matrix([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 1], [0, 0, 1, 2]])
                continue
        for j in range(i+1, m):
            for k in range(i+1, n):
                a[j][k] = a[i][i]*a[j][k] - a[j][i]*a[i][k]
                if i > 1:
                    a[j][k] = K.exquo(a[j][k], a[i-1][i-1])

    return swaps


def ddm_fffs(LU, b, swaps, K):
    """Solve L y = b"""
    m, n, o = len(LU), len(LU[0]), len(b[0])

    y = [row[:]  for row in b]
    for i1, i2 in swaps:
        y[i1], y[i2] = y[i2], y[i1]

    for i in range(m-1):
        for j in range(i+1, m):
            for k in range(o):
                y[j][k] = LU[i][i]*y[j][k] - LU[j][i]*y[i][k]
                if i > 1:
                    y[j][k] = K.exquo(y[j][k], LU[i-1][i-1])

    if m > n:
        for i in range(n, m):
            for j in range(o):
                if y[i][j]:
                    raise NonInvertibleMatrixError

    return y


def ddm_ffbs(LU, y, K):
    """Solve Ux = y"""
    m, n, o = len(LU), len(LU[0]), len(y[0])

    x = [row[:]  for row in y]

    d = LU[n-1][n-1]  # determinant
    for k in range(o):
        for i in reversed(range(n)):
            if not LU[i][i]:
                raise NonInvertibleMatrixError
            x[i][k] = d * x[i][k]
            for j in range(i+1, n):
                x[i][k] = x[i][k] - LU[i][j] * x[j][k]
            x[i][k] = K.exquo(x[i][k], LU[i][i])
    return x, d


if __name__ == "__main__":

    R0, R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11 = symbols('R0:12')

    H = Matrix([
    [ 1,  0, 0,  0,  0, 0,  0,  0, 0, 0, 0, 0, -R5,   0,    0,   0,   0,    0,   0,   0,   0,   0,   0,   0],
    [ 0,  1, 0,  0,  0, 0,  0,  0, 0, 0, 0, 0,   0, -R4,    0,   0,   0,    0,   0,   0,   0,   0,   0,   0],
    [ 0,  0, 1,  0,  0, 0,  0,  0, 0, 0, 0, 0,   0,   0, -R11,   0,   0,    0,   0,   0,   0,   0,   0,   0],
    [ 0,  0, 0,  1,  0, 0,  0,  0, 0, 0, 0, 0,   0,   0,    0, -R9,   0,    0,   0,   0,   0,   0,   0,   0],
    [ 0,  0, 0,  0,  1, 0,  0,  0, 0, 0, 0, 0,   0,   0,    0,   0, -R7,    0,   0,   0,   0,   0,   0,   0],
    [ 0,  0, 0,  0,  0, 1,  0,  0, 0, 0, 0, 0,   0,   0,    0,   0,   0, -R10,   0,   0,   0,   0,   0,   0],
    [ 0,  0, 0,  0,  0, 0,  1,  0, 0, 0, 0, 0,   0,   0,    0,   0,   0,    0, -R8,   0,   0,   0,   0,   0],
    [ 0,  0, 0,  0,  0, 0,  0,  1, 0, 0, 0, 0,   0,   0,    0,   0,   0,    0,   0, -R6,   0,   0,   0,   0],
    [ 0,  0, 0,  0,  0, 0,  0,  0, 1, 0, 0, 0,   0,   0,    0,   0,   0,    0,   0,   0, -R3,   0,   0,   0],
    [ 0,  0, 0,  0,  0, 0,  0,  0, 0, 1, 0, 0,   0,   0,    0,   0,   0,    0,   0,   0,   0, -R2,   0,   0],
    [ 0,  0, 0,  0,  0, 0,  0,  0, 0, 0, 1, 0,   0,   0,    0,   0,   0,    0,   0,   0,   0,   0, -R1,   0],
    [ 0,  0, 0,  0,  0, 0,  0,  0, 0, 0, 0, 1,   0,   0,    0,   0,   0,    0,   0,   0,   0,   0,   0, -R0],
    [-1,  0, 1, -1,  0, 0,  0,  0, 1, 0, 0, 0,   0,   0,    0,   0,   0,    0,   0,   0,   0,   0,   0,   0],
    [ 0, -1, 0,  1, -1, 0,  0,  0, 0, 1, 0, 0,   0,   0,    0,   0,   0,    0,   0,   0,   0,   0,   0,   0],
    [-1,  0, 1, -1,  0, 1, -1,  0, 0, 0, 1, 0,   0,   0,    0,   0,   0,    0,   0,   0,   0,   0,   0,   0],
    [ 0, -1, 0,  1, -1, 0,  1, -1, 0, 0, 0, 1,   0,   0,    0,   0,   0,    0,   0,   0,   0,   0,   0,   0],
    [ 0,  0, 0,  0,  0, 0,  0,  0, 0, 0, 0, 0,   1,   0,    0,   0,   0,    0,   0,   0,   1,   0,   1,   0],
    [ 0,  0, 0,  0,  0, 0,  0,  0, 0, 0, 0, 0,   0,   1,    0,   0,   0,    0,   0,   0,   0,   1,   0,   1],
    [ 0,  0, 0,  0,  0, 0,  0,  0, 0, 0, 0, 0,   0,   0,    1,   0,   0,    0,   0,   0,  -1,   0,  -1,   0],
    [ 0,  0, 0,  0,  0, 0,  0,  0, 0, 0, 0, 0,   0,   0,    0,   1,   0,    0,   0,   0,   1,  -1,   1,  -1],
    [ 0,  0, 0,  0,  0, 0,  0,  0, 0, 0, 0, 0,   0,   0,    0,   0,   1,    0,   0,   0,   0,   1,   0,   1],
    [ 0,  0, 0,  0,  0, 0,  0,  0, 0, 0, 0, 0,   0,   0,    0,   0,   0,    1,   0,   0,   0,   0,  -1,   0],
    [ 0,  0, 0,  0,  0, 0,  0,  0, 0, 0, 0, 0,   0,   0,    0,   0,   0,    0,   1,   0,   0,   0,   1,  -1],
    [ 0,  0, 0,  0,  0, 0,  0,  0, 0, 0, 0, 0,   0,   0,    0,   0,   0,    0,   0,   1,   0,   0,   0,   1]])

    import time
    start = time.time()
    Hinv = inv(H)  # <---- invert the matrix
    taken = time.time() - start
    print('%.1f seconds' % (taken,))
```
