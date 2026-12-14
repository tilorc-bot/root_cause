# 19816: Domain.log is not working properly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19816](https://github.com/sympy/sympy/issues/19816) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-07-22 |
| **Updated** | 2020-07-22 |

## Body

I've been looking for ways to compute the integer valued solutions of `(-2)^x = -8`, and seen `Domain.log`, But I see plenty of them are either not implemented or working properly (e.g. `ZZ.log(ZZ(3), ZZ(2))` gives the rounded value after floating point computation)

