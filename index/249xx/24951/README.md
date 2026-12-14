# 24951: Problem with lambdify when used from reticulate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24951](https://github.com/sympy/sympy/issues/24951) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-03-21 |
| **Updated** | 2023-03-21 |

## Body

When `lambdify` is called from R's `reticulate` package, a strange problem appears. @t-kalinowski gave a detailed analysis here: https://github.com/rstudio/reticulate/issues/1356.
