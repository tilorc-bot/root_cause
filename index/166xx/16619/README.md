# 16619: convenience methods for matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16619](https://github.com/sympy/sympy/issues/16619) |
| **State** | open |
| **Labels** | `Enhancement`, `matrices` |
| **Opened** | 2019-04-10 |
| **Updated** | 2020-01-25 |

## Body

Here are some functions that might be useful to have for working with matrices:
```python
def randMatrixBigDiag(rows, cols=None, lo=0, hi=100, symmetric=False):
    """Return a matrix filled with random values such that no
    value is greater than the values on the diagonals in the same
    row or column containing the value.

    Examples
    ========

    >>> randMatrixBigDiag(4)
    Matrix([
    [20,  6,  7, 12],
    [ 0, 36, 19, 23],
    [17, 15, 43, 20],
    [10,  5,  3, 45]])
    >>> randMatrixBigDiag(4, symmetric=True)
    Matrix([
    [56, 54, 17, 30],
    [54, 87,  5, 17],
    [17,  5, 35, 16],
    [30, 17, 16, 34]])
    >>> randMatrixBigDiag(4, 5)
    Matrix([
    [55, 28, 31, 23],
    [29, 32,  3,  6],
    [12, 16, 75, 42],
    [30,  1, 14, 56]])
    >>> randMatrixBigDiag(4, hi=10, symmetric=True)
    Matrix([
    [6, 5, 1, 2],
    [5, 7, 2, 2],
    [1, 2, 9, 1],
    [2, 2, 1, 5]])
    """
    from random import randint
    cols = rows if cols is None else cols
    d = [randint(lo, hi) for i in range(min(rows, cols))]
    A = diag(*d)
    if symmetric:
        if not len(set(A.shape)) == 1:
            raise ValueError('only a square matrix can be symmetric')
        for i in range(A.rows):
            for j in range(i + 1, A.cols):
                A[j,i] = A[i,j] = randint(0, min(d[i], d[j]) - 1)
    else:
        for i in range(A.rows):
            for j in range(A.cols):
                if i != j:
                    A[i,j] = randint(0, min(d[i], d[j]) - 1)
    return A

def upper(a, diag=0):
    """
    Examples
    ========

    >>> upper(ones(4,2))
    Matrix([
    [1, 1],
    [0, 1],
    [0, 0],
    [0, 0]])
    >>> upper(ones(2,4))
    Matrix([
    [1, 1, 1, 1],
    [0, 1, 1, 1]])
    >>> upper(ones(3), diag=1)
    Matrix([
    [0, 1, 1],
    [0, 0, 1],
    [0, 0, 0]])
    """
    b = Matrix(a)
    d = min(a.rows, a.cols)
    for i in range(d):
        for j in range(i + diag):
            b[i, j] = 0
    for i in range(d, a.rows):
        for j in range(a.cols):
            b[i, j] = 0
    return b

def lower(a, diag=0):
    """
    Examples
    ========

    >>> lower(ones(4), -1)
    Matrix([
    [0, 0, 0, 0],
    [1, 0, 0, 0],
    [1, 1, 0, 0],
    [1, 1, 1, 0]])
    >>> lower(ones(2, 4))
    Matrix([
    [1, 0, 0, 0],
    [1, 1, 0, 0]])
    >>> lower(ones(4, 2))
    Matrix([
    [1, 0],
    [1, 1],
    [1, 1],
    [1, 1]])
    """
    b = Matrix(a)
    i0 = diag + 1
    for i in range(a.rows):
        for j in range(i + i0, a.cols):
            b[i, j] = 0
    return b
```
