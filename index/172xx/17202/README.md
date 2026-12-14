# 17202: TensorProduct and WedgeProduct are lost in transformations between manifolds

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17202](https://github.com/sympy/sympy/issues/17202) |
| **State** | open |
| **Labels** | `diffgeom` |
| **Opened** | 2019-07-15 |
| **Updated** | 2019-07-15 |

## Body

In differential geometry, it's fairy common to "precompose" functions via the [pullback operation](https://en.wikipedia.org/wiki/Pullback_(differential_geometry)). So a form `x dx` pulled back along `x = y^2` and `dx = 2y dy` becomes `2 y^2 dy`. I was trying to build a generalized pullback operation built on top of `sympy.diffgeom` but ran into the issue that TensorProduct and WedgeProduct are lost when using the standard `.subs()` type of transformation. Here's a large block of code in SymPy 1.4 and Python 3.7 that reproduces the issue for a simple `x=x2` transformation:

```
from sympy.diffgeom import Manifold, Patch, CoordSystem, WedgeProduct, TensorProduct

M = Manifold('M', 4)
P = Patch('P', M)
C = CoordSystem('C', P, ['x', 'y', 'u', 'v'])

x = C.coord_functions()
D_x = C.base_vectors()
dx = C.base_oneforms()

H = x[0]*x[1] + x[2]/x[3]
pi = TensorProduct(D_x[0], D_x[1]) + TensorProduct(D_x[2], D_x[3])
omega = WedgeProduct(dx[0], dx[1]) + WedgeProduct(dx[2], dx[3])

print(H)
# Expected: x * y + u / v
# Result: u/v + x*y

print(pi)
# Expected: TensorProduct(e_u, e_v) + TensorProduct(e_x, e_y)
# Result: TensorProduct(e_u, e_v) + TensorProduct(e_x, e_y)

print(omega)
# Expected: WedgeProduct(du, dv) + WedgeProduct(dx, dy)
# Result: WedgeProduct(du, dv) + WedgeProduct(dx, dy)


M2 = Manifold('M2', 4)
P2 = Patch('P2', M)
C2 = CoordSystem('C2', P2, ['x2', 'y2', 'u2', 'v2'])

x2 = C2.coord_functions()
D_x2 = C2.base_vectors()
dx2 = C2.base_oneforms()

setx = dict(zip(x, x2))
setD_x = dict(zip(D_x, D_x2))
setdx = dict(zip(dx, dx2))

H2 = H.subs(setx, simultaneous=True)
pi2 = pi.subs(setD_x, simultaneous=True)
omega2 = omega.subs(setdx, simultaneous=True)

print(H2)
# Expected: x2 * y2 + u2 / v2
# Result: u2/v2 + x2*y2

print(pi2)
# Expected: TensorProduct(e_u2, e_v2) + TensorProduct(e_x2, e_y2)
# Result: e_u2*e_v2 + e_x2*e_y2

print(omega2)
# Expected: WedgeProduct(du2, dv2) + WedgeProduct(dx2, dy2)
# Result: du2*dv2 + dx2*dy2
```

Stacking the three dictionaries together is _almost_ a solution:

```
setx = dict(zip(x, x2))
setD_x = dict(zip(D_x, D_x2))
setdx = dict(zip(dx, dx2))

subber = setx
subber.update(setD_x)
subber.update(setdx)

H2 = H.subs(subber, simultaneous=True)
pi2 = pi.subs(subber, simultaneous=True)
omega2 = omega.subs(subber, simultaneous=True)

print(H2)
# Expected: x2 * y2 + u2 / v2
# Result: u2/v2 + x2*y2

print(pi2)
# Expected: TensorProduct(e_u2, e_v2) + TensorProduct(e_x2, e_y2)
# Result: e_u2*e_v2 + e_x2*e_y2

print(omega2)
# Expected: WedgeProduct(du2, dv2) + WedgeProduct(dx2, dy2)
# Result: WedgeProduct(du2, dv2) + WedgeProduct(dx2, dy2)
```

I'm not entirely certain if this is a `.subs()` issue or a `.diffgeom` module issue. It also looks like the `CoordSystem.connect_to` method is not what I'm looking for since that is only for coordinates on the same manifold and theoretically I would like to go from lower dimension to higher dimension, or higher dimension to lower dimension.
