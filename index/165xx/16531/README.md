# 16531: another 2nd order pde with problems

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16531](https://github.com/sympy/sympy/issues/16531) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-04-02 |
| **Updated** | 2019-04-06 |

## Body

Here's another one. I would like to solve a second order pde. Since this is not directly implemented in sympy as of yet, I tried proceeding by separation. 

```
from sympy import *
u = Function('u')
R = Function('R')
T = Function('T')
ch, u0, dw, Diam, kh, Eoed, gammaw = symbols('c_h, u_0, d_w, D, k_h, E_{oed}, \gamma_w', real=True)
r, t, x, y = symbols('r, t, x, y', real=True, positive=True)
lamb = symbols('\lambda', negative=True, real=True)

eq = Eq((1/r)*u(r,t).diff(r)+u(r,t).diff(r,2)-(1/ch)*u(r,t).diff(t))
R_sep, T_sep = pde_separate(eq, u(r,t), [R(r), T(t)], strategy='mul')
R_sep, T_sep
classify_ode(R_sep)
dsolve(R_sep-lamb, R(r))
```

sympy seems to be able to classify the separated ODE as 'Liouville' and 'Liouville-Integral'. However the `dsolve` returns a NotImplementedError.
