# 12366: (all) GeometryEntity should return equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12366](https://github.com/sympy/sympy/issues/12366) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2017-03-20 |
| **Updated** | 2019-03-11 |

## Body

For `Point(x1, y1)`, the equation could be `(x - x1)*(y - y1)` and for objects like `Segment`, a `Piecewise` could be returned. I'm not sure what could be returned for the undefined region, however. Maybe `I`?
