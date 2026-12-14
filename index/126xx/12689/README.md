# 12689: solve hangs with expression with floating point coefficients / sympy 1.0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12689](https://github.com/sympy/sympy/issues/12689) |
| **State** | open |
| **Labels** | `floats`, `solvers.solve` |
| **Opened** | 2017-05-29 |
| **Updated** | 2019-03-07 |

## Body

I ran into a problem where solve() was hanging when asked to solve an equation with floating point coefficients:

```
from sympy import *
import numpy as np
init_printing(use_latex='mathjax')
from IPython.display import display

t = Symbol('t')
I1 = Function('I1')(t)
V2 = Function('V2')(t)

expr = Eq(I1, exp(-38.6100386100386*V2 + 77.2200772200772*sin(100*pi*t)) - 1)
display(expr)
print("Calling solve ...")

solve(expr,  I1)

```
When I hit control-C, I get a long stack trace ending in densebasic.py, for example:
```
/Users/kcurtis/anaconda/lib/python3.5/site-packages/sympy/polys/densebasic.py in dup_from_dict(f, K)
    946 
    947         for k in range(n, -1, -1):
--> 948             h.append(f.get((k,), K.zero))
    949 
    950     return dup_strip(h)
```

Solve() works fine if I remove the floating point coefficients:

```
In [12]: expr2 = Eq(I1, exp(V2 + sin(100*pi*t)) - 1)

In [13]: print(solve(expr2, I1))
[exp(V2(t) + sin(100*pi*t)) - 1]
```

