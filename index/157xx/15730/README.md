# 15730: Unable to integrate sqrt(1+sin(x))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15730](https://github.com/sympy/sympy/issues/15730) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2019-01-04 |
| **Updated** | 2021-12-12 |

## Body

`from sympy import *`
`x, y, z, t = symbols('x y z t') `

Now 

`integrate(sqrt(1+sin(x)),x)` gives me back what I put in. 


