# 14074: integrate(log(sin(x)), (x, 0, pi/2)) can not be calculated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14074](https://github.com/sympy/sympy/issues/14074) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2018-02-04 |
| **Updated** | 2019-08-05 |

## Body

The result is `-pi*log(2)/2`

`>>> integrate(log(sin(x)), (x, 0, pi/2))`
`Integral(log(sin(x)), (x, 0, pi/2))`

