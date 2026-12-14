# 19351: Geometrical Segment class overwrites child classes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19351](https://github.com/sympy/sympy/issues/19351) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2020-05-17 |
| **Updated** | 2026-11-19 |

## Body

Hi!

I was writing child class with the Segment parent. When I created the chlid class the Segment class was returned instead. 

```
from sympy.geometry import *

class wire(Segment):

    def __str__(self):

        return "(" + str(self.p1.x) + " " + str(self.p1.y) + ") (" + str(self.p2.x) + " " + str(self.p2.y) + ");"

a = []

a.append(wire(Point(0,0),Point(1,1)))
```

Cause of this behavior is Segment __new__ method which does not initiate object in the cls when creating it with two points.

```
def __new__(cls, p1, p2, **kwargs):
...
        if dim == 2:
            return Segment2D(p1, p2, **kwargs)
        elif dim == 3:
            return Segment3D(p1, p2, **kwargs)
        return LinearEntity.__new__(cls, p1, p2, **kwargs) 


```

The solution is to: 

`return Segment2D.__new__(cls,p1, p2, **kwargs) `
