# 21694: solve hangs while solving simutaneous equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21694](https://github.com/sympy/sympy/issues/21694) |
| **State** | open |
| **Labels** | `Performance`, `domainmatrix`, `solvers`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2021-07-02 |
| **Updated** | 2021-07-02 |

## Body

The system hangs while solving the given equation.
```
from sympy import *


ux,uy,uz,A_mn,B_mn,C_mn,n,x,y,a,m,b,C,nu,k1,k2,h,X,Y,Z,D_mn,E_mn,F_mn,E,l,beta,R,beta_0 = symbols("ux,uy,uz,A_mn,B_mn,C_mn,n,x,y,a,m,b,C,nu,k1,k2,h,X,Y,Z,D_mn,E_mn,F_mn,E,l,beta,R,beta_0")


eq1 = -pi**2*A_mn*m**2/l**2 + A_mn*n**2*nu/(2*R**2) - A_mn*n**2/(2*R**2) + pi*B_mn*m*n*nu/(2*R*l) + pi*B_mn*m*n/(2*R*l) + pi*C_mn*m*nu/(R*l) + D_mn/C

eq2 = pi*A_mn*m*n*nu/(2*R*l) + pi*A_mn*m*n/(2*R*l) + pi**2*B_mn*m**2*nu/(2*l**2) - pi**2*B_mn*m**2/(2*l**2) - B_mn*n**2/R**2 - pi**2*C_mn*h**2*m**2*n/(12*R**2*l**2) - C_mn*n/R**2 - C_mn*h**2*n**3/(12*R**4) + E_mn/C

eq3 = -pi*A_mn*m*nu/(R*l) + pi**2*B_mn*h**2*m**2*n/(12*R**2*l**2) + B_mn*n/R**2 + B_mn*h**2*n**3/(12*R**4) + pi**4*C_mn*h**2*m**4/(12*l**4) + pi**2*C_mn*h**2*m**2*n**2/(6*R**2*l**2) + C_mn/R**2 + C_mn*h**2*n**4/(12*R**4) - F_mn/C

solution = solve([eq1,eq2,eq3],[A_mn,B_mn,C_mn])

```


