# 9973: sympy.solve returns imaginary solutions contrary to given assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9973](https://github.com/sympy/sympy/issues/9973) |
| **State** | open |
| **Labels** | `assumptions`, `solvers.solve` |
| **Opened** | 2015-10-07 |
| **Updated** | 2019-03-20 |

## Body

```
>>> import sympy
>>> x = sympy.Symbol('x', real=True)
>>> y = sympy.Symbol('y', real=True)
>>> z = sympy.Symbol('z', real=True)
>>> eq = sympy.Eq(x**2 + y**2 + z**2 - 1, 0)
>>> sympy.solve(eq.subs({y: 1}), x)
[-I*z, I*z]
```

Given the assumptions for x, this result is clearly wrong. For this problem, I would expect something more like this:  

```
x == z == 0
```

