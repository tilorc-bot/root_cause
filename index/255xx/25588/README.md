# 25588: `expr.find(tmpl)` has ambiguous behavior with polynomial expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25588](https://github.com/sympy/sympy/issues/25588) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2023-08-24 |
| **Updated** | 2023-10-06 |

## Body

```python
from sympy.abc import x, y
from sympy import S, Wild, symbols


a, b, f = symbols('a b f', cls=Wild, exclude=[x, y])


expr = (1 -3*y - 3*x)/(y + x + 1)


print(expr.find(a*x + b*y))  # {y, -3*x, -3*y, x}, should {-3*y, -3*x - 3*y, y, x, -3*x, x + y} be?

#  but

print(expr.find(a*x + b*y + f))  # {1, -3*y, -3*x - 3*y + 1, y, x, -3*x, x + y + 1, -3, -1}


a, b = symbols('a b', cls=Wild, exclude=[x, y, S.Zero])


print(expr.find(a*x + b*y))  # set() -- empty set, should {x + y, -3*x - 3*y} be ?

#  but

print(expr.find(a*x + b*y + f))  # {-3*x - 3*y + 1, x + y + 1}
```

