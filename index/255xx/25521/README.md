# 25521: integrate raises HeuristicGCDFailed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25521](https://github.com/sympy/sympy/issues/25521) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-15 |
| **Updated** | 2023-08-15 |

## Body

`(k/(s*(k + s**2 + 2*s))).integrate(s)` raises `HeuristicGCDFailed`.
