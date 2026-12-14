# 28052: Should Set.__contains__ simplify the expression?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28052](https://github.com/sympy/sympy/issues/28052) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2025-05-08 |
| **Updated** | 2025-05-08 |

## Body

Sympy 1.14.0, this raises:

```python
from sympy import *

x = Symbol('x', nonnegative=True)
x / sqrt(2) in Interval(0, x)
```

... because the contains expression returned by `Interval._contains` is not a boolean:

```
TypeError: did not evaluate to a bool: sqrt(2)*x/2 <= x
```

But simplifying the expression works: this is `True`:

```python
simplify(Interval(0, x).contains(x / sqrt(2)))
```

Should `Interval.__contains__` automatically simplify the expression when it doesn't directly resolve to a boolean?

### How did I bump into this

I bumped into this trying trying to compute the maximum of the acceleration in the "minimum jerk trajectory" problem:

```
t = Symbol('t')
T = Symbol('T', nonnegative=True)
tau = t/T
x = (10*tau**3 - 15*tau**4 + 6*tau**5)
maximum(diff(x, t, 2), t, Interval(0, T))
```

... raises:

```
TypeError: did not evaluate to a bool: T*(1/2 - sqrt(3)/6) <= T
```

But adding a `simplify()` into `Set.__contains__` returns the correct result:

```
Max(0, -10*sqrt(3)*dx/(3*T**2), 10*sqrt(3)*dx/(3*T**2))
```

