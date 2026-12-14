# 19997: Solveset returns wrong result for trigonometric inequality

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19997](https://github.com/sympy/sympy/issues/19997) |
| **State** | open |
| **Labels** | `Wrong Result`, `solvers.solveset` |
| **Opened** | 2020-08-24 |
| **Updated** | 2020-08-26 |

## Body

```
from sympy import *

x = Symbol('x')
solveset(sin(x) < cos(x), x, S.Reals)
```
returns a non-periodic solution `Union(Interval.Ropen(0, pi/4), Interval.Lopen(5*pi/4, 2*pi))`
