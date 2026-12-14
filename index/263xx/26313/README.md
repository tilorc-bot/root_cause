# 26313: Error result for limit of a piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26313](https://github.com/sympy/sympy/issues/26313) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `limits` |
| **Opened** | 2024-03-06 |
| **Updated** | 2024-03-14 |

## Body

Error result for limit of a piecewise:
```python
from sympy import symbols, Piecewise, limit
x = symbols('x')
p = Piecewise((x**2, x <= 2), (5*x - 7, x > 2))
[
  limit(p, x, 2, '+'), #--> 4  *the correct result is 3, not 4
  limit(p, x, 2, '-')  #--> 4
]
```

#limit #piecewise
