# 15302: plot_parametric says TypeError: can't convert complex to float

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15302](https://github.com/sympy/sympy/issues/15302) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2018-09-27 |
| **Updated** | 2019-01-31 |

## Body

I want to plot a curve which is actually has a `S` shape
1. draw a circle
2. move the down part of half circle a whole diameter distance

but the code says `TypeError: can't convert complex to float`. Where is the complex number? how to fix it? Thanks

```python
import sympy as sp
from sympy.plotting import *

u = sp.Symbol('u', real=True)
R0 = 2
boundLower = 0
boundUpper = 2 * sp.pi

x_u = sp.Piecewise(
    (R0*sp.cos(u)+R0, sp.And(boundLower <= u, u <= boundUpper/2)),
    (R0*sp.cos(u)+3*R0, sp.And(boundUpper/2 < u, u <= boundUpper)),
)

y_u = sp.Piecewise(
    (R0*sp.sin(u), sp.And(boundLower <= u,  u <= boundUpper/2)),
    (R0*sp.sin(u), sp.And(boundUpper/2 < u, u <= boundUpper)),
)

plot_parametric(x_u, y_u, (u, boundLower, boundUpper))
```

