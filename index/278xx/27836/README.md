# 27836: `as_set()` should require a target symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27836](https://github.com/sympy/sympy/issues/27836) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-03-27 |
| **Updated** | 2025-03-28 |

## Body

Currently `as_set()` does not support multivariate expressions. However, we should change the API so that this could be possible to add in the future.
