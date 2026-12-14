# 18637: matrix slicing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18637](https://github.com/sympy/sympy/issues/18637) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-02-11 |
| **Updated** | 2020-02-12 |

## Body

While solving #18459 i came to know that sympy matrix slice is quite different from numpy slice. For example:
```
A =   Matrix([[1, 2, 3, 4], [4, 5, 6, 7], [8, 9, 10, 11], [12, 13, 14, 15]])
A[1::-1] = [2, 1]
A[1::-1,:] = Matrix([[4, 5, 6, 7], [1, 2, 3, 4]])
A[:-1] = [1, 2, 3, 4, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
```

While in numpy:
```
A[1::1] = array([[4, 5, 6, 7], [1, 2, 3, 4]]) = A[1::-1,:]
A[:-1] = array([[ 1,  2,  3,  4],
       [ 4,  5,  6,  7],
       [ 8,  9, 10, 11]])
```
Is this expected or a bug?
