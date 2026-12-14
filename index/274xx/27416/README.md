# 27416: stringify_expr subscript with parentheses

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27416](https://github.com/sympy/sympy/issues/27416) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-12-30 |
| **Updated** | 2024-12-31 |

## Body

`stringify_expr('x_1')` returns `Symbol ('x_1')`.

But `stringify_expr('x_(1)')` returns `Symbol ('x_' )*(Integer (1 ))`. How to make it return `Symbol ('x_1')`?

I don't know whether it is a bug so post it here.
