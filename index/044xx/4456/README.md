# 4456: enhance Integral.evalf() by an option to use scipy for evaluation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4456](https://github.com/sympy/sympy/issues/4456) |
| **State** | open |
| **Labels** | `Bug`, `core.evalf`, `imported`, `utilities.lambdify` |
| **Opened** | 2009-03-30 |
| **Updated** | 2021-11-19 |

## Body

bc.. In [1]: Integral(exp(-x**2), (x, -oo, oo))
Out[1]: 
∞  
⌠  
⎮     2  
⎮   -x  
⎮  ℯ    dx
⌡  
-∞        

In [2]: Integral(exp(-x**2), (x, -oo, oo)).evalf()
Out[2]: 1.77245385090552

In [3]: Integral(exp(-x**2), (x, -oo, oo)).evalf(method="scipy")
Out[3]: 1.77245385090552

[2] is evaluated by mpmath (that is ok), but [3] should be evaluated by
scipy, currently it is also evaluated by mpmath.

Btw, it should raise an exception now if passed a kw argument that it
doesn't understand. That is an issue 4455 .

p. Original issue for "#4456":https://github.com/sympy/sympy/issues/4456: "http://code.google.com/p/sympy/issues/detail?id=1357":http://code.google.com/p/sympy/issues/detail?id=1357

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

p. Referenced issues: "#4455":https://github.com/sympy/sympy/issues/4455

