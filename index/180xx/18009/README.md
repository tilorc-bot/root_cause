# 18009: Shouldn't a Symbol with zero=True be constant?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18009](https://github.com/sympy/sympy/issues/18009) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-12-05 |
| **Updated** | 2019-12-08 |

## Body

`Symbol('x', zero=True).is_constant()` returns `False`.
But since it is nothing else but zero, isn't it supposed to return `True`?
