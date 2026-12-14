# 9060: Matrix doesn't rref for floating point numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9060](https://github.com/sympy/sympy/issues/9060) |
| **State** | open |
| **Labels** | `floats`, `matrices` |
| **Opened** | 2015-02-26 |
| **Updated** | 2019-07-05 |

## Body

The following Matrix doesn't row reduce correctly

``` Python
A = sympy.Matrix([
    [0.9, -0.1, -0.2, 0],
    [-0.8, 0.9, -0.4, 0],
    [-0.1, -0.8, 0.6, 0]
])
A.rref()
# Output
(Matrix([
 [1.0,   0,   0, 0],
 [  0, 1.0,   0, 0],
 [  0,   0, 1.0, 0]]), [0, 1, 2])
```

While in Matlab the result is

``` Matlab
A = [0.9 -0.1 -0.2 0; -0.8 0.9 -0.4 0; -0.1 -0.8 0.6 0]
rref(A)
% Output
ans =
    1.0000             0   -0.3014         0
         0        1.0000   -0.7123         0
         0             0         0         0
```

