# 26227: sympify of equation string will only give True or False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26227](https://github.com/sympy/sympy/issues/26227) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-02-13 |
| **Updated** | 2024-02-27 |

## Body

Sympification of a string giving an equation always results in `True` or `False` whereas inequalities will be sympified as inequalities.

```python

import sympy

sympy.sympify("x>y")
>>> x > y

sympy.sympify("x == y")
>>> False
```

I would expect the equality to become `Eq(x, y)`


