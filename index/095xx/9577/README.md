# 9577: Union(S.UniversalSet - Interval(1, 2), Interval(3, 4)) not simplified

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9577](https://github.com/sympy/sympy/issues/9577) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2015-06-26 |
| **Updated** | 2016-08-24 |

## Body

```
>>> Union(S.UniversalSet - Interval(1, 2), Interval(3, 4)) == Complement(S.UniversalSet, Interval(1, 2))
False
```

I guess these should be equal

