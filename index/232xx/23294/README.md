# 23294: Cannot solve semi, quad and higher degree and higher order partial differential Equations .

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23294](https://github.com/sympy/sympy/issues/23294) |
| **State** | open |
| **Labels** | `solvers.pdsolve` |
| **Opened** | 2022-03-26 |
| **Updated** | 2022-04-02 |

## Body

## Description:
Only First Order Linear Partial differential Equations can be solve with pdsolve(). 
Other methods to solve semi, quad or higher degree and order partial differential equations and partial differential equation with more than two variables are also unable to solve with pdsolve.
```
from sympy import *

x = Symbol('x')
y = Symbol('y')
z = Symbol('z')

f, g = symbols('f g', cls=Function)
f = f(x,y)
eq = Eq(f.diff(x)+f.diff(y),0)
print(eq, '\n')
sol = pdsolve(eq)
print(classify_pde(eq), '\n')
print(sol, '\n')

g = g(x,y)
eq2 = Eq(g.diff(x)**2 -g.diff(y),0)
print(eq2, '\n')
print(classify_pde(eq2), '\n')
sol2 = pdsolve(eq2)
print(sol2)

```
Output : 
```
Eq(Derivative(f(x, y), x) + Derivative(f(x, y), y), 0) 

('1st_linear_constant_coeff_homogeneous',) 

Eq(f(x, y), F(x - y)) 

Eq(Derivative(g(x, y), x)**2 - Derivative(g(x, y), y), 0) 

('1st_linear_constant_coeff_homogeneous',)

Traceback (most recent call last):
  File "/home/nitish/sympy/Mywork/sympy1.py", line 18, in <module>
    sol2 = pdsolve(eq2)
  File "/home/nitish/.local/lib/python3.8/site-packages/sympy/solvers/pde.py", line 169, in pdsolve
    hints = _desolve(eq, func=func, hint=hint, simplify=True,
  File "/home/nitish/.local/lib/python3.8/site-packages/sympy/solvers/deutils.py", line 241, in _desolve
    raise NotImplementedError(dummy + "solve" + ": Cannot solve " + str(eq))
NotImplementedError: psolve: Cannot solve Derivative(g(x, y), x)**2 - Derivative(g(x, y), y)
```
