# 7164: integrate(integrate(x/(x**2 + y**2), (y, -oo, oo)), (x, a, b)) maximum recursion depth exceeded

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7164](https://github.com/sympy/sympy/issues/7164) |
| **State** | open |
| **Labels** | `imported`, `integrals` |
| **Opened** | 2013-10-21 |
| **Updated** | 2019-04-15 |

## Body

```
from sympy import *
a, b = symbols('a b', real=True, positive=True)
x, y = symbols('x y')
integrate(integrate(x/(x**2 + y**2), (y, -oo, oo)), (x, a, b))

raises "RuntimeError: maximum recursion depth exceeded while calling a Python object"
```

Original issue for #7164: http://code.google.com/p/sympy/issues/detail?id=4065
Original author: https://code.google.com/u/118279007905392951376/
### update

---

comments of a separate issue [below](https://github.com/sympy/sympy/issues/7164#issuecomment-37008946) were moved to #8614

