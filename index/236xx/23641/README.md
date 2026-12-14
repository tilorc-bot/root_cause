# 23641: Simplify log(b + 2*sqrt(c)*sqrt(a + b*x + c*x**2) + 2*c*x).diff(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23641](https://github.com/sympy/sympy/issues/23641) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2022-06-18 |
| **Updated** | 2022-06-18 |

## Body

```py
from sympy import *
a, b, c, x = symbols('a, b, c, x')
log(b + 2*sqrt(c)*sqrt(a + b*x + c*x**2) + 2*c*x).diff(x).simplify()
```
Expected: `sqrt(c)/sqrt(a+b*x+c*x**2)`
Ref: https://github.com/sympy/sympy/pull/23573#issuecomment-1146649788
