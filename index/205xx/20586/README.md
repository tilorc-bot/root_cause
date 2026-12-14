# 20586: Limit number of terms in expansion of polynomials 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20586](https://github.com/sympy/sympy/issues/20586) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-12-12 |
| **Updated** | 2020-12-16 |

## Body

See https://github.com/sympy/sympy/pull/19673 and the code below,
```python
IPython console for SymPy 1.8.dev (Python 3.6.9-64-bit) (ground types: python)

These commands were executed:
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)
>>> init_printing()

Documentation can be found at https://docs.sympy.org/dev


In [1]: expand((x+y)**11)
Out[1]: 
 11       10         9  2        8  3        7  4        6  5        5  6        4  7        3  8       2  9         10    11
x   + 11⋅x  ⋅y + 55⋅x ⋅y  + 165⋅x ⋅y  + 330⋅x ⋅y  + 462⋅x ⋅y  + 462⋅x ⋅y  + 330⋅x ⋅y  + 165⋅x ⋅y  + 55⋅x ⋅y  + 11⋅x⋅y   + y  

In [2]: help(expand)


In [3]: expand((x+y)**11, deep=False)
Out[3]: 
 11       10         9  2        8  3        7  4        6  5        5  6        4  7        3  8       2  9         10    11
x   + 11⋅x  ⋅y + 55⋅x ⋅y  + 165⋅x ⋅y  + 330⋅x ⋅y  + 462⋅x ⋅y  + 462⋅x ⋅y  + 330⋅x ⋅y  + 165⋅x ⋅y  + 55⋅x ⋅y  + 11⋅x⋅y   + y  

In [4]: expand((x+y)**11, max_degree=11)
Out[4]: 
 11       10         9  2        8  3        7  4        6  5        5  6        4  7        3  8       2  9         10    11
x   + 11⋅x  ⋅y + 55⋅x ⋅y  + 165⋅x ⋅y  + 330⋅x ⋅y  + 462⋅x ⋅y  + 462⋅x ⋅y  + 330⋅x ⋅y  + 165⋅x ⋅y  + 55⋅x ⋅y  + 11⋅x⋅y   + y  
```
