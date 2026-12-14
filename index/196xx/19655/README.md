# 19655: sin(y'') + y' = x TypeError: Invalid NaN comparison

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19655](https://github.com/sympy/sympy/issues/19655) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2020-06-27 |
| **Updated** | 2023-02-20 |

## Body

```python
[GCC 8.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> x = Symbol('x')
>>> y = Function('y')
>>> dsolve(Eq(sin(Derivative(y(x), (x, 2))) + Derivative(y(x), x), x), y(x))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 653, in dsolve
    return _helper_simplify(eq, hint, hints, simplify, ics=ics)
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 684, in _helper_simplify
    sols = solvefunc(eq, func, order, match)
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 3971, in ode_nth_order_reducible
    gsol = dsolve(geq, g(x))
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 653, in dsolve
    return _helper_simplify(eq, hint, hints, simplify, ics=ics)
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 682, in _helper_simplify
    sols = solvefunc.get_general_solution()
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/single.py", line 213, in get_general_solution
    return self._get_general_solution()
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/single.py", line 702, in _get_general_solution
    sol = dsolve(eq, func(x))
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 653, in dsolve
    return _helper_simplify(eq, hint, hints, simplify, ics=ics)
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 688, in _helper_simplify
    rv =  odesimp(eq, sols, func, hint)
  File "/usr/local/lib/python3.8/site-packages/sympy/core/multidimensional.py", line 136, in wrapper
    return f(*args, **kwargs)
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 2544, in odesimp
    eq[i] = constant_renumber(eq[i], ode.free_symbols)
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 2997, in constant_renumber
    expr = _constant_renumber(expr)
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 2976, in _constant_renumber
    _constant_renumber(expr.rhs))
  File "/usr/local/lib/python3.8/site-packages/sympy/solvers/ode/ode.py", line 2995, in _constant_renumber
    sortedargs.sort(key=sort_key)
  File "/usr/local/lib/python3.8/site-packages/sympy/core/expr.py", line 405, in __lt__
    return self._cmp(other, "<", StrictLessThan)
  File "/usr/local/lib/python3.8/site-packages/sympy/core/expr.py", line 348, in _cmp
    raise TypeError("Invalid NaN comparison")
TypeError: Invalid NaN comparison
```
