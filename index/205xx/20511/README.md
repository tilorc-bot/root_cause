# 20511: Re-write rules for probability distributions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20511](https://github.com/sympy/sympy/issues/20511) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-11-30 |
| **Updated** | 2020-12-13 |

## Body

There should also be rewrite rules e.g.:
```python
>>> LogNormalDistribution(0, 1).rewrite(NormalDistribution)
TransformedDistribution(exp(x), (x, NormalDistribution(0, 1)))
```

_Originally posted by @oscarbenjamin in https://github.com/sympy/sympy/issues/20079#issuecomment-697437856_

The above is just an example. The first step should be discuss the API design(using some fake examples of I/O) of such re-write rules like should it be done through RVs or their underlying distributions.
