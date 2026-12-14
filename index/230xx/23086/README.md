# 23086: Incorrect result of simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23086](https://github.com/sympy/sympy/issues/23086) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2022-02-16 |
| **Updated** | 2022-02-17 |

## Body

`simplify(180*acos(S.One*7823207/7823209)/pi)` returns `0`, but the value of the expression is approximately `0.04`
