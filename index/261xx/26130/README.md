# 26130: roots = False not being followed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26130](https://github.com/sympy/sympy/issues/26130) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2024-01-27 |
| **Updated** | 2024-01-31 |

## Body

```
from sympy import *
import sympy
from sympy.abc import k, m, n, x
print(roots(-64*x**7 + 112*x**5 - 56*x**3 + 7*x, trig = False))
```
Running this code gives a trigonometric expression, even if (trig = False) is called

Code output snippet:
```
{-sqrt(6)*(-56*sqrt(7)*cos(atan(3*sqrt(3))/3)**3 - 56*sqrt(7)*cos(atan(3*sqrt(3))/3)**3*cos(2*atan(3*sqrt(3))/3) - 56*sqrt(7)*sin(atan(3*sqrt(3))/3)*sin(2*atan(3*sqrt(3))/3)*cos(atan(3*sqrt(3))/3)**2 - 56*sqrt(7)*sin(atan(3*sqrt(3))/3)**2*cos(atan(3*sqrt(3))/3) - 56*sqrt(7)*sin(atan(3*sqrt(3))/3)**2*cos(atan(3*sqrt(3))/3)*cos(2*atan(3*sqrt(3))/3) - 56*sqrt(7)*sin(atan(3*sqrt(3))/3)**3*sin(2*atan(3*sqrt(3))/3) + 28*sin(atan(3*sqrt(3))/3)**2*cos(2*atan(3*sqrt(3))/3)**2 + 28*sin(atan(3*sqrt(3))/3)**2*sin(2*atan(3*sqrt(3))/3)**2 + 28*sin(atan(3*sqrt(3))/3)**2 + 56*sin(atan(3*sqrt(3))/3)**2*cos(2*atan(3*sqrt(3))/3) +...
```
