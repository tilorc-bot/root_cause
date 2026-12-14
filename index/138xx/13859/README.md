# 13859: inv(matrix) should exist just like matrix.inv() does

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13859](https://github.com/sympy/sympy/issues/13859) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2018-01-08 |
| **Updated** | 2019-02-27 |

## Body

The inverse of a matrix M can be computed as  M.inv(). It should also be able to be computed using inv(M) which is more intuitive for people using Matlab or Scilab. 
det(Matrix) exists to compute the determinant of a matrix, similarly inv(Matrix) can also be added.
