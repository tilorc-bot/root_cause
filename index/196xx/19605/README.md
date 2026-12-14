# 19605: Plotting zero surface does not work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19605](https://github.com/sympy/sympy/issues/19605) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-06-20 |
| **Updated** | 2021-02-12 |

## Body

```
from sympy import *
from sympy.plotting import plot3d

x = Symbol('x')
y = Symbol('y')
plot3d(0, (x, -1, 1), (y, -1, 1))
```

It gives an error `ValueError: Argument Z must be 2-dimensional.` that comes from matplotlib
