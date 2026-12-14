# 8317: product(-2, (n, 1, oo)) is oo + oo*I

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8317](https://github.com/sympy/sympy/issues/8317) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2014-10-26 |
| **Updated** | 2019-03-24 |

## Body

This issue is, perhaps, related to #8301, and some related discussion appears in #8304.

It is not agreed whether `product(-1, (n, 1, oo))` should return `nan` or raise an exception (as the sum does not converge). However, `product(-2, (n, 1, oo))` should probably do the same, as it does not converge as well. Instead, it returns `oo + oo*I`, which is perhaps a wanted result, but if so, I don't understand why.

