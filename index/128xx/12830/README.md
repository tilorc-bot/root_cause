# 12830: diffgeom: Fix nested WedgeProduct functionality and pad inputs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12830](https://github.com/sympy/sympy/issues/12830) |
| **State** | open |
| **Labels** | `diffgeom` |
| **Opened** | 2017-06-28 |
| **Updated** | 2019-03-06 |

## Body

It appears as if WedgeProduct doesn't pad missing inputs with None's whereas TensorProduct has this functionality. Since WedgeProduct is a type of TensorProduct, then we'd expect the input arguments to follow the same sort of format.

```
>>> from sympy.diffgeom.rn import R2
>>> from sympy.diffgeom import WedgeProduct
>>> H = WedgeProduct(R2.dx,R2.dy)
>>> H(R2.e_y)
0
>>> H(R2.e_y,R2.e_x)
-1
>>> H(R2.e_y).rcall(R2.e_x)
0
```

whereas the output should look like

```
>>> H(R2.e_y)
-dx
>>> H(R2.e_y,R2.e_x)
-1
>>> H(R2.e_y).rcall(R2.e_x)
-1
```

Also, it doesn't look like it correctly computes results when we nest several WedgeProducts together.

```
>>> H = WedgeProduct(WedgeProduct(R3_r.dx,R3_r.dy),R3_r.dz)
>>> J = WedgeProduct(R3_r.dx, R3_r.dy, R3_r.dz)

>>> H(R3_r.e_x,None,None)
0
>>> H(R3_r.e_x,R3_r.e_y,R3_r.e_z)
1
>>> H(R3_r.e_x).rcall(R3_r.e_y,R3_r.e_z)
1/2

>>> J(R3_r.e_x,None,None)
0
>>> J(R3_r.e_x,R3_r.e_y,R3_r.e_z)
1
>>> J(R3_r.e_x).rcall(R3_r.e_y,R3_r.e_z)
1
```

I'll take on fixing this class, but might need a few pointers on how to implement these changes without destroying any of the structure already there. It seems like the inputs to WedgeProduct can be padded in the exact same way that TensorProduct does it, which should be an easy fix. The second issue might be a bit more difficult. The WedgeProduct was originally written following "Functional Differential Geometry" by Sussman and Wisdom.
