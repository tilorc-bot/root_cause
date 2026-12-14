# 21315: Sum is_convergent gives incorrect result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21315](https://github.com/sympy/sympy/issues/21315) |
| **State** | open |
| **Labels** | `concrete`, `series` |
| **Opened** | 2021-04-13 |
| **Updated** | 2021-10-07 |

## Body

`Sum(1-cos(1/x), (x,1,oo)).is_convergent()` gives False, but this series is convergent.
