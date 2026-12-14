# 26778: `integrate` fail to recognise diverging improper integral of singularity when the interval are variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26778](https://github.com/sympy/sympy/issues/26778) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2024-07-07 |
| **Updated** | 2024-07-07 |

## Body

Sympy version: 1.12.1
To reproduce this issue:
```
import sympy as sy
x,t = sy.symbols('x,t',real=True)
(1/x).integrate((x,-1,1)), \
(1/x).integrate((x,-t,t)).subs(t,1), \
(1/x).integrate((x,-t,t)).limit(t,0,'+')
```
Outputs:
```
(NaN, −iπ, −iπ)
```
Expected result:
```
(NaN, NaN, NaN)
```
P.S. wolfram alpha return 0 for the thrid case (limit t -> 0) without mentioning it is a principal value
