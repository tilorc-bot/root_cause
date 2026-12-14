# 11155: can't expand derivative of sum of functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11155](https://github.com/sympy/sympy/issues/11155) |
| **State** | open |
| **Labels** | `calculus`, `concrete` |
| **Opened** | 2016-05-24 |
| **Updated** | 2021-12-02 |

## Body

In the code below the differentation should expand to  diff(U,y)  + diff(dU,y)

``` python
import sympy
print sympy.__version__
from sympy import *
init_printing(use_latex='mathjax')

y, y_i, y_f, xi, Y = symbols('y y_i y_f xi Y')

#
#b = Function('b')(y)
b = Symbol('b')

#displacement
u = Function('u')(y) 

U = Function('U')(y)
dU = Function('\delta U')(y)

#dislocation energy per unit length
E_d = Function('E_d')(y) 
#E_d = Symbol("E_d") 

#dislocation per unit area
rho = (1/b)*diff(u,y,y)

#plastic strain
e_d = integrate(b*rho.subs(y,xi),(xi,0,y)) 

#elastic strain
e_e = diff(u,y) 

e_2 = e_e + e_d
e_2 = e_2.expand()
Pi_e = Y*e_2**2
Pi_d = E_d*rho

#total energy density
Pi = Pi_e + Pi_d
Pi = Pi.expand()
Pi


#change of variable e_e == U
Pi = Pi.subs(e_e,U).subs(e_e.subs(y,xi).subs(xi,0),U.subs(y,0))
Pi


Pi_1 = Pi
Pi_2 = Pi.subs(U, U+dU).expand()
dPi = Pi_2.expand() - Pi_1
dPi.args[1].args[1].expand()

```

