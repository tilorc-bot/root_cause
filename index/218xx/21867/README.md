# 21867: Linear system of first order ODEs with more than 2 equations cannot be solved (hangs)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21867](https://github.com/sympy/sympy/issues/21867) |
| **State** | open |
| **Labels** | `Performance`, `domainmatrix`, `matrices`, `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2021-08-13 |
| **Updated** | 2021-08-13 |

## Body

I am trying to solve some linear systems of first order ODEs arising from compartmental systems in pharmacokinetics. Systems with 1 and 2 equations can be solved with sympy, but trying a 3 equation system hangs sympy seemingly forever (I left it running for more than a day without termination).
## Two equation system that works

This example arises from what is called a two compartment model with Bolus dose in pharmacokinetics. It works fine and gives a result very quickly. The resulting equations are biexponential and a bit messy, as expected.

```python
import sympy

t = sympy.Symbol('t', real=True, nonnegative=True)
k_12 = sympy.Symbol('k_12', real=True, positive=True)
k_21 = sympy.Symbol('k_21', real=True, positive=True)
k_e = sympy.Symbol('k_e', real=True, positive=True)
D = sympy.Symbol('D', real=True, positive=True)
A_central = sympy.Function('A_central', real=True, nonnegative=True)
A_peripheral = sympy.Function('A_peripheral', real=True, nonnegative=True)

eq1 = sympy.Eq(sympy.Derivative(A_central(t), t), A_peripheral(t)*k_21 - A_central(t)*(k_e + k_12))
eq2 = sympy.Eq(sympy.Derivative(A_peripheral(t), t), A_central(t)*k_12 - A_peripheral(t)*k_21)

sol = sympy.dsolve([eq1, eq2], ics={A_central(0): D, A_peripheral(0): 0})
```

## Three equation system that hangs

In pharmacokinetic terms this is a two compartment model with first order absorption. This doesn't terminate (at least not within reasonable time).

```python
import sympy

t = sympy.Symbol('t', real=True, nonnegative=True)
k_12 = sympy.Symbol('k_12', real=True, positive=True)
k_21 = sympy.Symbol('k_21', real=True, positive=True)
k_e = sympy.Symbol('k_e', real=True, positive=True)
ka = sympy.Symbol('ka', real=True, nonnegative=True)
D = sympy.Symbol('D', real=True, positive=True)
A_central = sympy.Function('A_central', real=True, nonnegative=True)
A_peripheral = sympy.Function('A_peripheral', real=True, nonnegative=True)
A_depot = sympy.Function('A_depot', real=True, nonnegative=True)

eq1 = sympy.Eq(sympy.Derivative(A_central(t), t), A_depot(t)*ka + A_peripheral(t)*k_21 - A_central(t)*(k_e + k_12))
eq2 = sympy.Eq(sympy.Derivative(A_peripheral(t), t), A_central(t)*k_12 - A_peripheral(t)*k_21)
eq3 = sympy.Eq(sympy.Derivative(A_depot(t), t), -A_central(t)*ka)

sol = sympy.dsolve([eq1, eq2, eq3], ics={A_depot(0): D, A_central(0): 0, A_peripheral(0): 0})
```
