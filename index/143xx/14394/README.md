# 14394: Integral of 1/(a**2*cos(x)**2+b**2*sin(x)**2) hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14394](https://github.com/sympy/sympy/issues/14394) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-03-05 |
| **Updated** | 2018-03-06 |

## Body

`integrate(1/(a**2*cos(x)**2+b**2*sin(x)**2),(x,0,pi))` hangs. `a,b` are some constants.
