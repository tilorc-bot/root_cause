# 21350: use parentheses instead of arg printing of unevaluated Rational

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21350](https://github.com/sympy/sympy/issues/21350) |
| **State** | open |
| **Labels** | `printing`, `unevaluated` |
| **Opened** | 2021-04-18 |
| **Updated** | 2021-12-31 |

## Body

In 2d19497d3f7b56bc50dc59057ef8eb5a6690ecdc a change was made to show all args clearly in an unevaluated Mul involving Numbers so `S('-10/-5',evaluate=False)` went from printing as `(-10)/(-5)` to `1/(-5)*(-10)`. Is there any preference for keeping the arg in redundant parentheses, instead? So even `S('-10/5',evaluate=False)` would be `(-10)/(5)`.
