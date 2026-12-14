# 21888: `TypeError` raised for `evalf` containing summations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21888](https://github.com/sympy/sympy/issues/21888) |
| **State** | open |
| **Labels** | `concrete`, `core.evalf` |
| **Opened** | 2021-08-18 |
| **Updated** | 2022-02-02 |

## Body

```python3
from sympy import *


j = Symbol('j')
expr = 4*Sum(-1, (j, I, 5)) + 3*I*Sum(-1, (j, I, 5))
expr.evalf()
```
raises `TypeError: Invalid comparison of non-real I`
