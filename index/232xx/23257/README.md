# 23257: Missing support for partial derivative equations of 3 and more variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23257](https://github.com/sympy/sympy/issues/23257) |
| **State** | open |
| **Labels** | `solvers.pdsolve` |
| **Opened** | 2022-03-18 |
| **Updated** | 2022-04-03 |

## Body

```
from sympy import *

init_printing(use_latex=False, use_unicode=False)

x = Symbol("x", real=True)
y = Symbol("y", real=True)
z = Symbol("z", real=True)

F_1 = x ** 2
F_2 = 3 * x * z ** 2

G_1 = Function("G_1")(z)
G_2 = Function("G_2")(z)
eq_1 = Eq(-Derivative(G_2, z), F_1)
eq_2 = Eq(+Derivative(G_1, z), F_2)
display(eq_1)
display(dsolve(eq_1, G_2))
display(eq_2)
display(dsolve(eq_2, G_1))

G_1 = Function("G_1")(y, z)
G_2 = Function("G_2")(y, z)
eq_1 = Eq(-Derivative(G_2, z), F_1)
eq_2 = Eq(+Derivative(G_1, z), F_2)
display(eq_1)
display(pdsolve(eq_1, G_2))
display(eq_2)
display(pdsolve(eq_2, G_1))

G_1 = Function("G_1")(x, y, z)
G_2 = Function("G_2")(x, y, z)
eq_1 = Eq(-Derivative(G_2, z), F_1)
eq_2 = Eq(+Derivative(G_1, z), F_2)
display(eq_1)
display(pdsolve(eq_1, G_2))
display(eq_2)
display(pdsolve(eq_2, G_1))
```
Outputs : 
```
  d             2
- --(G_2(z)) = x 
  dz             

               2  
G_2(z) = C1 - x * z

  d                     2
  --(G_1(z)) = 3 * x * z 
  dz                 

                   3
G_1(z) = C1 + x * z 

  d                2
- --(G_2(y, z)) = x 
  dz                

               2          
G_2(y, z) = - x * z + F(-y)

  d                        2
  --(G_1(y, z)) = 3 * x * z 
  dz                    
                 3       
G_1(y, z) = x * z  + F(y)

  d                   2
- --(G_2(x, y, z)) = x 
  dz

---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
...
NotImplementedError: Right now only partial differential equations of two variables are supported
```
