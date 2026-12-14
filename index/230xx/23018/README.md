# 23018: don't use minpoly in assumption system

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23018](https://github.com/sympy/sympy/issues/23018) |
| **State** | open |
| **Labels** | `Performance`, `assumptions` |
| **Opened** | 2022-02-05 |
| **Updated** | 2022-02-17 |

## Body

from #22889 comment: The minimal_polynomial function can be extremely expensive so it should not be used as part of the assumptions system
