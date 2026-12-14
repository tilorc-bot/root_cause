# 27474: NotImplmented Error in dsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27474](https://github.com/sympy/sympy/issues/27474) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-01-13 |
| **Updated** | 2025-01-14 |

## Body

`dsolve(-y(x) - e^(2*x)*sinh(x) - cos(2*x) + (d^2)/(dx^2)(y(x)))` raises `NotImplmentedError`. It works fine if hyperbolic sine is rewrriten in terms of exponents.
