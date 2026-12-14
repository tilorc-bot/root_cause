# 26045: diophantine should recognize that `x**n+y**n-z**n` has no solution for `n>2`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26045](https://github.com/sympy/sympy/issues/26045) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2024-01-05 |
| **Updated** | 2024-01-31 |

## Body

The only solution for `n>2` is when either `x` or `y` is 0.

Recognizing more complicated versions of the same, like `x**n - (x + a)**n + y**n`, would be more involved but at least the simple version could have something other than a NotImplementedError reported.
