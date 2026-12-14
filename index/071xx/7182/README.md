# 7182: mellin_transform(besselj(3, x)/x**3, x, s) wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7182](https://github.com/sympy/sympy/issues/7182) |
| **State** | open |
| **Labels** | `imported`, `integrals`, `integrals.transforms` |
| **Opened** | 2013-10-30 |
| **Updated** | 2019-04-15 |

## Body

```
mellin_transform(besselj(3, x)/x**3, x, s)

Wrong value returned:
-2**(s - 4)*gamma(s/2 - 3)/gamma(-s/2 + 1)

Correct result is:
-2**(s - 4)*gamma(s/2)/gamma(-s/2 + 4)


In [1]: from sympy import *

In [2]: x, s = symbols('x s')
   ...: F, _, _  = mellin_transform(besselj(3, x)/x**3, x, s)
   ...: assert F == -2**(s - 4)*gamma(s/2)/gamma(-s/2 + 4)
   ...: 
---------------------------------------------------------------------------
AssertionError                            Traceback (most recent call last)
<ipython-input-2-13c7c0886cab> in <module>()
      1 x, s = symbols('x s')
      2 F, _, _  = mellin_transform(besselj(3, x)/x**3, x, s)
----> 3 assert F == -2**(s - 4)*gamma(s/2)/gamma(-s/2 + 4)
      4 

AssertionError: 

In [3]: F
Out[3]: -2**(s - 4)*gamma(s/2 - 3)/gamma(-s/2 + 1)
```

Original issue for #7182: http://code.google.com/p/sympy/issues/detail?id=4083
Original author: https://code.google.com/u/118279007905392951376/

