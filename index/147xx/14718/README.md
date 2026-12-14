# 14718: Leading underscores and `latex()`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14718](https://github.com/sympy/sympy/issues/14718) |
| **State** | open |
| **Labels** | `Easy to Fix`, `printing` |
| **Opened** | 2018-05-15 |
| **Updated** | 2026-02-20 |

## Body

A symbol that starts or ends with an underscore will not have that underscore escaped when converting to LaTeX with the `sympy.latex` function, breaking the syntax. For example:
```python
>>> latex(2 * Symbol('_x'))
'2 _x'
```
This is confusing, given how some functions generate underscore-prefixed symbols to avoid name collisions:
```python
>>> minpoly(Symbol('x'))
_x - x
```
