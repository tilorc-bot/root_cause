# 7232: Suggestion: implement classical orthogonal polynomials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7232](https://github.com/sympy/sympy/issues/7232) |
| **State** | open |
| **Labels** | `imported`, `polys` |
| **Opened** | 2013-12-18 |
| **Updated** | 2019-04-14 |

## Body


The numpy library polynomial contains modules for Legendre, Chebyshev, Jacobi, Laguerre, and Hermite polynomials. In Maple these can be treated symbolically, so that, for example evaluating 2*x*ChebyshevT(n,x) returns ChebyshevT(n+1,x)+ChebyshevT(n-1,x). Similarly it is possible to perform derivatives and integration, evaluate products, etc.

Having this sort of capability in sympy would be a nice extension.

Original issue for #7232: http://code.google.com/p/sympy/issues/detail?id=4133
Original author: https://code.google.com/u/103073311122698598373/

