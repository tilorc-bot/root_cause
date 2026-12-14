# 30783: stats: Gompertz moment generating function has a sign error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30783](https://github.com/sympy/sympy/issues/30783) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-20 |
| **Updated** | 2026-10-20 |

## Body

The moment generating function of `Gompertz` in `sympy/stats/crv_types.py` uses `expint(t/b, eta)` where it must be `expint(-t/b, eta)` (the sign of the `expint` order is flipped).

Reproducer:

```python
>>> from sympy.stats import Gompertz, E
>>> from sympy import N
>>> N(E(Gompertz('X', 1, 2)))
-0.361328616888223   # wrong sign; true mean is +0.361328616888223
```

The true mean computed by numerical quadrature of `x*pdf` over `[0, oo)` is `+0.361328616888223`. The corrected MGF `eta*exp(eta)*expint(-t/b, eta)` matches numerical quadrature of `exp(t*x)*pdf` at multiple points (e.g. M(0.5) = 1.21068461464403 for b=1, eta=2) and its derivative at 0 gives the correct mean. `M(0) == 1` holds for both signs, which is presumably why the error went unnoticed.

The tests in `sympy/stats/tests/test_continuous_rv.py` (`test_moment_generating_function`) codify the wrong sign and need correcting as well.

(This issue report was written by an AI coding assistant; the formulas were verified numerically against mpmath quadrature.)
