# 7993: is_zero: integer minus non-zero non-integer should be false

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7993](https://github.com/sympy/sympy/issues/7993) |
| **State** | open |
| **Labels** | `Enhancement`, `assumptions` |
| **Opened** | 2014-09-06 |
| **Updated** | 2014-12-20 |

## Body

```
x = Dummy(integer=True)
y = Dummy(integer=False, real=True, zero=False)
(x-y).is_zero     # gives None, but should be False
```

