# 21838: Deprecation of `calculate_series` of `gruntz`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21838](https://github.com/sympy/sympy/issues/21838) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `series` |
| **Opened** | 2021-08-07 |
| **Updated** | 2021-08-09 |

## Body

The `calculate_series` method of `gruntz.py` is being deprecated in #21837. Simply calling `series()` with `n=1` suffices instead, and the method was fragile and used to fail often, so it is being removed.

Alternatively, if only the first term of the series expansion is desired, `as_leading_term` may also be used.

This is also the deprecation removal tracking issue.
