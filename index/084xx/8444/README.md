# 8444: order of Expr args should not influence result of Relational

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8444](https://github.com/sympy/sympy/issues/8444) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2014-11-13 |
| **Updated** | 2026-03-30 |

## Body

While it cannot be helped that 1 < x turns into x > 1, perhaps something should be done about the following where the comparison of two Exprs evaluates in one direction but not the other.

``` python
>>> from sympy import *
>>> r = var('r',real=1)
>>> r<=oo
r <= oo
>>> oo>=r
True

similarly

>>> r>=-oo
r >= -oo
>>> -oo<=r
True
```

