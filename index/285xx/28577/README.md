# 28577: `is_decreasing` crashes on single-point intervals due to ConditionSet substitution error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28577](https://github.com/sympy/sympy/issues/28577) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-11-10 |
| **Updated** | 2025-11-10 |

## Body

## Description

`is_decreasing` (and other monotonicity helpers) should return a boolean for any set input, but they currently raise a `ValueError` when the interval collapses to a single point. The failure comes from `monotonicity_helper`: after calling `solveset`, it ends up with a `ConditionSet`, and `Interval.is_subset` substitutes the numeric endpoint into the derivative. That turns `Derivative(log(Abs(x)), x)` into `Derivative(log(Abs(1.0))`.

```python
from sympy import Symbol, Interval, log, Abs, is_decreasing

x = Symbol('x')
expr = log(Abs(x))
interval = Interval(1, 1)

print(is_decreasing(expr, interval, x))
```

```
Traceback (most recent call last):
  File "/data/src/test.py", line 7, in <module>
    print(is_decreasing(expr, interval, x))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/calculus/singularities.py", line 299, in is_decreasing
    return monotonicity_helper(expression, lambda x: x <= 0, interval, symbol)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/calculus/singularities.py", line 166, in monotonicity_helper
    return interval.is_subset(predicate_interval)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/sets/sets.py", line 448, in is_subset
    ret = self._eval_is_subset(other)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/sets/sets.py", line 2091, in _eval_is_subset
    return fuzzy_and(other._contains(e) for e in self.args)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/core/logic.py", line 142, in fuzzy_and
    for ai in args:
              ^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/sets/sets.py", line 2091, in <genexpr>
    return fuzzy_and(other._contains(e) for e in self.args)
                     ^^^^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/sets/sets.py", line 1466, in _contains
    return Or(*[s.contains(other) for s in self.args])
                ^^^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/sets/sets.py", line 379, in contains
    c = self._contains(other)
        ^^^^^^^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/sets/conditionset.py", line 213, in _contains
    lambda_cond = lamda(other)
                  ^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/core/function.py", line 2073, in __call__
    return self.expr.xreplace(d)
           ^^^^^^^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/core/basic.py", line 1361, in xreplace
    value, _ = self._xreplace(rule)
               ^^^^^^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/core/basic.py", line 1376, in _xreplace
    a_xr = _xreplace(rule)
           ^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/core/basic.py", line 1376, in _xreplace
    a_xr = _xreplace(rule)
           ^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/core/basic.py", line 1383, in _xreplace
    return self.func(*args), True
           ^^^^^^^^^^^^^^^^
  File "/home/py312/lib/python3.12/site-packages/sympy/core/function.py", line 1364, in __new__
    raise ValueError(filldedent('''
ValueError: 
Can't calculate derivative wrt 1.
```

This occurs even though the input is perfectly valid—`log(|x|)` is differentiable on `{1}`. issue #28571  mentions that heavy reliance on raw `solveset` output is not enough. I think it may share the same root cause, so please consider it as a related issue.

## Sympy versions tested on:
1.14.0

## Operating systems tested on:
Linux
