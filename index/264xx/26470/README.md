# 26470: MultivariateBetaDistribution has incorrect support

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26470](https://github.com/sympy/sympy/issues/26470) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2024-04-05 |
| **Updated** | 2024-04-06 |

## Body

The MultivariateBetaDistribution (aka Dirichlet distribution) is currently defined with the support being the unit hypercube `Interval(0, 1)**k`, while the support should be the simplex (the sum of the coordinates is 1). This leads to expectation and variance to be calculated incorrectly. Consider a flat MultivariateBeta distribution, where the expectation of a single entry should be 1/3, and the sum should be always be 1, but in sympy the following happens instead:
```python
>>> from sympy.stats import MultivariateBeta, E
>>> X = MultivariateBeta('X', [1, 1, 1])
>>> E(X[0])
1
>>> E(X[0]+X[1]+X[2])
3
```
