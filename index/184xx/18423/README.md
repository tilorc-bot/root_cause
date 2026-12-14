# 18423: Test failure with cache off

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18423](https://github.com/sympy/sympy/issues/18423) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2020-01-21 |
| **Updated** | 2020-01-24 |

## Body

The below code works fine with the expected result as True.
```
$ python
Python 3.7.4 (default, Aug 13 2019, 20:35:49)
[GCC 7.3.0] :: Anaconda, Inc. on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import  symbols, sin, cos
>>> from sympy.vector import (CoordSys3D, Dyadic, express, DyadicZero)
>>> q = symbols('q')
>>> A = CoordSys3D('A')
>>> B = A.orient_new_axis('B', q, A.k)
>>> d1 = A.i | A.i
>>> express(d1, B, A)
(cos(q))*(B.i|A.i) + (-sin(q))*(B.j|A.i)
>>> express(d1, B, A) == (cos(q)) * (B.i | A.i) + (-sin(q)) * (B.j | A.i)
True
```
Turning the Cache off, the result of the same code gets changed
```
$ SYMPY_USE_CACHE=no python
Python 3.7.4 (default, Aug 13 2019, 20:35:49)
[GCC 7.3.0] :: Anaconda, Inc. on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import symbols, sin, cos
>>> from sympy.vector import (CoordSys3D, Dyadic, express, DyadicZero)
>>> q = symbols('q')
>>> A = CoordSys3D('A')
>>> B = A.orient_new_axis('B', q, A.k)
>>> d1 = A.i | A.i
>>> express(d1, B, A)
(cos(q))*(B.i|A.i) + (-sin(q))*(B.j|A.i)
>>> # Below line produces wrong result (expected True)
>>> express(d1, B, A) == (cos(q)) * (B.i | A.i) + (-sin(q)) * (B.j | A.i) 
False
>>> expr = (cos(q))*(B.i|A.i) + (-sin(q))*(B.j|A.i) 
>>> (express(d1, B, A) - expr).simplify()  # To verify express(d1, B, A)
0
```

This may lead to failure when used in any of the test with cache off.



