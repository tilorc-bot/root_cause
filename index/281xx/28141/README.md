# 28141: exp(x) where x is an extended_real has is_zero=False even though exp(-Inf)=0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28141](https://github.com/sympy/sympy/issues/28141) |
| **State** | open |
| **Labels** | `assumptions`, `functions` |
| **Opened** | 2025-06-13 |
| **Updated** | 2025-06-13 |

## Body

From my understanding, the extended_real assumption includes reals and infinite values. So exp(x) for an extended real cannot assume that it is always positive since exp(-Inf)=0.

I unfortunately don't know the assumption system well enough to fix this myself but I would be happy to submit a PR if somebody has a pointer in the right direction.
