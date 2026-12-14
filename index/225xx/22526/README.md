# 22526: run `bare_expr` tests in test_code_quality tests last

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22526](https://github.com/sympy/sympy/issues/22526) |
| **State** | open |
| **Labels** | `CI`, `Code quality`, `Testing`, `Uncategorised` |
| **Opened** | 2021-11-19 |
| **Updated** | 2021-11-19 |

## Body

`ast` work when there are no problems with the code. If there are errors in the code, the offending line is displayed by "unknown" is shown for the filename -- it would be better to run these tests after the others which (maybe) can show where syntax errors are first.
