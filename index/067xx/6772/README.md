# 6772: Matrices of matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6772](https://github.com/sympy/sympy/issues/6772) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `matrices` |
| **Opened** | 2013-02-28 |
| **Updated** | 2021-11-19 |

## Body

```
The null space is of dimension 2x5
It comes as a list
Converting it to a matrix results a vector instead of a list....


A_s = [[2,0,4,4,6],
       [0,0,1,4,2],
       [4,0,8,8,12],
       [6,4,2,12,0]]
A = Matrix(A_s)
A_null = A.nullspace()
Am_null = Matrix(A_null)
print 'Am_null', Am_null

Should the result 'Am_null' not be a matrix?? Now it is a vector....?
```

Original issue for #6772: http://code.google.com/p/sympy/issues/detail?id=3673
Original author: https://code.google.com/u/108450296109237697967/

