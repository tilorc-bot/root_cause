# 9890: sqrt and conjugate are not commuting!!!!

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9890](https://github.com/sympy/sympy/issues/9890) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2015-09-03 |
| **Updated** | 2019-03-20 |

## Body

sympy sqrt and conjuagte are not commuting for symbols....

import sympy as sm
a = sm.Symbol('a')
sm.sqrt(a \* sm.conjugate(a)) == sm.conjugate(sm.sqrt(a\* conjugate(a)))
False

They are not even cancelling each other...

