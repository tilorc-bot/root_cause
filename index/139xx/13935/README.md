# 13935: Intersection of a line segment with the interior of a polygon

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13935](https://github.com/sympy/sympy/issues/13935) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2018-01-15 |
| **Updated** | 2023-01-18 |

## Body

I understand that the Polygon class treats polygons mostly like curves rather than 2D shapes. Still, there are some methods (like `encloses` and `area`) which pertain to the region enclosed by the polygon. 

In this direction someone asked about finding the [Intersection between Segment and Interior of Polygon in SymPy](https://stackoverflow.com/q/48271539#48272108) on Stack Overflow. They wanted specifically the length, but I imagine one may also want to geometric object, union of line segments.  

Should there be something like `Polygon.fill().intersect(Segment)` method, returning the intersection set? (I am not sure about the API here, do we want a FilledPolygon class object returned by `Polygon.fill()` method?) My answer on SO has a sketch of a possible approach to this.  
