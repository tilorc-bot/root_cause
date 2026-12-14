# 23822: nsimplify behaves strangely if given a string

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23822](https://github.com/sympy/sympy/issues/23822) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2022-07-23 |
| **Updated** | 2026-01-08 |

## Body

nsimplify("3") returns 3 as you would expect. But nsimplify("4678") returns a complicated fraction. Why is this?


Adding rational=True resolves the problem. Similarly, if you omit the quotes there is no problem.
