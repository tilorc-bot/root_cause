# 5388: Eigenvectors should have conventions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5388](https://github.com/sympy/sympy/issues/5388) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `matrices` |
| **Opened** | 2011-04-20 |
| **Updated** | 2021-11-19 |

## Body

```
I tried this with my SVD4 branch.


In [52]: M = Matrix(((0,1),(1,0),(1,1)))

In [53]: P, Q, R = M.SVD()

In [54]: P
Out[54]: 
⎡  ⎽⎽⎽     ⎽⎽⎽     ⎽⎽⎽⎤
⎢╲╱ 6   -╲╱ 2   -╲╱ 3 ⎥
⎢─────  ──────  ──────⎥
⎢  6      2       3   ⎥
⎢                     ⎥
⎢  ⎽⎽⎽    ⎽⎽⎽      ⎽⎽⎽⎥
⎢╲╱ 6   ╲╱ 2    -╲╱ 3 ⎥
⎢─────  ─────   ──────⎥
⎢  6      2       3   ⎥
⎢                     ⎥
⎢  ⎽⎽⎽            ⎽⎽⎽ ⎥
⎢╲╱ 6           ╲╱ 3  ⎥
⎢─────    0     ───── ⎥
⎣  3              3   ⎦

In [55]: Q
Out[55]: 
⎡  ⎽⎽⎽   ⎤
⎢╲╱ 3   0⎥
⎢        ⎥
⎢  0    1⎥
⎢        ⎥
⎣  0    0⎦

In [56]: R
Out[56]: 
⎡  ⎽⎽⎽     ⎽⎽⎽⎤
⎢╲╱ 2   -╲╱ 2 ⎥
⎢─────  ──────⎥
⎢  2      2   ⎥
⎢             ⎥
⎢  ⎽⎽⎽    ⎽⎽⎽ ⎥
⎢╲╱ 2   ╲╱ 2  ⎥
⎢─────  ───── ⎥
⎣  2      2   ⎦

In [57]: P*Q*R.T
Out[57]: 
⎡1  0⎤
⎢    ⎥
⎢0  1⎥
⎢    ⎥
⎣1  1⎦

The reason this doesn't work is because of the eigenvector 
In [67]: R[:,1:]
Out[67]: 
⎡   ⎽⎽⎽⎤
⎢-╲╱ 2 ⎥
⎢──────⎥
⎢  2   ⎥
⎢      ⎥
⎢  ⎽⎽⎽ ⎥
⎢╲╱ 2  ⎥
⎢───── ⎥
⎣  2   ⎦

with the negative number above the positive.
My Algorithm would have worked for this example, if a convention would have been taken which would make the negative number below the positive one. Like this:
In [69]: R[:,1:]
Out[69]: 
⎡  ⎽⎽⎽ ⎤
⎢╲╱ 2  ⎥
⎢───── ⎥
⎢  2   ⎥
⎢      ⎥
⎢   ⎽⎽⎽⎥
⎢-╲╱ 2 ⎥
⎢──────⎥
⎣  2   ⎦

Sage does it so, 
sage: A = Matrix([[1,2],[2,1]])
sage: a,b =A.eigenvectors_right()
sage: b[1]
[
(1, -1)
]
```

Original issue for #5388: http://code.google.com/p/sympy/issues/detail?id=2289
Original author: https://code.google.com/u/107298455532294735855/
Original owner: https://code.google.com/u/107298455532294735855/

