# 19629: Integral does not work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19629](https://github.com/sympy/sympy/issues/19629) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-06-24 |
| **Updated** | 2020-06-28 |

## Body

`from sympy import *`
 `x = symbols("x")`
`expres = asin(2*x/(1+x**2))`
`expres.integrate(x)`
`Integral(asin(2*x/(x**2 + 1)), x)` 
**Then it would wait  for about 5 min and returns the same function. **
