# 19343: Setting exponent as positive integer for nonlinsolve fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19343](https://github.com/sympy/sympy/issues/19343) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2020-05-17 |
| **Updated** | 2020-05-18 |

## Body

I want to solve a system of equations involving exponentiation. I tried to break it down into a smaller example of code:
```
import sympy
from sympy.core.symbol import symbols
from sympy.solvers.solveset import nonlinsolve
from sympy import pprint

a, b, c, d, e = symbols('a, b, c, d, e', positive=True)
exn = symbols('exn', integer=True, positive=True)

eq1 = -d*e + c * (1 - (a**exn)/(a**exn+b**exn))

eq2 = e*a-12

nonlinsolve([eq1, eq2], [a, b])
```

which results in 
```
Traceback (most recent call last):
  File "/home/hackerman/PycharmProjects/sympy_testing/simple.py", line 13, in <module>
    nonlinsolve([eq1, eq2], [a, b])
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/solvers/solveset.py", line 3408, in nonlinsolve
    polys_expr + nonpolys, symbols, exclude=denominators)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/solvers/solveset.py", line 3065, in substitution
    old_result, solveset_real)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/solvers/solveset.py", line 3050, in _solve_using_known_values
    original_imageset, newresult)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/solvers/solveset.py", line 2868, in _append_new_soln
    satisfy_exclude = _check_exclude(rnew, imgset_yes)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/solvers/solveset.py", line 2830, in _check_exclude
    checksol(d, rnew_) for d in exclude)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/solvers/solveset.py", line 2830, in <genexpr>
    checksol(d, rnew_) for d in exclude)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/solvers/solvers.py", line 285, in checksol
    val = f.subs(sol)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/core/basic.py", line 1002, in subs
    rv = rv._subs(old, new, **kwargs)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/core/basic.py", line 1116, in _subs
    rv = fallback(self, old, new)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/core/basic.py", line 1088, in fallback
    arg = arg._subs(old, new, **hints)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/core/basic.py", line 1114, in _subs
    rv = self._eval_subs(old, new)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/core/power.py", line 778, in _eval_subs
    return new**self.exp._subs(old, new)
  File "/home/hackerman/.local/lib/python3.6/site-packages/sympy/sets/sets.py", line 632, in __pow__
    raise ValueError("%s: Exponent must be a positive Integer" % exp)
ValueError: exn: Exponent must be a positive Integer
```

It seems that `exn` has in `assumptions0` `integer=True`, and `positive=True`
and `exp.is_integer` is `True` but `exp.is_Integer` is `False`.
There are probably internal reasons for this. But what would be the proper way to declare my exponent as a positive integer in my code so that is it treated like one and it is possible to solve the system of equations?

Thank you very much!
