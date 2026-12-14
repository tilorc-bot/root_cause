# 6179: wrong order in series

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6179](https://github.com/sympy/sympy/issues/6179) |
| **State** | open |
| **Labels** | `Bug`, `Needs Review`, `imported`, `series` |
| **Opened** | 2012-02-17 |
| **Updated** | 2022-08-27 |

## Body

``````
The series method with precision `prec` sometimes in presence of 
`log(x)` terms converts the order to `O(x**prec * log(x)**k`)
as in this example

```
>>> from sympy import *
>>> x = Symbol('x')
>>> (sin(x)*log(x)).series(x,0,4)
x*log(x) - x**3*log(x)/6 + O(x**4*log(x))
```

some other times it gives the requested order
```
>>> (x**2*(x**3 + x**2 + 1)*log(x)).series(x, 0, 4)
x**2*log(x) + x**4*log(x) + O(x**4)
```

which is the correct behavior
``````

Original issue for #6179: http://code.google.com/p/sympy/issues/detail?id=3080
Original author: https://code.google.com/u/107755593449647463741/

