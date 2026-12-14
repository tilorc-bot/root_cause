# 31123: stats: LogLogistic expectation ignores its argument (E(X**2), variance are wrong)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31123](https://github.com/sympy/sympy/issues/31123) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-16 |
| **Updated** | 2026-11-24 |

## Body

`LogLogisticDistribution.expectation` returns the mean regardless of the expression passed in, so expectations of anything other than `X` itself (e.g. `X**2`, `log(X)`, `2*X`) are wrong:

```python
from sympy import log
from sympy.stats import E, LogLogistic, variance
X = LogLogistic("X", 1, 3)
E(X**2)      # 2*sqrt(3)*pi/9, expected 4*sqrt(3)*pi/9
E(log(X))    # 2*sqrt(3)*pi/9, expected 0
variance(X)  # 2*sqrt(3)*pi/9 ≈ 1.209, expected ≈ 0.956 (matches scipy.stats.fisk(3).var())
```

The method in `sympy/stats/crv_types.py` ignores `expr`:

```python
def expectation(self, expr, var, **kwargs):
    a, b = self.args
    return Piecewise((S.NaN, b <= 1), (pi*a/(b*sin(pi/b)), True))
```

Simply removing the override isn't enough: `E(X**2)` then becomes correct, but `variance(X)` raises `PolynomialDivisionFailed` from the integrator. One option is to use the closed-form raw moments `E[X**k] = a**k*(k*pi/b)/sin(k*pi/b)` (for `k < b`, infinite otherwise) for polynomial expressions in `X`, and fall back to the generic integration otherwise.

I noticed #30219 tried to fix this but was closed without discussion. I'd be happy to work on a PR if this approach sounds reasonable.
