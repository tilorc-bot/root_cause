# 20370: Error in trigonometric definite integration

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20370](https://github.com/sympy/sympy/issues/20370) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2020-11-02 |
| **Updated** | 2021-09-09 |

## Body

I think this could be another case of #20360.

Consider this snippet:
```python
>>> from sympy import *
>>> from sympy.abc import x
>>> a = symbols('a', positive=True)
>>> expr = (1 + a * cos(x))**-1
```
note that this expression, for `a < 1`, is always positive. With a concrete value this results in a positive result:

```python
>>> integrate(expr.subs(a, Rational(1, 2)), (x, 0, 2 * pi))
4*sqrt(3)*pi/3
```
but with the general `a`, we get a result that doesn't actually depend on `a`:
```python
>>> integrate(expr, (x, 0, 2 * pi))
0
```

I'd like to help solve this however I can!

Note: I've tested this on a bunch of versions between 1.6.2 and 1.0. The result is the same in each of them.
