# 28218: Expr.round is not robust to `x.as_real_imag()[0].is_extended_real` returning `None`, `x.as_real_imag()[1].equals(0)`, and `x == x.as_real_imag()[0]` (RecursionError: maximum recursion depth exceeded in comparison)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28218](https://github.com/sympy/sympy/issues/28218) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-07-08 |
| **Updated** | 2025-07-08 |

## Body

https://github.com/sympy/sympy/blob/c0adb406785d80e9b4bbe1f0c95e7357f371bb53/sympy/core/expr.py#L3889-L3894
is an infinite recursion loop if `x.as_real_imag()[0].is_extended_real` returns `None`, `x.as_real_imag()[1]` is `False`, and `x == x.as_real_imag()[0]`.  This was caught by uncommenting the operator.pow in https://github.com/sympy/sympy/pull/17190.

Examples that trigger this:
```python
from sympy import *
pi % acos(pi)
int(pi / acos(pi))
(pi / acos(pi)).round()
(pi / acos(pi)).as_real_imag()[0].round()
(pi*re(acos(pi))/(re(acos(pi))**2 + im(acos(pi))**2)).round()
```
Note the sequence:
```python
x0 = pi / acos(pi)
x1 = x0.as_real_imag()[0] # pi*re(acos(pi))/(re(acos(pi))**2 + im(acos(pi))**2)
(x1, 0) == x1.as_real_imag() # True
x1.as_real_imag()[0].is_extended_real # None
```
I propose that (a) an `assert` should be added to `round` before the recursive call that `r != x` (or an `if` and a warning), and (b) `is_extended_real` should be fixed so that `x.as_real_imag()[0].is_extended_real` is always `True`.   (This would also be a good test to add to something like #17190.)
