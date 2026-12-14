# 17564: ImageSet has no attribute as_coeff_Mul

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17564](https://github.com/sympy/sympy/issues/17564) |
| **State** | open |
| **Labels** | `sets`, `solvers.solveset` |
| **Opened** | 2019-09-02 |
| **Updated** | 2019-09-03 |

## Body

```
from sympy.abc import a,b
from sympy import *
y = Function('y')(x)
d = y.diff(x)
solution = dsolve(-a + b*y + d) # (a+exp(b*(C1-x)))/b
# find initial solution y(0)=0
initial = solveset(solution.rhs.subs(x, 0), Symbol('C1'))
# it gives me ImageSet, why? how to solve it more simple?
# a+exp(b*(C1-0) = 0 is simply C1=-ln(a)/b

print(solution.rhs.subs(Symbol('C1'), initial))
raises AttributeError: 'ImageSet' object has no attribute 'as_coeff_Mul'
```
