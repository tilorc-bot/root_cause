# 20948: _parse_expr fails on more than 2 functions applications

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20948](https://github.com/sympy/sympy/issues/20948) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2021-02-12 |
| **Updated** | 2021-02-13 |

## Body

`parse_expr('sin cos 5x +tan x')` works but `parse_expr(sin cos cot 5x + tanx)` doesn't.
