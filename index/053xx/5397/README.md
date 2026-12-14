# 5397: Iterative methods to solve Ax = B

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5397](https://github.com/sympy/sympy/issues/5397) |
| **State** | open |
| **Labels** | `Enhancement`, `Needs Decision`, `imported`, `matrices` |
| **Opened** | 2011-04-23 |
| **Updated** | 2015-04-17 |

## Body

```
Sympy currently doesn't have iterative methods to solve Ax=B.
The methods are essentially numerical, though. What is the right place for them ?
The methods are easy to implement. Should not take more than 1-2 days to implement each.

According to me, sympy/matrices should be independent from any another sources. Symbolic and Numeric algorithms should both be in sympy/matrices/matrices.py
That is what I see in sympy/matrices future.

So, the question to the community is,

1) Is this vision justified, that of symbolic+numeric algorithms both in sympy/matrices ?

2) Are iterative methods important enough for Sympy ? 

[0] http://en.wikipedia.org/wiki/Jacobi_method [1] http://en.wikipedia.org/wiki/Gauss%E2%80%93Seidel_method [2] http://en.wikipedia.org/wiki/Successive_over-relaxation
```

Original issue for #5397: http://code.google.com/p/sympy/issues/detail?id=2298
Original author: https://code.google.com/u/107298455532294735855/
Original owner: https://code.google.com/u/107298455532294735855/

