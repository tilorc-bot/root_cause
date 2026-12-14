# 23380: Wrong Answer in the sympy.dsolve for ode

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23380](https://github.com/sympy/sympy/issues/23380) |
| **State** | open |
| **Labels** | `Wrong Result`, `solvers.dsolve` |
| **Opened** | 2022-04-18 |
| **Updated** | 2022-04-21 |

## Body

The solver for the ode B'  - a(t)B(t) + 1 = 0 is wrong. And there should not be any B(t) in the solution.

```python
import sympy as sp
t = sp.Symbol("t")  
a = sp.Function("a")(t)
B = sp.Function("B")(t)

expr = sp.Eq(B.diff(t)-a * B+1,0)
sp.dsolve(expr)

sp.dsolve(expr)
sp.dsolve(expr, hint='1st_linear')

# check the solution
sp.checkodesol(expr, sp.dsolve(expr))
sp.checkodesol(expr, sp.dsolve(expr, hint='1st_linear'))
```
The output is : 

(False, (-B(t)*a(t) + 1)*exp(Integral(a(t), t))*Integral(a(t)*exp(-Integral(a(t), t)), t))

(True, 0)

---
For the sp.dsolve(expr), the default given hint is the 1st_exact, rather than 1st_linear.

As given by Oscar in the [mailing list](https://groups.google.com/g/sympy/c/JFEfn_ECzqs): 

Two possible problems:
1. 1st_exact shouldn't match equation 
2. There's a bug in the1st_exact solver.

Here is the source code for [sympy_dsolve](https://github.com/KangOxford/temp/blob/master/sympy_dsolver.py).
