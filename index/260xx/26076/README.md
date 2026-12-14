# 26076: RecursionError when call `function_range`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26076](https://github.com/sympy/sympy/issues/26076) |
| **State** | open |
| **Labels** | `Performance`, `solvers.solveset` |
| **Opened** | 2024-01-14 |
| **Updated** | 2024-01-25 |

## Body

Code:

```python
from sympy import tan, Symbol, S
from sympy.calculus.util import function_range


x = Symbol('x', real=True)


function = tan(x)**2 + tan(3*x)**2 + 1


function_range(function, x, S.Reals)
```

The error:
```python
  File "sympy/calculus/util.py", line 197, in function_range
    solution = solveset(f.diff(symbol), symbol, interval)
  File "sympy/solvers/solveset.py", line 2252, in solveset
    rv = solveset(f.xreplace({symbol: x}), x, domain)
  File "sympy/solvers/solveset.py", line 2276, in solveset
    return _solveset(f, symbol, domain, _check=True)
  File "sympy/solvers/solveset.py", line 1060, in _solveset
    result = _solve_trig(f, symbol, domain)
  File "sympy/solvers/solveset.py", line 615, in _solve_trig
    sol = _solve_trig2(f, symbol, domain)
  File "sympy/solvers/solveset.py", line 787, in _solve_trig2
    return Intersection(result, domain)
  File "sympy/sets/sets.py", line 1486, in __new__
    return simplify_intersection(args)
  File "sympy/sets/sets.py", line 2601, in simplify_intersection
    return Union(*(Intersection(arg, other) for arg in s.args))
  File "sympy/sets/sets.py", line 2601, in <genexpr>
    return Union(*(Intersection(arg, other) for arg in s.args))
  File "sympy/sets/sets.py", line 1486, in __new__
    return simplify_intersection(args)
  File "sympy/sets/sets.py", line 2624, in simplify_intersection
    new_set = intersection_sets(s, t)
  File "sympy/multipledispatch/dispatcher.py", line 243, in __call__
    return func(*args, **kwargs)
  File "sympy/sets/handlers/intersection.py", line 401, in _
    return imageset(Lambda(n, f), range_set)
  File "sympy/sets/sets.py", line 2459, in imageset
    r = set_function(f, set)
  File "sympy/sets/sets.py", line 2701, in set_function
    return _set_function(f, x)
  File "sympy/multipledispatch/dispatcher.py", line 243, in __call__
    return func(*args, **kwargs)
  File "sympy/sets/handlers/functions.py", line 141, in _
    return Intersection(*(imageset(f, arg) for arg in x.args))
  File "sympy/sets/sets.py", line 1486, in __new__
    return simplify_intersection(args)
  File "sympy/sets/sets.py", line 2624, in simplify_intersection
    new_set = intersection_sets(s, t)
  File "sympy/multipledispatch/dispatcher.py", line 243, in __call__
    return func(*args, **kwargs)
  File "sympy/sets/handlers/intersection.py", line 401, in _
    return imageset(Lambda(n, f), range_set)
  File "sympy/sets/sets.py", line 2459, in imageset
    r = set_function(f, set)
  File "sympy/sets/sets.py", line 2701, in set_function
    return _set_function(f, x)
  File "sympy/multipledispatch/dispatcher.py", line 243, in __call__
    return func(*args, **kwargs)
  File "sympy/sets/handlers/functions.py", line 141, in _
    return Intersection(*(imageset(f, arg) for arg in x.args))
  File "sympy/sets/sets.py", line 1486, in __new__
    return simplify_intersection(args)
  File "sympy/sets/sets.py", line 2624, in simplify_intersection
    new_set = intersection_sets(s, t)
  File "sympy/multipledispatch/dispatcher.py", line 243, in __call__
    return func(*args, **kwargs)
  File "sympy/sets/handlers/intersection.py", line 401, in _
    return imageset(Lambda(n, f), range_set)
  File "sympy/sets/sets.py", line 2459, in imageset
    r = set_function(f, set)
  File "sympy/sets/sets.py", line 2701, in set_function
    return _set_function(f, x)
  ...
  File "sympy/multipledispatch/dispatcher.py", line 243, in __call__
    return func(*args, **kwargs)
  File "sympy/sets/handlers/functions.py", line 141, in _
    return Intersection(*(imageset(f, arg) for arg in x.args))
  File "sympy/sets/sets.py", line 1486, in __new__
    return simplify_intersection(args)
  File "sympy/sets/sets.py", line 2624, in simplify_intersection
    new_set = intersection_sets(s, t)
  File "sympy/multipledispatch/dispatcher.py", line 243, in __call__
    return func(*args, **kwargs)
  File "sympy/sets/handlers/intersection.py", line 401, in _
    return imageset(Lambda(n, f), range_set)
  File "sympy/sets/sets.py", line 2459, in imageset
    r = set_function(f, set)
  File "sympy/sets/sets.py", line 2701, in set_function
    return _set_function(f, x)
  File "sympy/multipledispatch/dispatcher.py", line 243, in __call__
    return func(*args, **kwargs)
  File "sympy/sets/handlers/functions.py", line 141, in _
    return Intersection(*(imageset(f, arg) for arg in x.args))
  File "sympy/sets/sets.py", line 1486, in __new__
    return simplify_intersection(args)
  File "sympy/sets/sets.py", line 2624, in simplify_intersection
    new_set = intersection_sets(s, t)
  File "sympy/multipledispatch/dispatcher.py", line 243, in __call__
    return func(*args, **kwargs)
  File "sympy/sets/handlers/intersection.py", line 383, in _
    if new_inf > new_sup:
  File "sympy/core/decorators.py", line 236, in _func
    return func(self, other)
  File "sympy/core/expr.py", line 371, in __gt__
    return StrictGreaterThan(self, other)
  File "sympy/core/relational.py", line 833, in __new__
    return cls._eval_relation(lhs, rhs, **options)
  File "sympy/core/relational.py", line 840, in _eval_relation
    val = cls._eval_fuzzy_relation(lhs, rhs)
  File "sympy/core/relational.py", line 1149, in _eval_fuzzy_relation
    return is_gt(lhs, rhs)
  File "sympy/core/relational.py", line 1254, in is_gt
    return fuzzy_not(is_le(lhs, rhs, assumptions))
  File "sympy/core/relational.py", line 1262, in is_le
    return is_ge(rhs, lhs, assumptions)
  File "sympy/core/relational.py", line 1368, in is_ge
    n2 = _n2(lhs, rhs)
  File "sympy/core/relational.py", line 1203, in _n2
    dif = (a - b).evalf(2)
  File "sympy/core/evalf.py", line 1647, in evalf
    result = evalf(self, prec + 4, options)
  File "sympy/core/evalf.py", line 1482, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 600, in evalf_add
    terms = [evalf(arg, prec + 10, options) for arg in v.args]
  File "sympy/core/evalf.py", line 600, in <listcomp>
    terms = [evalf(arg, prec + 10, options) for arg in v.args]
  File "sympy/core/evalf.py", line 1482, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 648, in evalf_mul
    result = evalf(arg, prec, options)
  File "sympy/core/evalf.py", line 1482, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 600, in evalf_add
    terms = [evalf(arg, prec + 10, options) for arg in v.args]
  File "sympy/core/evalf.py", line 600, in <listcomp>
    terms = [evalf(arg, prec + 10, options) for arg in v.args]
  File "sympy/core/evalf.py", line 1482, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 648, in evalf_mul
    result = evalf(arg, prec, options)
  File "sympy/core/evalf.py", line 1482, in evalf
    r = rf(x, prec, options)
  File "sympy/core/evalf.py", line 1011, in evalf_atan
    xre, xim, reacc, imacc = evalf(arg, prec + 5, options)
  File "sympy/core/evalf.py", line 1504, in evalf
    if im == 0.0:
  File "sympy/core/numbers.py", line 2248, in __eq__
    return Rational.__eq__(self, other)
  File "sympy/core/numbers.py", line 1874, in __eq__
    other = _sympify(other)
  File "sympy/core/sympify.py", line 528, in _sympify
    return sympify(a, strict=True)
  File "sympy/core/sympify.py", line 383, in sympify
    return conv(a)
  File "sympy/core/numbers.py", line 1090, in __new__
    dps = max(dps, len(str(num).lstrip('-')))
  File "sympy/core/_print_helpers.py", line 29, in __str__
    return sstr(self, order=None)
  File "sympy/printing/printer.py", line 372, in __call__
    return self.__wrapped__(*args, **kwargs)
  File "sympy/printing/str.py", line 997, in sstr
    p = StrPrinter(settings)
  File "sympy/printing/printer.py", line 261, in __init__
    self._settings = self._get_initial_settings()
  File "sympy/printing/printer.py", line 252, in _get_initial_settings
    settings = cls._default_settings.copy()
RecursionError: maximum recursion depth exceeded while calling a Python object
```
