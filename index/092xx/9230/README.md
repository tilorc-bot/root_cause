# 9230: Differentiation of Floor function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9230](https://github.com/sympy/sympy/issues/9230) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2015-04-01 |
| **Updated** | 2019-03-22 |

## Body

``` python
>>> from sympy import diff, floor
>>> from sympy.abc import x, y
>>> x = Symbol('x', integer=True)
>>> y = Symbol('y', real=True, integer=False)
>>> print( diff(floor(x), x) )
1
>>> print( diff(floor(y), y) )
Derivative(floor(y), y)
```

But the value of derivative of floor function at integer points does not exist.
And the value of derivative of floor function at non-integer, real numbers is 0.

