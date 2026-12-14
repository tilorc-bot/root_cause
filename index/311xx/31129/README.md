# 31129: calculus: AccumBounds with negative even powers on intervals containing 0 incorrectly sets lower bound to 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31129](https://github.com/sympy/sympy/issues/31129) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-16 |
| **Updated** | 2026-11-16 |

## Body

### Problem Description

When an `AccumBounds` interval contains `0` in its interior (i.e. `self.min < 0 < self.max`) and is raised to an even negative integer power (such as `-2`, `-4`, etc.), `AccumBounds.__pow__` returns `AccumBounds(0, oo)`.

However, for any real $x \in [a, b] \setminus \{0\}$, if $k = -2m$ ($m \in \mathbb{Z}^+$), we have:
$$|x| \le \max(|a|, |b|) \implies x^{2m} \le \max(|a|, |b|)^{2m} \implies x^{-2m} \ge \frac{1}{\max(|a|, |b|)^{2m}} = \min(a^k, b^k) > 0$$

As $x \to 0$, $x^k \to +\infty$. Therefore, the exact set of accumulated values taken by $x^k$ on $[a, b] \setminus \{0\}$ is $[\min(a^k, b^k), \infty)$.

Returning `0` as the infimum is incorrect: the value $0$ (and any value in $[0, \min(a^k, b^k))$) is strictly unachievable. This causes membership tests to erroneously return `True` (e.g. `0 in (AccumBounds(-1, 2)**-2)` is `True`) and propagates into incorrect limit evaluations like `limit(sin(1/x)**-2, x, 0)` returning `AccumBounds(0, oo)` instead of `AccumBounds(1, oo)`.

### Minimal Reproducible Example

```python
from sympy import AccumBounds, S, limit, sin, Symbol

# Range for x in [-1, 2] \ {0} of x**(-2) is [1/4, oo)
b = AccumBounds(-1, 2)**-2
print("b:", b)
# Actual output:   AccumBounds(0, oo)
# Expected output: AccumBounds(1/4, oo)

# Erroneous membership
print("0 in b:", 0 in b)
# Actual:   True
# Expected: False

print("1/10 in b:", S(1)/10 in b)
# Actual:   True
# Expected: False

# Impact on limits
x = Symbol('x')
print("limit:", limit(sin(1/x)**-2, x, 0))
# Actual:   AccumBounds(0, oo)
# Expected: AccumBounds(1, oo)
```

### Root Cause

In `sympy/calculus/accumulationbounds.py` (lines 521–527):

```python
if other % 2 == 0:
    if other.is_extended_negative:
        if self.min.is_zero:
            return AccumBounds(self.max**other, oo)
        if self.max.is_zero:
            return AccumBounds(self.min**other, oo)
        return (1/self)**(-other)
    return AccumBounds(
        S.Zero, Max(self.min**other, self.max**other))
```

When `self.min < 0` and `self.max > 0`, it computes `(1/self)**(-other)`.
1. `1 / AccumBounds(-1, 2)` returns `AccumBounds(-oo, oo)` (because $0 \in [-1, 2]$).
2. Then `AccumBounds(-oo, oo) ** 2` is evaluated with `other = 2` (a positive even integer), which triggers line 528:
   `return AccumBounds(S.Zero, Max(self.min**other, self.max**other))` -> `AccumBounds(0, oo)`.

The lower bound is lost because the inversion `1/self` produces `(-oo, oo)`, discarding the fact that $|x|$ is bounded above by $\max(|a|, |b|)$.

### Proposed Solution

For an even negative integer exponent `other` where `self.min < 0 < self.max`:
```python
if other % 2 == 0:
    if other.is_extended_negative:
        if self.min.is_zero:
            return AccumBounds(self.max**other, oo)
        if self.max.is_zero:
            return AccumBounds(self.min**other, oo)
        return AccumBounds(Min(self.min**other, self.max**other), oo)
    return AccumBounds(
        S.Zero, Max(self.min**other, self.max**other))
```

