# 31256: marginal_distribution uses the wrong coordinate for a 3D normal

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31256](https://github.com/sympy/sympy/issues/31256) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-22 |
| **Updated** | 2026-11-22 |

## Body

For a three-dimensional multivariate normal, `marginal_distribution(X, X[2])` returns the marginal of the second coordinate.

```python
>>> from sympy import diag
>>> from sympy.stats import MultivariateNormal, marginal_distribution
>>> X = MultivariateNormal("X", [0, 0, 0], diag(1, 1, 4))
>>> marginal_distribution(X, X[2])(0)
sqrt(2)/(2*sqrt(pi))
```

The expected result is `sqrt(2)/(4*sqrt(pi))`. The third coordinate has variance `4`, so its standard deviation is `2`. Direct integration of the joint density over the first two coordinates confirms this value.

The code deletes rows and columns in ascending index order. After deleting index `0`, index `1` refers to the original third coordinate, so the next deletion removes it. 

Reproduced on SymPy 1.14.0 and `master` at `6e759c5`.
