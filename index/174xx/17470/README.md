# 17470: Can not create 3D Polygon

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17470](https://github.com/sympy/sympy/issues/17470) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2019-08-21 |
| **Updated** | 2019-09-28 |

## Body

Hello, I am trying to create 3D polygons, using Polygon or RegularPolygon, and both classes do not support 3D points. When 3D points are passed, a "ValueError: Nonzero coordinates cannot be removed" is returned. Example:
```
from sympy import Point, RegularPolygon
poly = RegularPolygon(Point(1, 1, 0), 1, 4)
print(poly)
# Works
```
```
from sympy import Point, RegularPolygon
poly = RegularPolygon(Point(1, 1, 1), 1, 4)
print(poly)
# Does not work
```
