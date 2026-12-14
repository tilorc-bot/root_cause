# 14066: integrate(x/(exp(2*pi*x)-1), (x, 0, oo)) can not be calculated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14066](https://github.com/sympy/sympy/issues/14066) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-02-02 |
| **Updated** | 2019-02-27 |

## Body

The result is 1/24

`>>> integrate(x/(exp(2*pi*x)-1), (x, 0, oo))`
`Integral(x/((exp(pi*x) - 1)*(exp(pi*x) + 1)), (x, 0, oo))`

Wolfram alpha can't do it either
