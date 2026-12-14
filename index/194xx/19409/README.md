# 19409: Avoid expand in cancel

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19409](https://github.com/sympy/sympy/issues/19409) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-05-23 |
| **Updated** | 2020-05-23 |

## Body

Is it possible to avoid the following behavior in `cancel`?
`bottom_up((-x + atan(x))**2, cancel)` gives `x**2 - 2*x*atan(x) + atan(x)**2`. I want to leave it unchanged.
