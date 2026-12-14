# 8834: methods not defined for Or and friends

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8834](https://github.com/sympy/sympy/issues/8834) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2015-01-16 |
| **Updated** | 2021-11-14 |

## Body

Formerly (issue #7158), simplification of an integral identified that Or did not have `.as_numer_denom` defined. Simplification of that integral no longer gives that error but the problem is still potentially there. This issue is just documenting that issue; I have not researched whether the issue has been worked around or not.

