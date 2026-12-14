# 22260: Simplify should simplify argument of Sum and Product

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22260](https://github.com/sympy/sympy/issues/22260) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-10-12 |
| **Updated** | 2021-10-12 |

## Body

```
In [20]: from sympy import *

In [21]: n = Symbol('n', integer=True)

In [22]: Sum(sin(n)**2 + cos(n)**2 - 1, (n, 1, oo)).simplify()
Out[22]: 
    ∞         ∞                      
   ___       ___                     
   ╲         ╲                       
    ╲         ╲   ⎛   2         2   ⎞
-   ╱   1 +   ╱   ⎝sin (n) + cos (n)⎠
   ╱         ╱                       
   ‾‾‾       ‾‾‾                     
  n = 1     n = 1                    
```

Hence, it would make sense to apply `simplify` on the argument first like `Integral` seems to do:
```
In [26]: Integral(sin(x)**2 + cos(x)**2 - 1, (x, 1, oo)).simplify()
Out[26]: 0
```
