# 4227: .rref() sometimes returns invalid results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4227](https://github.com/sympy/sympy/issues/4227) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `matrices` |
| **Opened** | 2008-10-02 |
| **Updated** | 2019-07-06 |

## Body

bc.. Older version of sympy:

In [42]: A
Out[42]: 
array([[ 1.61803399,  1.        ],
       [ 1.        ,  0.61803399]])

In [43]: A[0]/A[0,0]
Out[43]: array([ 1.        ,  0.61803399])

In [44]: sympy.Matrix(A).rref()[0]
Out[44]: 
[1,                          1E-28]
[0, 0.9999999999999999999999999998]

Latest version of sympy:

In [9]: sympy.Matrix(A).rref()[0]
Out[9]: 
[0.381966011250105, 0]
[                1, 1]

Correct result has zeros in last row:

In [46]: sympy.Matrix([[2, 1], [2/1.6, 1/1.6]]).rref()[0]
Out[46]: 
[1, 1/2]
[0,   0]

p. Original issue for "#4227":https://github.com/sympy/sympy/issues/4227: "http://code.google.com/p/sympy/issues/detail?id=1128":http://code.google.com/p/sympy/issues/detail?id=1128

p. Original author: "https://code.google.com/u/104831275312843762750/":https://code.google.com/u/104831275312843762750/

