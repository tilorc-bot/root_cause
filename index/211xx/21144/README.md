# 21144: StrPrinter with unevaluated Mul

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21144](https://github.com/sympy/sympy/issues/21144) |
| **State** | open |
| **Labels** | `printing`, `unevaluated` |
| **Opened** | 2021-03-21 |
| **Updated** | 2021-12-31 |

## Body

`str(Add(2, Mul(-1,9,evaluate=False), evaluate=False))` outputs `2+(-1)*9` instead of `2-9`. latex printer outputs it correctly.
