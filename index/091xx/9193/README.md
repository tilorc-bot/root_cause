# 9193: ask can't handle assumptions like Q.positive(x - 1)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9193](https://github.com/sympy/sympy/issues/9193) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2015-03-23 |
| **Updated** | 2025-03-03 |

## Body

IIRC this used to work.

```
In [1]: from sympy import *

In [2]: from sympy.abc import x, y

In [3]: ask(Q.positive(x), Q.positive(x - 1))
```

