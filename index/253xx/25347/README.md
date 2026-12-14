# 25347: Printing Improvement: Is it possible to print an expression in specific order of a variable.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25347](https://github.com/sympy/sympy/issues/25347) |
| **State** | open |
| **Labels** | `GSoC`, `printing` |
| **Opened** | 2023-07-10 |
| **Updated** | 2026-12-08 |

## Body

I am opening this issue for a potential improvement in printing Transfer Functions.
I would like to add this but I'm not well versed with the printing module.
```
from sympy import *
from sympy.physics.control import *
s,k,p = symbols('s k p')
tf= TransferFunction(s**2 +p**2 + s + 10 ,s + k**3 + p,s)

pprint(tf)
 2    2         
p  + s  + s + 10
────────────────
    3        4
   k  + p + s  
```

Instead I would like to have the expression in descending orders of powers of s (the complex variable of the system).

```
 2         2         
s  + s  + p + 10
────────────────
    4   3           
   s + k  + p
```
