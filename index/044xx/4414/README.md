# 4414: Implement Lienard ODEs to solve Lane-Emden equation.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4414](https://github.com/sympy/sympy/issues/4414) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `solvers.dsolve` |
| **Opened** | 2009-03-06 |
| **Updated** | 2024-01-27 |

## Body

bc.. for n=1 :
In [14]: dsolve(f(x).diff(x, x)+2/x*f(x).diff(x)+f(x),f(x))

> Out[14]:
> C₁⋅sin(x sqrt(3)) + C₂⋅cos(x⋅sqrt(3) ) 

sin(x)/x (at least for the usual bc) is the solution

p. Original issue for "#4414":https://github.com/sympy/sympy/issues/4414: "http://code.google.com/p/sympy/issues/detail?id=1315":http://code.google.com/p/sympy/issues/detail?id=1315

p. Original author: "https://code.google.com/u/103943415108140063177/":https://code.google.com/u/103943415108140063177/

