# 6093: evalf() does not play well with sympy.mpmath.matrices.matrices.matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6093](https://github.com/sympy/sympy/issues/6093) |
| **State** | open |
| **Labels** | `Bug`, `core.evalf`, `imported` |
| **Opened** | 2012-01-14 |
| **Updated** | 2021-11-19 |

## Body

```
In [14]: r2 .evalf(subs={y : 1.2})
Out[14]: root2(y) # not as expected

In [15]: r2 ._imp_(1.2)
Out[15]: # as expected
[ 1.2]
[-1.2]

In [16]: type(_)
Out[16]: sympy.mpmath.matrices.matrices.matrix

But evalf is actually using _imp_
```

Original issue for #6093: http://code.google.com/p/sympy/issues/detail?id=2994
Original author: https://code.google.com/u/100157245271348669141/

