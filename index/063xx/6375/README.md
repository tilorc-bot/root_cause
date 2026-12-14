# 6375: sympify should work on lambda functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6375](https://github.com/sympy/sympy/issues/6375) |
| **State** | open |
| **Labels** | `Enhancement`, `Needs Decision`, `imported`, `parsing` |
| **Opened** | 2012-05-31 |
| **Updated** | 2015-04-17 |

## Body

```
sympify(lambda a:a) should return some callable sympy object. Probably a Lambda.

For some context and why it is useful, check this out https://github.com/sympy/sympy/pull/968
```

Original issue for #6375: http://code.google.com/p/sympy/issues/detail?id=3276
Original author: https://code.google.com/u/100157245271348669141/

