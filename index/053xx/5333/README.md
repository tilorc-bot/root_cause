# 5333: Incorrect integration of exp(...) and E**(...) vs N(E)**(...)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5333](https://github.com/sympy/sympy/issues/5333) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2011-03-26 |
| **Updated** | 2015-04-17 |

## Body

```
IDLE 2.6.5      
>>> from sympy import *
>>> x=Symbol('x')
>>> N(integrate(sin(pi*x)*exp(-I*2*pi*x),(x,-.5,.5)))
.0e-148 + .0e+2*I
>>> N(integrate(sin(pi*x)*E**(-I*2*pi*x),(x,-.5,.5)))
.0e-148 + .0e+2*I
>>> N(integrate(sin(pi*x)*N(E)**(-I*2*pi*x),(x,-.5,.5)))
.0e-109 - 0.424413181578388*I

The last answer is correct and agrees with other methods, including Mathematica (run Integrate[sin(pi*x)*exp[-i*2*pi*x],{x,-.5,.5}] through WolframAlpha.com).
```

Original issue for #5333: http://code.google.com/p/sympy/issues/detail?id=2234
Original author: https://code.google.com/u/104313962617534504857/

