# 20217: dsolve endless computation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20217](https://github.com/sympy/sympy/issues/20217) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2020-10-06 |
| **Updated** | 2021-01-09 |

## Body

Hello,

I'm not sure if I do things rights as I'm pretty new to sympy but I was trying to solve an equation where I needed the constant of integration. Looking at the documentation, it says that using dsolve is a possibility + it would find C1 for me which would be perfect.
Unfortunately, it seems that sympy goes to endless computation. I can resolve my issue by using integrate/solve but I wonder what is going on with dsolve and if it is something you might be interested to take a look at.

Here is some code to show the problem:
```python
import sympy
from sympy import *
t,a,b,c, t_ref, z, C1= symbols("t a b c t_ref z C1")
f = Function("f")(t)
de = Eq(f.diff(t), -a*b*exp(a*t)*exp(-a*c))
de
initial_condition = Eq(f.subs(t,t_ref), z)
initial_condition
print("=== using integrate + solve ===")
general_solution = de.rhs.integrate(t) + C1
Eq(f, general_solution)
C1_sol = solve(Eq(general_solution.subs(t, t_ref), z), C1)[0]
Eq(C1, C1_sol)
solution = general_solution.subs(C1, C1_sol)
Eq(f,simplify(solution))
print("=== using integrate + solve ===")
dsolve(de, f, ics={initial_condition.lhs: initial_condition.rhs})
# infinite computation
```
On a console, I end up with the following:
```python
>>> import sympy
>>> from sympy import *
>>> t,a,b,c, t_ref, z, C1= symbols("t a b c t_ref z C1")
>>> f = Function("f")(t)
>>> de = Eq(f.diff(t), -a*b*exp(a*t)*exp(-a*c))
>>> de
d                -a⋅c  a⋅t
──(f(t)) = -a⋅b⋅ℯ    ⋅ℯ
dt  
>>> initial_condition = Eq(f.subs(t,t_ref), z)
>>> initial_condition
f(t_ref) = z
>>> print("=== using integrate + solve ===")
=== using integrate + solve ===
>>> general_solution = de.rhs.integrate(t) + C1
>>> Eq(f, general_solution)
               -a⋅c  a⋅t
f(t) = C₁ - b⋅ℯ    ⋅ℯ
>>> C1_sol = solve(Eq(general_solution.subs(t, t_ref), z), C1)[0]
>>> Eq(C1, C1_sol)
        -a⋅c + a⋅t_ref
C₁ = b⋅ℯ               + z
>>> solution = general_solution.subs(C1, C1_sol)
>>> Eq(f,simplify(solution))
       ⎛     a⋅t      a⋅t_ref      a⋅c⎞  -a⋅c
f(t) = ⎝- b⋅ℯ    + b⋅ℯ        + z⋅ℯ   ⎠⋅ℯ
>>> print("=== using integrate + solve ===")  
=== using integrate + solve ===
>>> dsolve(de, f, ics={initial_condition.lhs: initial_condition.rhs})  # infinite computation
```
Thanks,

-- 
Nicolas

