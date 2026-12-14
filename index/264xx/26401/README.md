# 26401: WedgeProduct giving wrong output

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26401](https://github.com/sympy/sympy/issues/26401) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-25 |
| **Updated** | 2024-04-04 |

## Body

### Details
This is regarding the question arose in sympy mailing-list, 
```
from sympy.diffgeom import WedgeProduct
from sympy.diffgeom.rn import R2_r

e_x,e_y = R2_r.base_vectors()
dx,dy = R2_r.base_oneforms()
print(WedgeProduct(dx, dy)(e_x, e_y, 2*e_x))
```

This outputs -2 as the answer. Clarify the solution.
