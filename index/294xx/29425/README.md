# 29425: Update the test test_eigen_vects in test_eigen.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29425](https://github.com/sympy/sympy/issues/29425) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2026-03-16 |
| **Updated** | 2026-03-17 |

## Body

https://github.com/sympy/sympy/blob/d780c8bd9d0593dc451b9d8e2f1b537eaf916273/sympy/matrices/tests/test_eigen.py#L162-L170

The `XFAIL` is not needed here as it is the expected behaviour  and  `NotImplementedError` is also not needed.

see gh-5292
