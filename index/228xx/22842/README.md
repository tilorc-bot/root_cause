# 22842: Doesn't integrate to find arc length.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22842](https://github.com/sympy/sympy/issues/22842) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2022-01-12 |
| **Updated** | 2022-01-12 |

## Body

I want to automatically compute the arc length of curves. I give an example below.

```python
import sympy
from sympy.vector import CoordSys3D

N = CoordSys3D('N')

t, T = sympy.var('t, T')

r = t**2*N.i + t**2*N.j + t**3*N.k

integrand = sympy.sqrt(sympy.diff(r).dot(sympy.diff(r)))

arclength =  sympy.integrate(integrand, (t, 0, T))
```

I find that `arclength` simply contains `Integral(sqrt(9*t**4 + 8*t**2), (t, 0, T))` instead of evaluating the integral, but I confirmed with Wolfram Alpha that there exists a closed form solution. Why doesn't `integrate` play nice with square roots of elementary functions and can this be fixed?
