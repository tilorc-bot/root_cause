# 4220: Add Azimut (North-Orientation) to sympy.geometry.Polygon

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4220](https://github.com/sympy/sympy/issues/4220) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2008-09-24 |
| **Updated** | 2021-04-25 |

## Body

bc.. Hi, nice program so far ^^

I would like to see (like 'angles', but oriented to North) azimuths for
polygons. It is possible to use the Polygon.angles function but with this
line instead: 

ang = Line.angle_between(Line(b, Point(1000000000,b[1])), Line(b, c))

this creates a 'virtual' line to north (thats just a workaround) and
calculates the angle between north and Point c.

But there is one problem: It should count the angle value clockwise, but it
doesn't.

Thanks, Christian Karrié

p. Original issue for "#4220":https://github.com/sympy/sympy/issues/4220: "http://code.google.com/p/sympy/issues/detail?id=1121":http://code.google.com/p/sympy/issues/detail?id=1121

p. Original author: "https://code.google.com/u/101011243865962552651/":https://code.google.com/u/101011243865962552651/

