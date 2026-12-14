# 22478: zoo.is_Number -> False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22478](https://github.com/sympy/sympy/issues/22478) |
| **State** | open |
| **Labels** | `core.numbers` |
| **Opened** | 2021-11-12 |
| **Updated** | 2021-11-13 |

## Body

Given that `nan.is_Number is True` and `oo.is_Number` is True, should `zoo.is_Number` be True, too?
