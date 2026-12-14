# 7350: Geometric Algebra: Gradient does not work in 1D

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7350](https://github.com/sympy/sympy/issues/7350) |
| **State** | open |
| **Labels** | `diffgeom` |
| **Opened** | 2014-03-29 |
| **Updated** | 2019-04-08 |

## Body

The gradient yields only 0 in 1 dimension.  The follow code should print "e_x", but it instead prints "0":

from sympy import *
from sympy.galgebra.ga import *

x = symbols('x')
position = (x,)
ex, grad = MV.setup('e', metric='[1]', coords=position)

print grad*x

