# 17835: AttributeError: lambdify(x, x/2, "mpmath")(I)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17835](https://github.com/sympy/sympy/issues/17835) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2019-11-01 |
| **Updated** | 2019-11-01 |

## Body

```
>>> from sympy import *
>>> x = Symbol('x')
>>> lambdify(x, x/2, "mpmath")(I)
Traceback (most recent call last):
  File "test.py", line 35, in <module>
    print(lambdify(x, x/2, "mpmath")(I))
  File "<lambdifygenerated-1>", line 2, in _lambdifygenerated
  File "<string>", line 17, in __mul__
AttributeError: can't set attribute
```

Bisected to commit 952382d9dcd7eb949480f6662e3222176debcdbc.
