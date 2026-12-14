# 12336: Possible Improvement In Limit 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12336](https://github.com/sympy/sympy/issues/12336) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2017-03-17 |
| **Updated** | 2022-01-31 |

## Body

Currently, `limit(((sin(x) + 1)/2)**x, x, oo)` returns `AccumBounds(0, oo)`.
Though, the answer may not be incorrect but can be improved.
The AccumulationBounds just indicates the range of values the given expression can take in calculus.
On applying limits one may observe that the expression oscillates only between `<0,1>` . Thus, the answer can be improved to `AccumBounds(0, 1)`.
