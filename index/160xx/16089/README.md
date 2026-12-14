# 16089: Using == operator in symbolic expression tests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16089](https://github.com/sympy/sympy/issues/16089) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2019-02-27 |
| **Updated** | 2019-02-27 |

## Body

```
from sympy import *

n = Symbol('n')

lhs = -3/(n**2 + 18*n)
rhs = -3/(n*(n + 18))
lhs == rhs
```
It gives `False`.
The equals operator in `Basic` objects seems like compares hash values, rather than having any mathematical validity.
And it seems like this is actually a intended design.
https://github.com/sympy/sympy/wiki/Faq#why-does-sympy-say-that-two-equal-expressions-are-unequal

However, a lot of tests in `solvers/tests/test_solver.py` are using this comparison to test out expressions, and they may give failings whenever the solver routine gets modified.
Would it be better to replace them to relational `Eq()`, and use `simplify` to compare them in more canonical way?
