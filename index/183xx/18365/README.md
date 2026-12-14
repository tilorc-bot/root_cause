# 18365: Bug in subs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18365](https://github.com/sympy/sympy/issues/18365) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-01-17 |
| **Updated** | 2020-01-18 |

## Body

`(x*(x**2 + 1 - 1/x**2)).xreplace({x: 0})` gives, as expected, `NaN`. Why does `(x*(x**2 + y - 1/x**2)).xreplace({x: 0})` give `0`? Same with `subs`.
