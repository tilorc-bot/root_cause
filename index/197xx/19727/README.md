# 19727: diff does not work with Eq

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19727](https://github.com/sympy/sympy/issues/19727) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-07-08 |
| **Updated** | 2020-07-12 |

## Body

On sympy master:
```python
>>> from sympy import *
>>> from sympy.abc import x, y
>>> eq = Eq(x**2 + y**2 - 4, 0)
>>> diff(eq, x)
Derivative(Eq(x**2 + y**2 - 4, 0), x)
>>> diff(eq, x).doit()
Derivative(Eq(x**2 + y**2 - 4, 0), x)
```

Is this the expected behavior? I think it will be better if diff should differentiate both LHS and RHS and returns an Eq.
