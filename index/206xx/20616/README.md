# 20616: Printed expression is not invariant under evaluation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20616](https://github.com/sympy/sympy/issues/20616) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2020-12-16 |
| **Updated** | 2020-12-30 |

## Body

```r
from sympy import *

x = Symbol('x')
l = Symbol('lambda')

expr = -l/(x - 1)
after = expr.subs(l, x - sqrt(2)*(x - 1) + 1)
eval(str(after), {'x': x, 'sqrt': sqrt}) == after
```
The original expression gets printed with `-(x - sqrt(2)*(x - 1) + 1)/(x - 1)`, but if you doubly execute the string, the minus sign gets into the numerator and it becomes `(-x + sqrt(2)*(x - 1) - 1)/(x - 1)`
