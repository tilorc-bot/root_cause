# 7160: Wrong result for integrate(1/(x - y)**2, (x, y - 1, y + 1))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7160](https://github.com/sympy/sympy/issues/7160) |
| **State** | open |
| **Labels** | `imported`, `integrals` |
| **Opened** | 2013-10-20 |
| **Updated** | 2019-04-15 |

## Body

```
>>> x, y = symbols('x y')
>>> integrate(1/(x - y)**2, (x, y - 1, y + 1)) 
-2

The function has a pole at y. The integral is divergent. Returned value should be zoo.
```

Original issue for #7160: http://code.google.com/p/sympy/issues/detail?id=4061
Original author: https://code.google.com/u/118279007905392951376/

