# 11799: Something wrong with the Riemann tensor?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11799](https://github.com/sympy/sympy/issues/11799) |
| **State** | open |
| **Labels** | `diffgeom` |
| **Opened** | 2016-11-02 |
| **Updated** | 2016-12-31 |

## Body

I use the following code to calculate the Riemann tensor of ds^2 = f(x,y)^2 (dx^2+dy^2)

from sympy.diffgeom import Manifold, Patch, CoordSystem
from sympy.diffgeom import TensorProduct as TP
from sympy.diffgeom import metric_to_Riemann_components as Riemann
from sympy.diffgeom import metric_to_Christoffel_2nd as Christoffel
from sympy import Symbol, Function, latex, sin
 
n = 2
M = Manifold('M', n)
P = Patch('P', M)
 
coord = CoordSystem('coord', P, ['x%s'%i for i in range(n)])
x = coord.coord_functions()
dx = coord.base_oneforms()

f = Function('f')
g = [[f(x[0],x[1])**2, 0], [0, f(x[0],x[1])**2]]
metric = sum([g[i][j]*TP(dx[i], dx[j]) for i in range(n) for j in range(n)])

R = Riemann(metric)

it returns, for example, R[0,1,0,1] is

-2*Subs(Derivative(f(_#_1(_Dummy_20), x1), _#_1(_Dummy_20), _#_1(_Dummy_20)), (_#_1(_Dummy_20),), (x0,))/f(x0, x1) - 2*Subs(Derivative(f(x0, _#_0(_Dummy_20)), _#_0(_Dummy_20), _#_0(_Dummy_20)), (_#_0(_Dummy_20),), (x1,))/f(x0, x1) + Subs(Derivative(f(_xi_1, x1), _xi_1), (_xi_1,), (x0,))**2/f(x0, x1)**2 + Subs(Derivative(f(x0, _xi_2), _xi_2), (_xi_2,), (x1,))**2/f(x0, x1)**2

we can see that the coefficient of every term is -2, -2, 1, 1, but the answer the textbook gives is -1, -1, 1, 1. What's wrong? my code or sympy itself?
