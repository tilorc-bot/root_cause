# 30782: stats: QuadraticU moment generating function and characteristic function are wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30782](https://github.com/sympy/sympy/issues/30782) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-20 |
| **Updated** | 2026-10-20 |

## Body

The moment generating function of `QuadraticU` in `sympy/stats/crv_types.py` is incorrect, which corrupts all quantities derived from it (`E`, `variance`, `moment`, ...).

Reproducer:

```python
>>> from sympy.stats import QuadraticU, E, variance
>>> X = QuadraticU('X', 1, 3)
>>> E(X)          # should be 2
-11
>>> variance(X)   # should be 3/5
-990
```

Root cause: `QuadraticUDistribution._moment_generating_function` has wrong polynomial coefficients and `t**2` instead of `t**3` in the denominator. `_characteristic_function` is also wrong — it contains a nonsensical double exponential `exp(I*a*t*exp(I*b*t))`.

The correct MGF obtained by symbolic integration of `exp(t*x)*pdf` over `[a, b]`:

```
3*((t**2*(a - b)**2 - 4*t*(a - b) + 8)*exp(a*t) - (t**2*(a - b)**2 + 4*t*(a - b) + 8)*exp(b*t))/(t**3*(a - b)**3)
```

verified numerically against mpmath quadrature at multiple points (e.g. MGF(0.3) = 1.8715801802 for a=1, b=3), and it yields `E(X) == (a+b)/2` and `variance(X) == 3*(b-a)**2/20` as expected. The existing tests in `sympy/stats/tests/test_continuous_rv.py` (in `test_moment_generating_function` and `test_quadratic_u`) assert the wrong formulas and need correcting as well.

(This issue report was written by an AI coding assistant; the formulas were verified numerically against mpmath quadrature.)
