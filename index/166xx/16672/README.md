# 16672: Missing float points in printed equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16672](https://github.com/sympy/sympy/issues/16672) |
| **State** | open |
| **Labels** | `core`, `core.evalf`, `gotcha` |
| **Opened** | 2019-04-17 |
| **Updated** | 2019-04-18 |

## Body

Hi,
we just used sympy for the first time and stumbled accross a very annoying bug. When printing a sympy equation, it does not put a dot behind numbers when it is important. Below is an example code:

```
from sympy import *
x = symbols('x')
d = diff(1.0/sqrt(x))
print('function: ' + str(d))
r = d.subs(x, 2.0)
print('result (sympy), x=2.0: ' + str(r))
print('result (py),    x=2.0: ' + str(-0.5/2.0**(3/2)))
```

When putting the printed equation back in python it will calculate 3/2 to 0 as it is an integer expression. Sympy should add (at least in this case) a dot behind the 3.
I know this is only a problem with python2, which is running out of support (or already is?) but some people might still want to use it.
