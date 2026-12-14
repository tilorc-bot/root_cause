# 21030: SymPy can't solve definite integrals of types exp(cos(x)) * cos(sin(x))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21030](https://github.com/sympy/sympy/issues/21030) |
| **State** | open |
| **Labels** | `integrals.definite` |
| **Opened** | 2021-03-03 |
| **Updated** | 2021-03-03 |

## Body

I have encountered these integral that can't be solved from sympy, and neither from Mathematica. (So it can technically be more difficult to fix generally than it looks like)
https://math.stackexchange.com/questions/358548/integrate-int-02-pi-e-cos-theta-cos-sin-theta-d-theta

```
from sympy import *

x = Symbol('x')

# Should be Pi
Integral(exp(cos(x)) * cos(sin(x)), (x, 0, pi)).doit()

# Should be 2Pi
Integral(exp(cos(x)) * cos(sin(x)), (x, 0, 2*pi)).doit()
```
