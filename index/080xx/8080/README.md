# 8080: use of conjugate in abs leads to problems if arg is infinite

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8080](https://github.com/sympy/sympy/issues/8080) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2014-09-23 |
| **Updated** | 2019-03-24 |

## Body

```
>>> abs(1+I)
sqrt(2)
>>> abs(oo+I)
nan
>>> abs(1+I*oo)
nan
```

It seems like both of those nans should be oo.

