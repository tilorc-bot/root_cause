# 19709: C89CodePrinter._print_Pow should use literal_suffix for 1.0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19709](https://github.com/sympy/sympy/issues/19709) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2020-07-05 |
| **Updated** | 2020-07-11 |

## Body

All literals should use the literal_suffix. This will change the behaviour if either the function suffix or the literal suffix have been changed.
