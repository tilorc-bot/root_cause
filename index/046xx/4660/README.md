# 4660: lambdify doesn't seem to work with logic operations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4660](https://github.com/sympy/sympy/issues/4660) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `utilities.lambdify` |
| **Opened** | 2009-07-29 |
| **Updated** | 2020-09-02 |

## Body

```
I'm using sympy 0.6.5

I took an example from the docs on the logic module y|x&y and I tried to 
use the lambdify function on it.  It failed saying "Or" was undefined: 
>>> x,y = sympy.symbols('x y')
>>> expr = (y | (x & y)
>>> sympy.lambdify(['x','y'],expr, modules = ['numpy'])(1,[0,1])


I can fake it by doing this, but you can see why this would be non-ideal:
>>> sympy.lambdify(['x','y','Or','And'],expr, modules = ['numpy'])(1,[0,1], 
Or = numpy.logical_or, And = numpy.logical_and)
array([False,  True], dtype=bool)

It seems the functionality to construct the namespace doesn't have support 
for the logic operators.
```

Original issue for #4660: http://code.google.com/p/sympy/issues/detail?id=1561
Original author: https://code.google.com/u/110078974596186779257/

