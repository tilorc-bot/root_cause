# 16046: integrate(exp(exp(I*x)), [x, 0, 2*pi]) incorrectly 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16046](https://github.com/sympy/sympy/issues/16046) |
| **State** | open |
| **Labels** | `integrals.definite` |
| **Opened** | 2019-02-22 |
| **Updated** | 2020-03-06 |

## Body

```
>>> from sympy import *
>>> x = Symbol('x')
>>> integrate(exp(exp(I*x)), [x, 0, 2*pi])
0
```

The answer should be `2*pi`.
