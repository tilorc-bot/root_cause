# 28926: `TypeError: Invalid NaN comparison` when calling `sp.simplify`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28926](https://github.com/sympy/sympy/issues/28926) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2026-01-11 |
| **Updated** | 2026-01-24 |

## Body


Program:

```
import sympy as sp

a = sp.symbols('a')

sp.simplify(sp.Eq(1, sp.atan2(a, 2/a)))
```

Output when I run the program:

```
> python .\test-case.py
Traceback (most recent call last):
  File "C:\Users\dharm\Dropbox\Documents\combine-equations.py\test-case.py", line 6, in <module>
    sp.simplify(sp.Eq(1, sp.atan2(a, 2/a)))
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\simplify\simplify.py", line 616, in simplify
    return _eval_simplify(**kwargs)
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\relational.py", line 705, in _eval_simplify
    e = super()._eval_simplify(**kwargs)
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\relational.py", line 437, in _eval_simplify
    elif dif.equals(0):  # XXX this is expensive
         ~~~~~~~~~~^^^
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\expr.py", line 801, in equals
    constant = diff.is_constant(simplify=False, failing_number=True)
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\expr.py", line 705, in is_constant
    a = expr.subs(list(zip(free, [0]*len(free))),
        simultaneous=True)
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\basic.py", line 1167, in subs
    return rv.xreplace(reps)
           ~~~~~~~~~~~^^^^^^
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\basic.py", line 1361, in xreplace
    value, _ = self._xreplace(rule)
               ~~~~~~~~~~~~~~^^^^^^
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\basic.py", line 1376, in _xreplace
    a_xr = _xreplace(rule)
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\basic.py", line 1376, in _xreplace
    a_xr = _xreplace(rule)
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\basic.py", line 1383, in _xreplace
    return self.func(*args), True
           ~~~~~~~~~^^^^^^^
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\function.py", line 823, in __new__
    return cls._new_(*args, **options)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\function.py", line 472, in _new_
    result = super().__new__(cls, *args, **options)
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\function.py", line 309, in __new__
    evaluated = cls.eval(*args)
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\functions\elementary\trigonometric.py", line 3584, in eval
    return Piecewise((pi, re(x) < 0),
                          ^^^^^^^^^
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\decorators.py", line 248, in _func
    return func(self, other)
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\expr.py", line 400, in __lt__
    return StrictLessThan(self, other)
  File "C:\Users\dharm\python-environments\uv-general-3.14\Lib\site-packages\sympy\core\relational.py", line 850, in __new__
    raise TypeError("Invalid NaN comparison")
TypeError: Invalid NaN comparison
```
