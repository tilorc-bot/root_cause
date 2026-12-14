# 5400: RFC: Basis, and/or VectorSpace class required

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5400](https://github.com/sympy/sympy/issues/5400) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `matrices` |
| **Opened** | 2011-04-24 |
| **Updated** | 2021-11-19 |

## Body

```
Often, in linear systems, the solution is infinite. The solution vector x spans a vectorspace. Currently, Sympy doesn't have support for infinite number of solutions. One way would be to calculate the orthogonal basis of the vector space, and put in the Basis class.
The current methods for diagonalize aren't very sturdy. One class (Matrix) doesn't suffice to have all the intricacies of Linear Algebra.
According to me, implementing the Basis/VectorSpace class will take Sympy's Linear Algebra to the forward direction, and will open new possibilities.
I encountered this handicap of sympy's matrices when I was making SVD. So that will be the first thing that will be completed after making this class.

Ideas, opinions and suggestions are welcome.
```

Original issue for #5400: http://code.google.com/p/sympy/issues/detail?id=2301
Original author: https://code.google.com/u/107298455532294735855/
Original owner: https://code.google.com/u/107298455532294735855/

