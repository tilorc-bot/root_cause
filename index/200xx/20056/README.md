# 20056: Implicit curve plots may better use matplotlib contour

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20056](https://github.com/sympy/sympy/issues/20056) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-09-07 |
| **Updated** | 2022-10-25 |

## Body

I have seen that sympy implicit plots are giving plots with inconsistent line thickness.
Maybe it is a wrong direction to use complicated adaptive sampling schemes to plot curves in the plane, while it can simply use matplotlib's contour feature with manual specification of levels.

```
from sympy import *

x, y = symbols('x y')
plot_implicit(x**3 + x**2 - y**2, (x, -2, 2), (y, -2, 2))
```
![image](https://user-images.githubusercontent.com/34944973/92338084-d2ec4580-f0e8-11ea-9c12-787b5d65d6b0.png)
```
import numpy as np
import matplotlib.pyplot as plt

f = lambdify([x, y], x**3 + x**2 - y**2)
xx = np.linspace(-2, 2, 100)
yy = np.linspace(-2, 2, 100)

xxx, yyy = np.meshgrid(xx, yy)
f(xxx, yyy)
plt.contour(xxx, yyy, f(xxx, yyy), [0.])
```
![image](https://user-images.githubusercontent.com/34944973/92338100-f911e580-f0e8-11ea-929d-951f66bf0944.png)




