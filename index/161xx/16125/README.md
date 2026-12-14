# 16125: Cannot solve system of ODEs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16125](https://github.com/sympy/sympy/issues/16125) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2019-03-01 |
| **Updated** | 2020-06-21 |

## Body

I am trying to solve this system of ODEs

```
from sympy import *
RC, t, C, Vs, L, R1, V0, I0 = symbols("RC t C Vs L R1 V0 I0")
V= Function("V")
I = Function("I")
system = [Eq(V(t).diff(t), -1/RC*V(t) + I(t)/C), Eq(I(t).diff(t), -R1/L*I(t) - 1/L*V(t) + Vs/L)]
ics = {V(0): V0, I(0): I0}
dsolve(system, [V(t), I(t)], ics=ics)

But I get the following error:
`NotImplementedError: Couldn't solve for initial conditions`



```

