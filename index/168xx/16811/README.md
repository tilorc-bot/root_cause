# 16811: Assumptions don't work with Ray2D from Geometry Module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16811](https://github.com/sympy/sympy/issues/16811) |
| **State** | open |
| **Labels** | `assumptions`, `geometry` |
| **Opened** | 2019-05-11 |
| **Updated** | 2019-07-23 |

## Body

Sympy 1.4 here,
I'm not sure about the relevance of the issue but if I'm wrong feel free to remove this entry. This issue is probably related to the new assumptions system with which I am unfamiliar.

```python
from sympy.geometry import Ray2D, Line2D, Point2D
from sympy import Symbol, rad

x = Symbol('x', positive=True)

l1 = Line2D(Point2D(0,0),Point2D(x,0))
r1 = Ray2D(
    Point2D(0,x),
    Point2D(0,x)+Point2D(0,-1)
)
r1.intersection(l1)
# [Point2D(0, 0)]
```

However the following code doesn't work:
```python
from sympy.geometry import Ray2D, Line2D, Point2D
from sympy import Symbol, rad

from sympy.assumptions import assuming, Q, ask

x = Symbol('x')

with assuming(Q.positive(x)):
    print(ask(Q.positive(x)))
    # show «True»
    l1 = Line2D(Point2D(0,0),Point2D(x,0))
    r1 = Ray2D(
        Point2D(0,x),
        Point2D(0,x)+Point2D(0,-1)
    )
    r1.intersection(l1)
    # cannot determine truth value of Relational

```

