# 21643: Bug in dsolve (hypergeometric solver)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21643](https://github.com/sympy/sympy/issues/21643) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2021-06-20 |
| **Updated** | 2021-06-21 |

## Body

```python
>>> from sympy import Function,diff,dsolve,classify_ode
>>> from sympy.abc import x,a,b,c
>>> f=Function('f')
>>> eq = (x*x - x) * f(x).diff(x,2) + ((a + b + 1) * x - c) * f(x).diff(x) + b * a * f(x)
>>> classify_ode(eq)
('2nd_hypergeometric', '2nd_hypergeometric_Integral', '2nd_power_series_regular')

>>> dsolve(eq)
NotImplementedError: The given ODE a*b*f(x) + (-c + x*(a + b + 1))*Derivative(f(x), x) + (x**2 - x)*Derivative(f(x), (x, 2)) 
cannot be solved by the hypergeometric method
```
This was discussed [here](https://github.com/sympy/sympy/pull/21630#discussion_r654800063)
CC @RituRajSingh878 
