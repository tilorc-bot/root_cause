# 9859: [diffgeom] Trouble with base_oneform for non cartesian coordinates system

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9859](https://github.com/sympy/sympy/issues/9859) |
| **State** | open |
| **Labels** | `diffgeom` |
| **Opened** | 2015-08-25 |
| **Updated** | 2019-03-20 |

## Body

I was trying to perform some computation on fields defined in cylindrical coordinates when I got caught by this puzzling behaviour. 

``` python
from sympy.diffgeom import *
from sympy.diffgeom.rn import R2_p
print(R2_p.dtheta(R2_p.e_r))
```

gives 0 which is wrong as de_r/dtheta should be e_theta.
I may have confused by the documentation but it seems to it does not account for the change in the base vectors depending on the coordinates.

