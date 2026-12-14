# 28331: sympy.solve for Piecewise equations throws NaN comparison exception; automatic rewrite Min and Max to Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28331](https://github.com/sympy/sympy/issues/28331) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-08-20 |
| **Updated** | 2025-08-20 |

## Body


For a system of equations containing Min/Max sympy throws an error, correctly letting the user known that solving the reduced equation is not supported. However, when the system is rewritten using Piecewise, though, then it throws a NaN comparison exception instead of an explicit NotImplemented error, which is a bug.

Further, it would make sense to have sympy.solve rewrite equations having Min/Max using Piecewise, similarly as it does with Abs.

Original system:
```
Python 3.11.2 (main, Apr 28 2025, 14:11:48) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import sympy
>>> sympy.__version__
'1.14.0'
>>> x, y = sympy.symbols('x y', real=True)
>>> sys = [sympy.Eq(x, sympy.Max(y, 1)), sympy.Eq(y, sympy.Max(2, x))]
>>> variables = (x, y)
>>> sympy.solve(sys, variables)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/ghorvath/work_local/python_venv/lib/python3.11/site-packages/sympy/solvers/solvers.py", line 1170, in solve
    linear, solution = _solve_system(f, symbols, **flags)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ghorvath/work_local/python_venv/lib/python3.11/site-packages/sympy/solvers/solvers.py", line 1994, in _solve_system
    raise NotImplementedError('could not solve %s' % eq2)
NotImplementedError: could not solve y - Max(2, y)
>>> 
```
System rewritten to Piecewise:
```
Python 3.11.2 (main, Apr 28 2025, 14:11:48) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import sympy
>>> sympy.__version__
'1.14.0'
>>> x, y = sympy.symbols('x y', real=True)
>>> sys = [sympy.Eq(x, sympy.Max(y, 1)), sympy.Eq(y, sympy.Max(2, x))]
>>> variables = (x, y)
>>> new_sys = [eq.rewrite(sympy.Piecewise) for eq in sys]
>>> sympy.solve(new_sys, variables)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/ghorvath/work_local/python_venv/lib/python3.11/site-packages/sympy/solvers/solvers.py", line 1170, in solve
    linear, solution = _solve_system(f, symbols, **flags)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ghorvath/work_local/python_venv/lib/python3.11/site-packages/sympy/solvers/solvers.py", line 1940, in _solve_system
    eq2 = eq.subs(r)
          ^^^^^^^^^^
  File "/home/ghorvath/work_local/python_venv/lib/python3.11/site-packages/sympy/core/basic.py", line 1171, in subs
    rv = rv._subs(old, new, **kwargs)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ghorvath/work_local/python_venv/lib/python3.11/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ghorvath/work_local/python_venv/lib/python3.11/site-packages/sympy/core/basic.py", line 1283, in _subs
    rv = self._eval_subs(old, new)
         ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ghorvath/work_local/python_venv/lib/python3.11/site-packages/sympy/functions/elementary/piecewise.py", line 775, in _eval_subs
    return self.func(*args)
           ^^^^^^^^^^^^^^^^
  File "/home/ghorvath/work_local/python_venv/lib/python3.11/site-packages/sympy/functions/elementary/piecewise.py", line 138, in __new__
    pair = ExprCondPair(*getattr(ec, 'args', ec))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ghorvath/work_local/python_venv/lib/python3.11/site-packages/sympy/functions/elementary/piecewise.py", line 29, in __new__
    cond = piecewise_fold(cond)
           ^^^^^^^^^^^^^^^^^^^^
  File "/home/ghorvath/work_local/python_venv/lib/python3.11/site-packages/sympy/functions/elementary/piecewise.py", line 1086, in piecewise_fold
    new_args.append((expr.func(*e), And(*c)))
                     ^^^^^^^^^^^^^
  File "/home/ghorvath/work_local/python_venv/lib/python3.11/site-packages/sympy/core/relational.py", line 850, in __new__
    raise TypeError("Invalid NaN comparison")
TypeError: Invalid NaN comparison

```
