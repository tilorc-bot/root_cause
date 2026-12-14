# 22328: solveset hang with Abs and sqrt

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22328](https://github.com/sympy/sympy/issues/22328) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2021-10-19 |
| **Updated** | 2021-10-20 |

## Body

```py
from sympy import *
x=Symbol('x')
solveset(x*(2 - sqrt(x))**4 - Abs(x + (2 - sqrt(x))**2), domain=S.Reals)
```
