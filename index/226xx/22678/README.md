# 22678: should a method of "drawing" be added as a means of geometric instantiation?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22678](https://github.com/sympy/sympy/issues/22678) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2021-12-15 |
| **Updated** | 2022-01-03 |

## Body

Something like this might be useful when the lengths and angles are know, but not the coordinates:
```python
def draw():
    """create a list of pointswith move and rotate descriptions.
    Motion is indicated by prefacing input with "_"; if there
    is not prefix then the input is interpreted as a ccw angle of
    rotation.

    Examples
    ========

    >>> pts=draw(); pts()
    <'_a' = move a; 'a' = rotate a> _1
    <'_a' = move a; 'a' = rotate a> a
    <'_a' = move a; 'a' = rotate a> _1
    <'_a' = move a; 'a' = rotate a> a
    <'_a' = move a; 'a' = rotate a> _x
    <'_a' = move a; 'a' = rotate a>
    [Point2D(0, 0), Point2D(1, 0), Point2D(cos(a) + 1, sin(a)),
    Point2D(x*cos(2*a) + cos(a) + 1, x*sin(2*a) + sin(a))]
    """
    pts = [(0,0)]
    o = 0  # initial orientation; ccw is positive angle
    while 1:
        dat = input("<'_a' = move a; 'a' = rotate a> ")
        if not dat:
            return list(map(Point, pts))
        if dat.startswith('_'):
            a = S(dat[1:])
            x, y = pts[-1]
            pts.append((x + a*cos(o), y + a*sin(o)))
        else:
            o += S(dat)
```
