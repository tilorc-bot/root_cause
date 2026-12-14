# 25222: `intersection` isn't correct in the symbolic case

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25222](https://github.com/sympy/sympy/issues/25222) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2023-06-08 |
| **Updated** | 2026-02-21 |

## Body

```python
>>> Plane((x,y,z),normal_vector=(1,1,1)).intersection(Line((x,y,z),(1,-1,0)))
[Point3D(x, y, z)]
>>> Plane((0,0,0),normal_vector=(1,1,1)).intersection(Line((0,0,0),(1,-1,0)))
[Line3D(Point3D(0, 0, 0), Point3D(1, -1, 0))]
```
So the first line should really return `[Line3D(Point3D(x, y, z), Point3D(1, -1, 0))]`.

Logic behind this is discussed [here](https://github.com/sympy/sympy/pull/25220#discussion_r1223525099).
