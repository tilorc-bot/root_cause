# 27233: Solve system of equations: `(x**2 - 6*x + y**2 + 9)*log(Abs(x) - Abs(y) - 2), x**2 - y`. There is ValueError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27233](https://github.com/sympy/sympy/issues/27233) |
| **State** | open |
| **Labels** | `logic`, `solvers` |
| **Opened** | 2024-11-08 |
| **Updated** | 2024-11-18 |

## Body

```python
from sympy import Abs, log, Symbol, solve
x = Symbol('x')
x = Symbol('x', real=True)
y = Symbol('y', real=True)
eq1, eq2 = (x**2 - 6*x + y**2 + 9)*log(Abs(x) - Abs(y) - 2), x**2 - y
solve([eq1, eq2], [x, y])
```

The error:

```python

  File "sympy/solvers/solvers.py", line 1172, in solve
    linear, solution = _solve_system(f, symbols, **flags)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "sympy/solvers/solvers.py", line 1970, in _solve_system
    soln = _vsolve(eq2, s, **flags)
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "sympy/solvers/solvers.py", line 2642, in _vsolve
    return [i[s] for i in _solve(e, s, **flags)]
                          ^^^^^^^^^^^^^^^^^^^^^
  File "sympy/solvers/solvers.py", line 1446, in _solve
    v = _eval_simplify(ratio=2, measure=lambda x: 1)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "sympy/logic/boolalg.py", line 686, in _eval_simplify
    return _apply_patternbased_simplification(rv, patterns,
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "sympy/logic/boolalg.py", line 3094, in _apply_patternbased_simplification
    Rel = _apply_patternbased_twoterm_simplification(Rel, patterns,
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "sympy/logic/boolalg.py", line 3134, in _apply_patternbased_twoterm_simplification
    np = simp.xreplace(tmpres)
         ^^^^^^^^^^^^^^^^^^^^^
  File "sympy/core/basic.py", line 1313, in xreplace
    value, _ = self._xreplace(rule)
               ^^^^^^^^^^^^^^^^^^^^
  File "sympy/core/basic.py", line 1328, in _xreplace
    a_xr = _xreplace(rule)
           ^^^^^^^^^^^^^^^
  File "sympy/core/basic.py", line 1335, in _xreplace
    return self.func(*args), True
           ^^^^^^^^^^^^^^^^
  File "sympy/functions/elementary/miscellaneous.py", line 390, in __new__
    args = frozenset(cls._new_args_filter(args))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "sympy/functions/elementary/miscellaneous.py", line 559, in _new_args_filter
    raise ValueError("The argument '%s' is not comparable." % arg)
ValueError: The argument '1/2 + sqrt(1 + 12*I)/2 + 3*I' is not comparable.
```
