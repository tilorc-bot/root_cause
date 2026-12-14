# 14065: integrate(x**2/cosh(x), (x, 0, oo)) can not be calculated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14065](https://github.com/sympy/sympy/issues/14065) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-02-02 |
| **Updated** | 2019-02-27 |

## Body

The result is pi**3/8

`>>> integrate(x**2/cosh(x), (x, 0, oo))`
`Integral(x**2/cosh(x), (x, 0, oo))`
