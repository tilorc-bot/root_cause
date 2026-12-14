# 22774: have a method to calculate the distance between two lines

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22774](https://github.com/sympy/sympy/issues/22774) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2022-01-01 |
| **Updated** | 2022-02-25 |

## Body

It seems like the geometry module should have a method for computing the distance bewteen two lines. This is discussed [here](https://math.stackexchange.com/questions/1993953/closest-points-between-two-lines). The following is a high-level (slow?) method of doing so:
```python
def nearest_points(l1, l2):
    """return the closest distance of separation between l1 and l2
    and the points connecting the lines with that distance of
    separation.

    Examples
    ========

    >> from sympy.geometry.line import nearest_points
    >>> from sympy import Line, Point
    >>> f = nearest_points
    >>> l3 = Line(Point(0, 0, 0), Point(-1, 1, 0))

    There is no separation between collinear lines:

    >>> l3b = Line(Point(0, 0, 0), Point(1, -1, 0))
    >>> f(l3, l3b)
    (0, Point3D(-t, t, 0))

    There is a uniform distance between non-intersecting
    parallel lines:

    >>> lp = Line(Point(1, 0, 0), Point(0, 1, 0))
    >>> f(l3, lp)
    (sqrt(2)/2, [Point3D(-t, t, 0), Point3D(1/2 - t, t + 1/2, 0)])
    >>> l4 = Line(Point(1, 0, 1), Point(1, 1, 1))
    >>> f(l3, l4)
    (1, [Point3D(1, -1, 0), Point3D(1, -1, 1)])
    """
    from sympy.core.symbol import uniquely_named_symbol
    from sympy.solvers.solvers import solve
    u = uniquely_named_symbol('t', (l1, l2))
    same = l1.equals(l2)
    if same:
        return S.Zero, l1.arbitrary_point(u)
    assert same == False  # if we aren't sure, don't continue
    p1 = l1.arbitrary_point(u)
    if l1.is_parallel(l2):
        d = l2.distance(p1)
        p2 = l1.perpendicular_line(p1).intersection(l2)[0]
        return d, [p1, p2]
    p2 = l2.arbitrary_point(u)
    pts = []
    for i in range(2):
        d = l2.distance(p1)
        v = solve(d.diff(u), u)[0]
        pts.append(p1.subs(u, v))
        l2, l1 = l1, l2
        p1, p2 = p2, p1
    return d.subs(u, v), pts
```
Special cases for segments and rays would be needed. This routine does not consider those entities.

Here, too, is a lower-level method to compute the distance separating two skew lines (it doesn't check for parallel or collinear cases):
```python
def separation(l1, l2):
    """return separation of two skew lines

    Examples
    ========

    >>> from sympy import Line
    >>> a, b, c, d = (0, 0, 0), (1, 2, 3), (1, 1, 1), (2, 3, 5)
    >>> separation(Line(a, b), Line(c, d))
    sqrt(5)/5
    >>> a, b, c, d = (-1, 1, 4), (1, 1, -1), (5, -3, -3), (-2, 0, 1)
    >>> separation(Line(a, b), Line(c, d))
    sqrt(110)/55
    """
    from sympy import Matrix
    n = Matrix(l1.direction.unit).cross(Matrix(l2.direction.unit))
    ps = l2.p1 - l1.p1
    return n.dot(ps)/Point(0,0,0).distance(n)
```
