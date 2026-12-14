# 18126: Why raising exception is so strange?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18126](https://github.com/sympy/sympy/issues/18126) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-12-25 |
| **Updated** | 2019-12-27 |

## Body

https://github.com/sympy/sympy/blob/270cf6880b441599bda9706e3c8caf696ef20302/sympy/matrices/matrices.py#L5260
This code looks like a workaround, isn't it?
