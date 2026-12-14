# 22569: simplify, factor, etc do not work on Matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22569](https://github.com/sympy/sympy/issues/22569) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2021-11-30 |
| **Updated** | 2022-01-10 |

## Body

Expected behavior:
Matrix should behave like an expression, having methods `.simplify()`, `.factor()`, etc. Calling this should apply the method on each element of the matrix.

Current behavior:
Calling `Matrix.simplify()` etc. returns `None` instead of the simplified Matrix, and the simplification is not applied element-wise.
