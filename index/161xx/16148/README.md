# 16148: draw method for geometry module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16148](https://github.com/sympy/sympy/issues/16148) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2019-03-03 |
| **Updated** | 2019-03-30 |

## Body

The geometry module doesn't contain a draw method (I know it is not the direct purpose of this module). 
Is it possible to implement this method? or at least provide a simple way to plot them using an external library (matplotlib)

**Example**:
``` 
from sympy import Polygon
p1, p2, p3, p4, p5 = [(0, 0), (1, 0), (5, 1), (0, 1), (3, 0)]
poly = Polygon(p1, p2, p3, p4)
poly.draw() # <----------- should draw the figure
```

