# 21202: laplace_transform(cosh(2*x), x, s) raises RecursionError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21202](https://github.com/sympy/sympy/issues/21202) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `simplify` |
| **Opened** | 2021-03-30 |
| **Updated** | 2022-12-06 |

## Body

```
>>> from sympy import *
>>> from sympy.abc import x,y,z,s
>>> laplace_transform(cosh(x), x, s)
(s/(s**2 - 1), 1, True)

>>> laplace_transform(cosh(2*x), x, s)
RecursionError: maximum recursion depth exceeded while calling a Python object
```
