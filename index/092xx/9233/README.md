# 9233: Issue with replace

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9233](https://github.com/sympy/sympy/issues/9233) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2015-04-02 |
| **Updated** | 2019-03-22 |

## Body

```
>>> a = sympy.Wild('a')
>>> (tan(x)^2 + 2*tan(x)*cot(x) + cot(x)^2).replace(tan(a)*cot(a), 1)
```

Above code doesn't do replacement.

