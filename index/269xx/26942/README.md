# 26942: Simplification of indexed expressions changes their meaning by deduplicating indices.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26942](https://github.com/sympy/sympy/issues/26942) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2024-08-10 |
| **Updated** | 2024-08-27 |

## Body

If I write x[i]*x[i], then by the documented rules of Indexed expressions it seems there is supposed to be an implied sum, since the index i is present twice. However this gets automatically simplified to x[i]**2, which then apparently has no contractions. By the documented rules of implied contractions, it seems that any simplification of indexed expressions should never change whether an index is present once vs more than once, since this changes where the implied sums are.

I understand that I can do Mul(...,evaluate=False) but this seems like a serious footgun, especially when it arises for something as simple as a vector norm. I would expect the simplification rules of a family of expressions to only reduce to semantically equivalent versions.

For my application it would be annoying to deal with the extra index juggling/restrictions of the Tensor library. Is there an IndexedMul of some kind?
