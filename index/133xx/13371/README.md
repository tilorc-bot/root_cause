# 13371: Allow partial numerical evaluation of expressions containing a definite integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13371](https://github.com/sympy/sympy/issues/13371) |
| **State** | open |
| **Labels** | `core.evalf`, `integrals` |
| **Opened** | 2017-09-30 |
| **Updated** | 2019-02-28 |

## Body

It would be nice, if numerical evaluation (`N`, `evalf`, …) would detect if an integral does not depend on any unknown variables and numerically evaluate it in that case. For example:

``` Python

from sympy.abc import x, y
from sympy import sin, integrate, N

integral = integrate(sin(sin(x)),(x,0,1))

N(integral)
# 0.430606103120691

N(y+integral)
# y + Integral(sin(sin(x)), (x, 0, 1))
```

It would be nice if the last call yielded `y + 0.430606103120691`.

This would for example make the task discussed [here](https://stackoverflow.com/q/46499261/2127008) considerably easier.
