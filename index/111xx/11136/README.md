# 11136: Probability: rewrite as Probability

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11136](https://github.com/sympy/sympy/issues/11136) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2016-05-19 |
| **Updated** | 2020-07-03 |

## Body

Allow to rewrite symbolic probability expressions as probability.

Should distinguish two cases:
- continous RV ===> integral ... P(x) dx
- discrete and finite RV ===> sum ... P(x) 

Possibly: give an option to use `DiracDelta` and integral for the discrete case.

