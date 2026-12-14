# 21843: Deprecation of `compute_leading_term`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21843](https://github.com/sympy/sympy/issues/21843) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `series` |
| **Opened** | 2021-08-09 |
| **Updated** | 2021-08-09 |

## Body

The `compute_leading_term` method is being deprecated in #21837. `as_leading_term` can be used instead.

The individual `_eval_as_leading_term` methods are quite cheap, some of them involve a call to `limit`, but that is generally on trivial args and would not take much time. `compute_leading_term` calculates series first (which itself would be relatively expensive if the arg of the function is not trivial), and then calls `as_leading_term`.
The possible simplification of the argument of the function to its series expansion (which itself could be slow in the same cases `_eval_as_leading_term` is slow due to the `limit` call), does not give any visible speed improvements over directly calling `as_leading_term`, so this method is no longer needed. It was used at 2 places in the codebase, which have been changed.

This is also the deprecation removal tracking issue.
