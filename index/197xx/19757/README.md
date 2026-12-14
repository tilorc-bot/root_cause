# 19757: Is there equivalent for rationalizing cube root?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19757](https://github.com/sympy/sympy/issues/19757) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-07-13 |
| **Updated** | 2020-07-15 |

## Body

`radsimp` doesn't work on cube roots. Is there a function to rewrite `1/(x**(1/3)+y**(1/3))` as `(x**(2/3)-(xy)**(1/3)+y**(2/3))/(x+y)`?
