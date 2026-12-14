# 23138: Regression in sympy 1.9 (inversion of polar and spherical coordinates)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23138](https://github.com/sympy/sympy/issues/23138) |
| **State** | open |
| **Labels** | `Performance`, `solvers.nonlinsolve`, `solvers.solve` |
| **Opened** | 2022-02-21 |
| **Updated** | 2022-02-21 |

## Body

Before version 1.9, inverting the equations defining the polar or spherical coordinates gives the correct and simple result for the radius and almost correct results for the angles. In sympy 1.9, the polar coordinates are inverted correctly by `solve` including the angle, however, the form of the radius is very strange. In addition, the `solve` method is never ending on the spherical coordinates.

This behavior was induced by the commit fb00b3f998d7c807c6678a8a76107cb637982552.

Consider the code

```python
import sympy as sp
print(sp.__version__)

x, y, z, t, p = sp.symbols(r"x y z \theta \varphi", real=True)
r = sp.symbols("r", real=True, positive=True)

eq1 = [r*sp.cos(p) - x,r*sp.sin(p) - y]
sol1 = sp.solve(eq1, (r,p))
#sol1 = sp.nonlinsolve(eq1, (r,p))
print(sol1)

eq2 = [r*sp.cos(p)*sp.sin(t) - x, r*sp.sin(p)*sp.sin(t) - y, r*sp.cos(t) - z]
sol2 = sp.solve(eq2, (r,t,p))
#sol2 = sp.nonlinsolve(eq2, (r,t,p))
print(sol2)
```

When on on ec0766f2e3675d302df9990fc50106343b12a39e, this code displays
```python
1.9.dev
[(sqrt(x**2 + y**2), asin(y/sqrt(x**2 + y**2)))]
[(sqrt(x**2 + y**2 + z**2), acos(z/sqrt(x**2 + y**2 + z**2)), asin(y/sqrt(x**2 + y**2)))]
```
which is good for the radius, and not full correct (depending on the quadrants) for the angles.

When on fb00b3f998d7c807c6678a8a76107cb637982552, the code neve ends for the spherical case, and displays
```python
1.9.dev
[((-x**2 + x*sqrt(x**2 + y**2) - y**2)/(x - sqrt(x**2 + y**2)), -2*atan((x - sqrt(x**2 + y**2))/y)), (-(x**2 + x*sqrt(x**2 + y**2) + y**2)/(x + sqrt(x**2 + y**2)), -2*atan((x + sqrt(x**2 + y**2))/y))]
```
which is fully correct (including the angle), but not simple for the radius...

As a remark, the `nonlinsolve` gives useless result in these cases.
I known solving such equations algorithmically for the angles is very tricky... However, it would be good if at least the radius is solved correctly with the simplest expression.
