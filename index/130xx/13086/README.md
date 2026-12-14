# 13086: Could not integrate simple odd function which has sin(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13086](https://github.com/sympy/sympy/issues/13086) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-08-04 |
| **Updated** | 2019-03-05 |

## Body

I tried to integrate the odd function: `x**3*sin(x)**2/(x**4 + 2*x**2 + 1)` ,my code was `integrate((x**3*sin(x)*sin(x))/(x**4+2*x**2+1),(x,-4,4))`，and it failded to solve it.Its' result is simply 0.
And I tried `integrate((x**3)/(x**4+2*x**2+1),(x,-4,4))`, it worked.
