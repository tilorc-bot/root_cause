# 10104: DiscreteUniformDistribution(1) does not raise Error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10104](https://github.com/sympy/sympy/issues/10104) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2015-11-03 |
| **Updated** | 2019-03-20 |

## Body

```
>>> from sympy.stats.frv_types import DiscreteUniformDistribution
>>> X = DiscreteUniformDistribution(1)      # this should not work
>>> Y = DiscreteUniformDistribution(2, 1)   # this should not work
>>> Z = DiscreteUniformDistribution(1, 2)
>>> Z.pdf(Matrix([0, 0, 0]))
0         # this should raise ValueError instead of zero
```

[Link to Wikipedia Article](https://en.wikipedia.org/wiki/Uniform_distribution_%28discrete%29)
@jksuom Can you please verify the validity of issue.

