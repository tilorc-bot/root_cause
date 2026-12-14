# 7153: Add option to Unicode printer to disable combining accents

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7153](https://github.com/sympy/sympy/issues/7153) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2013-10-17 |
| **Updated** | 2020-07-06 |

## Body


https://github.com/sympy/sympy/pull/2488 added the ability to write something like Symbol('xdot') and have it print as ẋ. It uses the combining abilities of Unicode, but they don't always work so well for ASCII. Also, sometimes, you might want to create a symbol with a name that happens to look like an accent. 

So there should be some option to the printer to disable it. One could then use issue #6711 to disable it with the automatic printing.

Original issue for #7153: http://code.google.com/p/sympy/issues/detail?id=4054
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #6711

