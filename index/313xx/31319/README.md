# 31319: matrices.expressions: CompanionMatrix does not evaluate Trace and Determinant

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31319](https://github.com/sympy/sympy/issues/31319) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-25 |
| **Updated** | 2026-11-25 |

## Body

### Problem Description

In `sympy.matrices.expressions.companion`, `CompanionMatrix` does not implement `_eval_trace()` or `_eval_determinant()`, leaving basic algebraic reductions for trace and determinant unevaluated.

For a monic polynomial `p(x) = x^n + a_{n-1}*x^{n-1} + ... + a_1*x + a_0`, the companion matrix `C(p)` has characteristic polynomial `p(lambda)`. By standard linear algebra identities:
1. `Trace(C(p)) = -a_{n-1}`
2. `det(C(p)) = (-1)^n * a_0`

Currently, calling `.doit()` on `Trace` or `Determinant` of a `CompanionMatrix` returns unevaluated expressions.

### Example / Minimal Reproducible Example

```python
from sympy import Symbol, Poly, Trace, Determinant
from sympy.matrices.expressions.companion import CompanionMatrix

x = Symbol('x')
p = Poly(x**3 + 2*x**2 + 3*x + 4, x)
C = CompanionMatrix(p)

print(Trace(C).doit())
# Actual: Trace(CompanionMatrix(Poly(x**3 + 2*x**2 + 3*x + 4, x, domain='ZZ')))
# Expected: -2

print(Determinant(C).doit())
# Actual: Determinant(CompanionMatrix(Poly(x**3 + 2*x**2 + 3*x + 4, x, domain='ZZ')))
# Expected: -4 (since (-1)**3 * 4 = -4)
```

### Proposed Solution

Implement `_eval_trace()` and `_eval_determinant()` in `CompanionMatrix`:
- `_eval_trace`: returns `-poly.all_coeffs()[1]` when `deg(p) >= 1` (or `S.Zero` if `deg(p) == 0`).
- `_eval_determinant`: returns `(-1)**n * poly.all_coeffs()[-1]`, where `n = deg(p)`.
