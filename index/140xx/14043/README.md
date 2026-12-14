# 14043: integrate(cos(x)/(x**2+1), (x, 0, oo)) results in a too complicated answer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14043](https://github.com/sympy/sympy/issues/14043) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-01-30 |
| **Updated** | 2019-02-27 |

## Body

The integral evaluates to pi/2*e

`>>> integrate(cos(x)/(x**2+1), (x, 0, oo))`
`sqrt(pi)*(-sqrt(pi)*sinh(1) + sqrt(pi)*cosh(1))/2`
