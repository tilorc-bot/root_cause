# 23836: Incorrect results for limits of Piecewise at discontinuity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23836](https://github.com/sympy/sympy/issues/23836) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `series` |
| **Opened** | 2022-07-26 |
| **Updated** | 2022-07-27 |

## Body

This comes from a SO question:
https://stackoverflow.com/questions/73129603/evaluating-limits-of-piecewise-discontinuous-functions-in-sympy

The following expressions should have different results for the limit from different directions at the point of discontinuity:
```python
In [11]: x = symbols('x')

In [12]: p = Piecewise((x**3, x < 3), (-x**2, x > 3), (2, True))

In [13]: p
Out[13]: 
⎧ 3            
⎪x    for x < 3
⎪              
⎨  2           
⎪-x   for x > 3
⎪              
⎩ 2   otherwise

In [14]: p.limit(x, 3, '+')
Out[14]: 2

In [15]: p.limit(x, 3, '-')
Out[15]: 2

In [16]: p.limit(x, 3, '+-')
Out[16]: 2
```
The limit from below (`'-'`) should be `(x**3).subs(x, 3)` which is 27. The limit from above (`'+'`) should be `(-x**2).subs(x, 3)` which is -9. The two sided limit (`'+-'`) does not exist. The value of `p` at `x = 3` is irrelevant and should not be considered by `limit`.
