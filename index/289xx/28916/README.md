# 28916: Should ElementwiseApplyFunction simplify to function call if shape of arg is (1, 1) ?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28916](https://github.com/sympy/sympy/issues/28916) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2026-01-10 |
| **Updated** | 2026-01-12 |

## Body

`ElementwiseApplyFunction` is meant to apply a function elementwise to each element of a matrix.

If the matrix has shape `(1, 1)`, this should be equivalent to the application of the function directly to the matrix itself (i.e. Taylor series corresponds to elementwise function application).

WARNING: do not use AI on this issue.
