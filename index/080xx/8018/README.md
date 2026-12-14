# 8018: Pow.is_bounded

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8018](https://github.com/sympy/sympy/issues/8018) |
| **State** | open |
| **Labels** | `Enhancement`, `assumptions` |
| **Opened** | 2014-09-11 |
| **Updated** | 2014-09-21 |

## Body

```
(Dummy(bounded=False,complex=1)**2).is_bounded # should be False for nonzero exponent
```

