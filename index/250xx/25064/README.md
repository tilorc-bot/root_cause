# 25064: series returns terms in wrong order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25064](https://github.com/sympy/sympy/issues/25064) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2023-04-17 |
| **Updated** | 2023-10-18 |

## Body

```
from sympy.abc import x, y, z, t, a
f = 1/((1-x*t)*(1-y*t))**a
f2 = 1/((1-x*t)**a*(1-y*t)**a)
print(f.series(t,x0=0,n=3)) # 1 + t**2*(-a*x*y - a*(-a - 1)*(-x - y)**2/2) - a*t*(-x - y) + O(t**3)
print(f2.series(t,x0=0,n=3)) # 1 + t*(a*x + a*y) + t**2*(a**2*x*y - a*x**2*(-a - 1)/2 - a*y**2*(-a - 1)/2) + O(t**3)
```
I'm not sure how much the SymPy community cares about this inconsistency. One reason to change it is that  it becomes hard to extract the nth term in the power series with `.args[n]` if the terms don't come in order. 
