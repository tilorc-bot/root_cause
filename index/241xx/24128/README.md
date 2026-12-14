# 24128: Difficult to subs in Diophantine solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24128](https://github.com/sympy/sympy/issues/24128) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2022-10-11 |
| **Updated** | 2022-10-20 |

## Body

```
from sympy import *
x, y = symbols('x,y')
sols, = diophantine(2*x-3*y-5,x)
sols[0].subs(x_0,4)
```
print(sols) is a tuple of `(3*x_0 - 5, 2*x_0 - 5)`, however line 4 leads to NameError. One has to write `sols[0].subs(Symbol('x_0', integer=True),4)` as can be seen from `srepr(sols[0])`. Not exactly an error, but I think it will confuse many users.
