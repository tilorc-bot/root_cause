# 30619: (a**b).is_extended_real wrongly gives True when b is extended real

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30619](https://github.com/sympy/sympy/issues/30619) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions` |
| **Opened** | 2026-09-29 |
| **Updated** | 2026-10-02 |

## Body

 Closely related:
- https://github.com/sympy/sympy/issues/21560
---
```python
from sympy import Symbol, symbols, Q, ask, oo, S

a = Symbol('a', positive=True)
b = Symbol('b', extended_real=True)
print((a**b).is_extended_real)          # True
print((a**b).is_extended_nonnegative)   # True

print((a**b).subs({a: 1, b: oo}))      # nan
print(S.One**S.Infinity)                # nan
```

The new assumptions have the same problem:
```python
x, y = symbols('x y')
ask(Q.extended_real(x**y), Q.positive(x) & Q.extended_real(y))   # True
```
