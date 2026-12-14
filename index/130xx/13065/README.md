# 13065: Integrating a expression exceeds maximum recursion depth

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13065](https://github.com/sympy/sympy/issues/13065) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-07-28 |
| **Updated** | 2019-03-05 |

## Body

integrate(abs(x + pi / 10) + x / 2 - x**2,(x,-2,2)) gives a RecursionError
