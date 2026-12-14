# 20117: The calculation can not get the correct answer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20117](https://github.com/sympy/sympy/issues/20117) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-09-20 |
| **Updated** | 2020-09-30 |

## Body

The calculation can not get the correct answer
`from __future__ import division
>>> from sympy import *
>>>from sympy import sqrt
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)`
>>>d = Integral(sqrt(1-cos(2*x)))
>>>d
>>>d.doit()`
