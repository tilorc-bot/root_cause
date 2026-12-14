# 5850: minpoly() should use PurePoly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5850](https://github.com/sympy/sympy/issues/5850) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys` |
| **Opened** | 2011-10-19 |
| **Updated** | 2026-08-24 |

## Body

```
minpoly() used to use Pure, but when this was removed, it was made to use a Dummy instead of PurePoly.  This means that the results don't compare equal to each other.

In [1]: minpoly(sqrt(2))
Out[1]: 
 2    
x  - 2

In [2]: type(minpoly(sqrt(2)))
Out[2]: sympy.core.add.Add

In [3]: minpoly(sqrt(2)) == minpoly(sqrt(2))
Out[3]: False
```

Original issue for #5850: http://code.google.com/p/sympy/issues/detail?id=2751
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

