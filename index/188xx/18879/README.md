# 18879: More Kronecker Delta simplification based on evaluation identity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18879](https://github.com/sympy/sympy/issues/18879) |
| **State** | open |
| **Labels** | `functions`, `simplify` |
| **Opened** | 2020-03-16 |
| **Updated** | 2020-03-30 |

## Body

Some kronecker delta simplification was already implemented in #17215
But I think that sympy lacks a lot of identities like 
`KroneckerDelta(n, 0) * cos(n) == KroneckerDelta(n, 0)`,
`KroneckerDelta(n, 2) * binomial(n, 2) == KroneckerDelta(n, 2)`.

I would suggest that the evaluation of the function at the specified point of Kronecker delta can generalize the simplification in #17215. But let's see if this works without much difficulty.
