# 21109: is_subset returns None

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21109](https://github.com/sympy/sympy/issues/21109) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2021-03-17 |
| **Updated** | 2021-03-27 |

## Body

```
>>> a = Interval.open(-oo, oo)
>>> b = Union(Interval.open(-oo, 2),Interval.open(3,oo))
>>> print(a.is_subset(b))
None
```
