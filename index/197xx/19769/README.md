# 19769: Cancel non-polynomial expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19769](https://github.com/sympy/sympy/issues/19769) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-07-14 |
| **Updated** | 2020-07-15 |

## Body

`(-h**(3/2) + h)/(2*h**(5/2)).cancel()` doesn't cancel `h`.
