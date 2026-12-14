# 21788: evalf issue

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21788](https://github.com/sympy/sympy/issues/21788) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-07-27 |
| **Updated** | 2021-07-31 |

## Body

I don't understand how evalf is working.
`sqrt(10101).evalf(n=4)` gives 100.5. How to make it output the result precisely to 4 digits after the dot?
