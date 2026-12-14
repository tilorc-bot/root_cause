# 13616: factorial(n) is not known to be at least n for a nonnegative integer n

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13616](https://github.com/sympy/sympy/issues/13616) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2017-11-17 |
| **Updated** | 2019-02-27 |

## Body

Continuing the line of #9115 and #9150:
```py
>>> n = Symbol('n', integer=True, nonnegative=True)
>>> factorial(n) >= n
factorial(n) >= n
```
