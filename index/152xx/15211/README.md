# 15211: Plotting of triangles and points has not been implemented in Sympy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15211](https://github.com/sympy/sympy/issues/15211) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2018-09-10 |
| **Updated** | 2019-01-31 |

## Body

Hello everyone,
While having discussion with @jksuom on Gitter we came to one observation that plotting of triangles and points has not been implemented in Sympy. On investigating the codebase we came to notice that most objects to be plotted are the sub-classes of `BaseSeries`.In order to fix this issue we need to write method that would create objects for `List2Dseries` which will be used for base geometric classes like segment,triangles and polygon as advised by @jksuom .Please let me know if I am missing anything on interpreting the issue and approach to fix it.
