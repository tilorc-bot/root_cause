# 11968: dsolve fails with error in _nonlinear_2eq_order1_type3

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11968](https://github.com/sympy/sympy/issues/11968) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2016-12-22 |
| **Updated** | 2020-03-05 |

## Body

This code, starting from this line:
https://github.com/sympy/sympy/blob/master/sympy/solvers/ode.py#L7891

```python
sol2r = dsolve(Eq(diff(v(u),u), G.subs(v,v(u))/F.subs(v,v(u))))
    for sol2s in sol2r:
        sol1 = solve(Integral(1/F.subs(v, sol2s.rhs), u).doit() - t - C2, u)
    sol = []
    for sols in sol1:
        ...
```

Produces `UnboundLocalError: local variable 'sol1' referenced before assignment` because the `dsolve` call returns an empty list.

Code to reproduce:

```python
from sympy.abc import t, g, k
from sympy import sqrt, Function, Derivative, dsolve

x, y = map(Function, 'xy')
dx = Derivative(x(t), t)
dy = Derivative(y(t), t)
eq1 = dx+k*x(t)/sqrt(x(t)+y(t))
eq2 = dy-g+k*y(t)/sqrt(x(t)+y(t))
s = dsolve((eq1, eq2))
```
