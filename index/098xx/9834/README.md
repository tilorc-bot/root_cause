# 9834: Question about solver

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9834](https://github.com/sympy/sympy/issues/9834) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2015-08-16 |
| **Updated** | 2019-03-21 |

## Body

Here is an example that finds the center of a circle given 3 points of it:

``` python
#!/usr/bin/python

from sympy import *

x1, y1 = symbols('x1, y1')
x2, y2 = symbols('x2, y2')
x3, y3 = symbols('x3, y3')
xc, yc = symbols('xc, yc')
r = symbols('r')

eq1 = Eq(sqrt((xc-x1)**2 + (yc-y1)**2), r)
eq2 = Eq(sqrt((xc-x2)**2 + (yc-y2)**2), r)
eq3 = Eq(sqrt((xc-x3)**2 + (yc-y3)**2), r)
s = (eq1, eq2, eq3)

print(solve(s, xc, yc, r))
# []
```

However, this version quite similar works:

``` python
#!/usr/bin/python

from sympy import *

x1, y1 = symbols('x1, y1')
x2, y2 = symbols('x2, y2')
x3, y3 = symbols('x3, y3')
xc, yc = symbols('xc, yc')

eq1 = Eq((xc-x2)**2 + (yc-y2)**2, (xc-x1)**2 + (yc-y1)**2)
eq2 = Eq((xc-x3)**2 + (yc-y3)**2, (xc-x1)**2 + (yc-y1)**2)
s = (eq1, eq2)

print(solve(s, xc, yc))
# {xc: (-(y1 - y2)*(x1**2 - x3**2 + y1**2 - y3**2) + (y1 - y3)*(x1**2 - x2**2 + y1**2 - y2**2))/(2*((x1 - x2)*(y1 - y3) - (x1 - x3)*(y1 - y2))), yc: ((x1 - x2)*(x1**2 - x3**2 + y1**2 - y3**2) - (x1 - x3)*(x1**2 - x2**2 + y1**2 - y2**2))/(2*((x1 - x2)*(y1 - y3) - (x1 - x3)*(y1 - y2)))
```

Why?

