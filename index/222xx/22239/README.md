# 22239: test that function with interactive code examples has an EXAMPLES header

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22239](https://github.com/sympy/sympy/issues/22239) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2021-10-08 |
| **Updated** | 2021-10-08 |

## Body

* I just happened to notice that a function with no EXAMPLES header did not have its docstring code examples checked. (It also didn't have any preceding text so I am not sure which condition lead to the code being skipped. This is something we should check for in the code tests: that if a function has examples it has whatever header it needs to make sure the tests get run.

* I also recently fixed some uses of `unchanged` which did not have an `assert` before them; that is something else that could be checked: that use of `unchanged` is preceded by `assert`.
