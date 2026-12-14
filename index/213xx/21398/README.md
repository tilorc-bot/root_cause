# 21398: Quaternion.to_axis_angle doesn't respect negative rotations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21398](https://github.com/sympy/sympy/issues/21398) |
| **State** | open |
| **Labels** | `algebras` |
| **Opened** | 2021-04-28 |
| **Updated** | 2021-05-19 |

## Body

Is there any reason to multiply the quaternion by -1 if the first term is negative? It should support negative rotations (and angles) instead and remove the multiplication.
