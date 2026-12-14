# 26070: solving system of equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26070](https://github.com/sympy/sympy/issues/26070) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-01-13 |
| **Updated** | 2024-01-16 |

## Body

Hi,

I have these equations:
```
x**2 + y**2 + 2*x*y*sin(a) ==  5**2

y**2 + 2*x**2 - 2*x*y*cos(a) + 2*x*y*sin(a) == 5**2

4*x**2 + y**2 - 4*x*y*cos(a)  ==  5**2
```
These can be easily solved by hand 

x = sqrt(10), y =sqrt(5), a = pi/4

But sympy just runs forever

These are the codes

```
from sympy import *

x, y, a = symbols('x, y, a', real=True)

eq1 = x**2 + y**2 + 2*x*y*sin(a) - 5**2

eq2 = y**2 + 2*x**2 - 2*x*y*cos(a) + 2*x*y*sin(a) - 5**2

eq3 = 4*x**2 + y**2 - 4*x*y*cos(a) - 5**2

solve([eq1, eq2, eq3], x, y, a, dict = True)

```

sympy 1.12, python3.10.9. OS is Ubuntu 22.04, also tried sympy 1.13-dev, python3.10.12


