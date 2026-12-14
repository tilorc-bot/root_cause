# 28659: nonlinsolve raises GeneratorsNeeded

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28659](https://github.com/sympy/sympy/issues/28659) |
| **State** | open |
| **Labels** | `solvers.nonlinsolve` |
| **Opened** | 2025-11-26 |
| **Updated** | 2026-01-05 |

## Body

```
from sympy import Integer, log, nonlinsolve
from sympy.abc import x,y,z,u
nonlinsolve([(-2*y - 4*z + (2*x + y)*(3*u - 2*log(2*x/3 + y/3) - 2 - log(Integer(4)/9)))/(3*(2*x + y)),
 (-y - 2*z + (2*x + y)*(3*u - 2*log(2*x + y) - 1 + 5*log(3)))/(3*(2*x + y)),
 u - 2*log(2*x + y)/3 - 2*log(2)/3 + 4*log(3)/3,
 x + y + z - 1],x,y,z,u)
```
