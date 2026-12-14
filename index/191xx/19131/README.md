# 19131: Should matrix expressions raise in __new__ or doit?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19131](https://github.com/sympy/sympy/issues/19131) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2020-04-16 |
| **Updated** | 2020-04-17 |

## Body

I don't know whether this should raise:
```julia
In [9]: MatPow(ZeroMatrix(2, 2), -1)                                                                                              
Out[9]: 
   -1
(𝟘) 
```
For a non-square matrix it raises before calling doit:
```julia
In [4]: MatPow(ZeroMatrix(2, 3), -1)                                                                                              
---------------------------------------------------------------------------
NonSquareMatrixError
```

_Originally posted by @oscarbenjamin in https://github.com/sympy/sympy/pull/19104#issuecomment-614055843_
