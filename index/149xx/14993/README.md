# 14993: assumptions fail on simple Q.Positive expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14993](https://github.com/sympy/sympy/issues/14993) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2018-07-30 |
| **Updated** | 2020-12-25 |

## Body

sympy1.2: ask(Q.positive(-x-1), Q.positive(x)) returns None
This used to work (return False) on sympy 1.0

