# 29827: `dsolve` misses special solution when applying initial conditions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29827](https://github.com/sympy/sympy/issues/29827) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2026-06-03 |
| **Updated** | 2026-06-15 |

## Body

For example, $y' = \log(y),\ y(1)=1$ has $y=1$ as a solution, but the following code returns `False`.

```python
from sympy import *
x = symbols('x')
y = Function('y')
ode = Eq(Derivative(y(x), x), log(y(x)))
dsolve(ode, func=y(x), ics={y(1): 1}) # except : y = 1
```

There are other examples as well.

```python
ode = Eq(Derivative(y(x), x), y(x)*(1 - y(x)))
dsolve(ode, y(x), ics={y(0): 0}) # expected : y = 0
# ValueError: Couldn't solve for initial conditions
```

```python
ode = Eq(Derivative(y(x), (x, 2)), y(x)*(y(x) - 1))
dsolve(ode, y(x), ics={y(0): 1, Derivative(y(x), x).subs(x, 0): 0}) # expected : y = 1
# actual: the constant solution is not returned
```

This seems to be a problem where constant solutions cannot be returned. However, the following example is not a constant solution.

```python
ode = Eq(Derivative(y(x), x), sqrt(x - y(x))) 
dsolve(ode,func=y(x), ics={y(2): 1}) # expected : y(x) = x - 1
```

In the first example, solving without the `ics` option gives $li(y(x)) = C_1 + x$. It seems that the current solving method tries to determine $C_1$ from this equation using the initial condition.

I don't have a clear idea of how to fix it.
Besides trying various hints, one possible approach would be to search for obvious solutions such as constants. However, I'm not sure whether doing so would be worthwhile, and it would not cover the non-constant case. Alternatively, should the final example perhaps be considered separately?

