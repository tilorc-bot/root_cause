# 22611: use signsimp and factor_terms for equation preprocessing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22611](https://github.com/sympy/sympy/issues/22611) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2021-12-06 |
| **Updated** | 2021-12-06 |

## Body

The issue raised on the mailing list is an interesting one in terms of how the system-solving is sensitive to the state of the equations being solved. Perhaps these simplifications should be part of the lower-level routines used to the solve the equations (too). But at least a system should get this help at the outset:
```python
Unk = a1, a2, b1, b2 = symbols('a1 a2 b1 b2')
eq1 = a1 * a2**2 - a2 * a1**3
eq2 = 2*a1*a2*b2 + b2*a2**2 - 3*a2*a1**2*b1 - a1*b2
eq3 = a2**3 - a2**2*a1**2
eq4 = 3*a2**2*b2 - 2*a2*a1**2*b2 - 2*a2**2*b1
Sys = [eq1, eq2, eq3, eq4]
from time import time
t=time()
sol = solve([factor((i)) for i in Sys], Unk)
print(time()-t)

# unmodified 67.40300679206848
# with signsimp(factor_terms(i)) 12.6
# with factor_terms(i) 74
# with factor(i) 12.5
```
