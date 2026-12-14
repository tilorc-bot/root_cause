# 10390: O(1, (n, oo)) is contained in O(sin(n), (n, oo))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10390](https://github.com/sympy/sympy/issues/10390) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2016-01-14 |
| **Updated** | 2022-01-23 |

## Body

```
>>> n = Symbol('n', integer=True, positive=True)
>>> e1 = O(1, (n, oo))
>>> e2 = O(sin(n), (n, oo))
>>> e2 in e1
True         # this is correct
>>> e1 in e2
True         # this should be false
```

