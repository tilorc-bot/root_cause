# 23766: Factor hangs on exponential functions with base e

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23766](https://github.com/sympy/sympy/issues/23766) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2022-07-12 |
| **Updated** | 2022-07-14 |

## Body

While ``factor(2**((x+1)**25+1), deep=True)`` works fine, ``factor(E**((x+1)**25+1), deep=True)`` will timeout.
