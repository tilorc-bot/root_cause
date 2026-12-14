# 19664: Confusion Reg ODE dsolve usage

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19664](https://github.com/sympy/sympy/issues/19664) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2020-06-28 |
| **Updated** | 2020-06-29 |

## Body

Okay I'm trying to solve this particular set of ODEs and I'm unable to find out where I'm going wrong.

<img src="https://render.githubusercontent.com/render/math?math=\frac{dR}{dt} = R - 0.25 R F">
<img src="https://render.githubusercontent.com/render/math?math=\frac{dF}{dt} = 0.2 R F - 0.6 F">

```python3
import sympy as sp
R = sp.Function('R')
F = sp.Function('F')
t = sp.var('t')
dRdt = R(t).diff(t)
dFdt = F(t).diff(t)
expr1 = sp.Eq(dRdt, R(t) - (0.25 * R(t) * F(t)));expr1

-> Eq(Derivative(R(t), t), -0.25*F(t)*R(t) + R(t))

expr2 = sp.Eq(dFdt, -(0.6 * F(t)) + (0.2 * R(t) * F(t)));expr2

-> Eq(Derivative(F(t), t), 0.2*F(t)*R(t) - 0.6*F(t))

sp.dsolve([expr1, expr2], ics={R(0):10, F(0):6})

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/mosespaul/.../sympy2/sympy/solvers/ode/ode.py", line 611, in dsolve
    sols = solvefunc(match)
  File "/Users/mosespaul/.../sympy2/sympy/solvers/ode/ode.py", line 7322, in sysode_nonlinear_2eq_order1
    sol = _nonlinear_2eq_order1_type3(x, y, t, eq)
  File "/Users/mosespaul/.../sympy2/sympy/solvers/ode/ode.py", line 7448, in _nonlinear_2eq_order1_type3
    for sol2s in sol2r:
TypeError: 'Equality' object is not iterable 
```

