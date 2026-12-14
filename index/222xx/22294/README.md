# 22294: Bernoulli differential equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22294](https://github.com/sympy/sympy/issues/22294) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2021-10-16 |
| **Updated** | 2021-10-17 |

## Body

Hi! 

I have the  new problem with solving Bernoulli equation: 
```
from sympy import *
from IPython.display import display
x = symbols("x")
y = Function("y")
y_ = Derivative(y(x), x)
eq = Eq(y_-y(x), x*y(x)**2)
display(eq)
display(dsolve(eq))
eq2 = Eq(y_-y(x), -x*y(x)**2)
display(eq2)
display(dsolve(eq2))
```
Two equations are almost the same, but the first one is solved correctly, and the second one is solved only by series decomposition. Again online version of SymPy solves both equations correctly. 

Regards, Nikolay
