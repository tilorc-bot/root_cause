# 13175: Vector module: Spherical and cylindrical transformations should have cartesian parent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13175](https://github.com/sympy/sympy/issues/13175) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2017-08-22 |
| **Updated** | 2019-02-28 |

## Body

When passing `transformation=spherical` or `transformation=cylindrical` to the coordinate system constructor, make sure that the parent's Lamé coefficients are all 1.
