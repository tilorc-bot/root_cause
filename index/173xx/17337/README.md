# 17337: Wrong intersection when ImageSet contains Symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17337](https://github.com/sympy/sympy/issues/17337) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-08-04 |
| **Updated** | 2019-08-04 |

## Body

Something's wrong with intersections between `ImageSet` and `Interval`. Here's a reduced minimal example:
```
In [47]: ImageSet(Lambda(n, n + x), S.Integers).intersect(Interval(5,10))
Out[47]: {0} ∩ {n + x | n ∊ [5, 10]}
```
Expected: unevaluated `Intersection`.
