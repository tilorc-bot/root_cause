# 26518: TypeError on `function_range` of Abs(((log(x))**Rational(1, 3)))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26518](https://github.com/sympy/sympy/issues/26518) |
| **State** | open |
| **Labels** | `calculus`, `solvers.solveset` |
| **Opened** | 2024-04-18 |
| **Updated** | 2025-03-05 |

## Body

```python
from sympy import Symbol, Abs, Rational, log, Interval
from sympy.calculus.util import function_range 

x = Symbol('x', real=True) 
func_expr = Abs(((log(x))**Rational(1, 3)))

function_range(func_expr, x, Interval.Lopen(0, 1))


Traceback (most recent call last):
  File "/sympy/calculus/util.py", line 208, in function_range
    for critical_point in critical_points:
  File "sympy/sets/sets.py", line 1756, in __iter__
    for a in A:
TypeError: 'ConditionSet' object is not iterable
 
```

But if i change

https://github.com/sympy/sympy/blob/af0c8559a845df49a6d0f8855659cebd0ddc9bc8/sympy/calculus/util.py#L265

to

```python
solution = solveset(f.diff(symbol).simplify(), symbol, interval)
```

— it work fine
