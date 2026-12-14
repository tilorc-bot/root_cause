# 18718: Reparametrization and KL Divergence

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18718](https://github.com/sympy/sympy/issues/18718) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-02-24 |
| **Updated** | 2024-10-09 |

## Body

AFAIK, the following features aren't available right now in `sympy.stats`,

1. Kullback–Leibler divergence - https://en.wikipedia.org/wiki/Kullback%E2%80%93Leibler_divergence
2. Reparametrizing one distribution in terms of another - Read section 2.4 of https://arxiv.org/pdf/1312.6114.pdf or 3.1 of https://arxiv.org/pdf/1505.05424.pdf. Though this is related to neural networks but may be symbolically it should be possible to find the deterministic function `t`. This second task is not as necessary because it isn't there in any other CAS. We need to think more about it how it can be helpful to a CAS.
