# 17481: Bound assumptions on symbols?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17481](https://github.com/sympy/sympy/issues/17481) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-08-22 |
| **Updated** | 2019-08-22 |

## Body

I think that it would make sense to add bound assumptions on symbols, similar to what it is in the random symbols (`set`).

Random symbols is one such case there it would be useful. When determining e.g. the density, the resulting symbol has no idea of its limits:

```
from sympy import *
from sympy.stats import Uniform, density
u1 = Uniform('u1', 0, 1)
u2 = Uniform('u2', 0, 1)
x = Symbol('x', real=True)
density(u1+u2)(x)
```
gives (click to zoom in)
![image](https://user-images.githubusercontent.com/8114497/63502840-a9a54b00-c4ce-11e9-9865-6ed9bdb127cb.png)

Especially one can note the `u2 <= 1` part of every condition. Clearly, `u2 <= 1`, it is just that this information is forgotten.

This also illustrates another use case. The integral limits are 0 and 1, so even if this didn't come from an integral, being able to propagate the integral limits to the symbol bounds would help get rid of some useless Piecewise conditions. 

A third use case is `Sum(1/(x - 2), (x, 3, M)).is_finite` where it is currently no way to tell that M is at least 3.
