# 24310: RFC: exclude tests and rubi from wheel

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24310](https://github.com/sympy/sympy/issues/24310) |
| **State** | open |
| **Labels** | `RFC` |
| **Opened** | 2022-11-26 |
| **Updated** | 2022-11-26 |

## Body

As we are planning to move to pytest, it may make sense to exclude `sympy.test` and all test files from binary wheel, as they provide no value to end users and contributes to wheel size.
Also, since rubi is broken, it shouldn't be included either.
