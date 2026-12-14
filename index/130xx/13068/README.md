# 13068: Point class in vector module express coordinates only in rectangular coordinate system

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13068](https://github.com/sympy/sympy/issues/13068) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2017-07-31 |
| **Updated** | 2019-03-05 |

## Body

`Point` class in  `vector` module has method `express_coordinates` which return coordinates only for rectangular coordinate system. 
When adding another types coordinate systems to `Coordsys3D` will be finished, `express_coordinates` should be also updated to also handle this feature.
