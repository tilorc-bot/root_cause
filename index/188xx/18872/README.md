# 18872: integration does not return

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18872](https://github.com/sympy/sympy/issues/18872) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-03-15 |
| **Updated** | 2020-03-25 |

## Body

```
from sympy import *
x=symbols('x')
integrate(sin(x**2)*exp(sqrt(x)),(x,1,2))
```
locks up on 100% cpu and never returns. (Expected behaviour is to return the unevaluated integral.)

