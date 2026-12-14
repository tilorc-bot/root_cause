# 7030: Gamma doesn't handle variable substitutions well

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7030](https://github.com/sympy/sympy/issues/7030) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Gamma`, `imported` |
| **Opened** | 2013-07-08 |
| **Updated** | 2021-11-19 |

## Body


At http://www.sympygamma.com/input/?i=%28exp%28x%29+%2F+%281+%2B+exp%282x%29%29%29.subs%28exp%28x%29%2C+u%29 Even though Gamma formats the statements correctly, when executing them it doesn't recognize that the variable is u and not x anymore. Thus, the plot, integral, series, and derivative all fail to load.

In general, Gamma needs a better way to separate handling of the user's input, what that input evaluates to, and what the variables are in the request.


Original issue for #7030: http://code.google.com/p/sympy/issues/detail?id=3931
Original author: https://code.google.com/u/112898427768461421869/
Original owner: https://code.google.com/u/112898427768461421869/

