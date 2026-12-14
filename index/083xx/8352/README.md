# 8352: exp_polar needs a handler in numberfields like _minpoly_exp

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8352](https://github.com/sympy/sympy/issues/8352) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2014-10-30 |
| **Updated** | 2025-03-07 |

## Body

``` python
>>> e=exp_polar(0)
>>> e.is_algebraic
True
>>> minpoly(e)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "sympy\polys\numberfields.py", line 656, in minimal_polynomial
    result = _minpoly_compose(ex, x, dom)
  File "sympy\polys\numberfields.py", line 580, in _minpoly_compose
    raise NotAlgebraic("%s doesn't seem to be an algebraic element" % ex)
sympy.polys.polyerrors.NotAlgebraic: exp_polar(0) doesn't seem to be an algebraic element
```

