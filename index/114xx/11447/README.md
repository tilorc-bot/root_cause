# 11447: Poly.subs() returns an expression instead of a Polynomial

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11447](https://github.com/sympy/sympy/issues/11447) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2016-07-29 |
| **Updated** | 2019-03-13 |

## Body

Shouldn't subs() return the same type of object that it is called on? See below:

```
moorepants@garuda:src(master)$ ipython
Python 3.5.2 |Continuum Analytics, Inc.| (default, Jul  2 2016, 17:53:06) 
Type "copyright", "credits" or "license" for more information.

IPython 5.0.0 -- An enhanced Interactive Python.
?         -> Introduction and overview of IPython's features.
%quickref -> Quick reference.
help      -> Python's own help system.
object?   -> Details about 'object', use 'object??' for extra details.

In [1]: from sympy import *

In [2]: from sympy.abc import x

In [3]: from sympy.abc import x, a

In [4]: p = Poly(x**2 + a * x + 4, x)

In [5]: p
Out[5]: Poly(x**2 + a*x + 4, x, domain='ZZ[a]')

In [6]: p.subs(a, 2)
Out[6]: x**2 + 2*x + 4

In [8]: type(p.subs(a, 2))
Out[8]: sympy.core.add.Add
``
```

