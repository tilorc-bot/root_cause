# 6736: sympy.stats depends on old_assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6736](https://github.com/sympy/sympy/issues/6736) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported`, `stats` |
| **Opened** | 2013-02-13 |
| **Updated** | 2021-11-19 |

## Body

```
in sympy/stats/crv_types.py the methods `_check` all enforce conditions on inputs.  E.g. for a normal distribution mu must be real and sigma must be positive.  

These should no longer be checked at creation but perhaps they should still exist passively or even inject themselves during computations.
```

Original issue for #6736: http://code.google.com/p/sympy/issues/detail?id=3637
Original author: https://code.google.com/u/109882876523836932473/

