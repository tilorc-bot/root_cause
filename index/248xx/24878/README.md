# 24878: use of `==` in tests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24878](https://github.com/sympy/sympy/issues/24878) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2023-03-07 |
| **Updated** | 2023-03-13 |

## Body

In #24771 there is some work to clean up tests. For linting and clarity purposes, tests like `assert a==b` could be passed to a function `test_eq(a, b): return a==b` so there would be only one place that uses `==` in a way that is intentionally testing the use of `==`. The docstring of that function could then tell when to use this function, why it is necessary, and add any linting directives as necessary -- in one place.
