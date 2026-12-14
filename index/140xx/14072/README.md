# 14072: limit(1 - lowergamma(n + 1, n)/factorial(n), n, oo) is incorrect

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14072](https://github.com/sympy/sympy/issues/14072) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2018-02-03 |
| **Updated** | 2021-11-15 |

## Body

```
>>> from sympy import *
>>> n = Symbol('n')
>>> limit(1 - lowergamma(n + 1, n)/factorial(n), n, oo)
1
```

The answer should be `1/2`.
