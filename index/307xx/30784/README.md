# 30784: stats: LogitNormal cdf is not capped to its (0, 1) support

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30784](https://github.com/sympy/sympy/issues/30784) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-20 |
| **Updated** | 2026-10-20 |

## Body

`LogitNormalDistribution._cdf` in `sympy/stats/crv_types.py` returns the raw `erf` formula with no support capping even though the distribution's set is `Interval.open(0, 1)`.

Reproducer:

```python
>>> from sympy.stats import LogitNormal, cdf
>>> X = LogitNormal('X', 1, 2)
>>> cdf(X)(2)    # should be 1
1/2 + erf(sqrt(2)*(-1 + log(2) + I*pi)/4)/2   # == 15.163 - 4.632*I
>>> cdf(X)(-1)   # should be 0
1/2 + erf(sqrt(2)*(-1 - log(2) + I*pi)/4)/2   # == -14.163 - 4.632*I
```

Inside `(0, 1)` the formula matches `norm.cdf(logit(x))` exactly, so the fix is to wrap it in a `Piecewise` like the sibling distributions (e.g. `Uniform`, `Kumaraswamy`):

```python
Piecewise((0, x <= 0), (formula, x < 1), (1, True))
```

(This issue report was written by an AI coding assistant.)
