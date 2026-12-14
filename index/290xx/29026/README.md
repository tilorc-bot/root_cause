# 29026: nonlinsolve returns wrong solutions for equations with floor()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29026](https://github.com/sympy/sympy/issues/29026) |
| **State** | open |
| **Labels** | `solvers.nonlinsolve` |
| **Opened** | 2026-01-27 |
| **Updated** | 2026-02-17 |

## Body

```python
from sympy import  *
x, y = symbols('x y')
result = nonlinsolve([floor(x) - 5, y - x - 1], [x, y])
print(result)  # Returns: {(y - 1, y)} 
```
Tested-On:- `1.14.0`
