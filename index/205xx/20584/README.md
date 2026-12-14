# 20584: Inconsistent Relational Evaluation for Expressions with (In)finite Assumption

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20584](https://github.com/sympy/sympy/issues/20584) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-12-11 |
| **Updated** | 2020-12-13 |

## Body

See below for details - `Abs(x)` (comparison with just `x` is fine) gives incorrect results for relational operators and does not respect the infinite/finite assumptions. Stepping through the evaluation, I believe that it is due to the fact that the less than operator is equivalent to `not Ge(lhs, rhs)` which logically becomes `Lt(lhs, rhs)`, and the `Ge` function correctly accounts for the infinite assumptions (this doesn't explain all cases though...). However, inverting the result violates assumptions does not hold true in this case. Not 100% sure of what's happening

```python
>>> from sympy import *
>>> x = Symbol('x')
>>> ~(Eq(Abs(x), oo) | Gt(Abs(x), oo))  # correct
Ne(Abs(x), oo)
>>> Lt(Abs(x), oo)  # wrong
True

>>> x = Symbol('x', finite=True)
>>> ~(Eq(Abs(x), oo) | Gt(Abs(x), oo))  # correct
True
>>> Lt(Abs(x), oo)  # correct but lucky
True

>>> x = Symbol('x', infinite=True)
>>> ~(Eq(Abs(x), oo) | Gt(Abs(x), oo))  # correct
False
>>> Lt(Abs(x), oo)  # wrong
True
>>> Ge(Abs(x), oo)  # also wrong
False
```
