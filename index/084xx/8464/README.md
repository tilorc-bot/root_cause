# 8464: code quality: check that all API are consistent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8464](https://github.com/sympy/sympy/issues/8464) |
| **State** | open |
| **Labels** | `Maintainability` |
| **Opened** | 2014-11-17 |
| **Updated** | 2026-01-21 |

## Body

Often, a method written for Expr is also written for other classes to give special handling. Part of the code quality checking should be to see that all have a compatible API. e.g. if one has kwarg handling, they should all have it, especially if they are public methods.

