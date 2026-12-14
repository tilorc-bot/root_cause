# 15940: trigsimp or simplify fails to simplify this inverse trigonometric identity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15940](https://github.com/sympy/sympy/issues/15940) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-02-07 |
| **Updated** | 2026-08-02 |

## Body

Following code is tested in Sympy 1.3.
```
from sympy import Symbol, acos, sqrt, atan
D = Symbol('D', positive=True)
e = acos(D) + 2*atan(D/(sqrt(-D + 1)*sqrt(D + 1)) - 1/sqrt(-D**2 + 1))
trigsimp(e)
acos(D) + 2*atan(D/(sqrt(-D + 1)*sqrt(D + 1)) - 1/sqrt(-D**2 + 1)) 
simplify(e)
acos(D) + 2*atan(D/(sqrt(-D + 1)*sqrt(D + 1)) - 1/sqrt(-D**2 + 1))
```
This also does not simplify if 0<D<1
```
from sympy import Symbol, acos, sqrt, atan
from sympy import *
x = Symbol('x', positive=True)
D=1/x**2 +1
e = acos(D) + 2*atan(D/(sqrt(-D + 1)*sqrt(D + 1)) - 1/sqrt(-D**2 + 1))
trigsimp(e)
acos(1 + x**(-2)) - 2*atan(I*x*(1 + x**(-2))/sqrt(2 + x**(-2)) + 1/sqrt(-(1 + x**(-2))**2 + 1))
simplify(e)
acos(1 + x**(-2)) - 2*I*atanh(1/sqrt(2*x**2 + 1))
```
Expected result is `0` beacuse its a basic inverse trigonometric identity.
