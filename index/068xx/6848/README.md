# 6848: Some doctests are using the unicode printer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6848](https://github.com/sympy/sympy/issues/6848) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2013-04-14 |
| **Updated** | 2021-11-19 |

## Body

See https://github.com/sympy/sympy/pull/1969#issuecomment-16326861 . The failures are due to the doctester using unicode output instead of ascii output for some reason. It only happens in those two configurations.


Original issue for #6848: http://code.google.com/p/sympy/issues/detail?id=3749
Original author: https://code.google.com/u/asmeurer@gmail.com/

