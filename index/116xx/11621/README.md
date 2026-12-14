# 11621: Solve system don't show all solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11621](https://github.com/sympy/sympy/issues/11621) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-09-16 |
| **Updated** | 2019-03-13 |

## Body

Hi,

In this simple example:

```
from sympy import *
x,y,z,m = symbols('x y z m')
solve([ (1-m) * x + y + z , x + (1-m) * y + z, x + y + (1-m)*z], dict=True)
```

sympy returns only one solution:

```
{x: 0, y: 0, z: 0}]
```

the other ones (for m=0 and m=3) are note computed.

