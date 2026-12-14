# 21044: CoordSystem basic example from documentation of diffgeom doesn't work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21044](https://github.com/sympy/sympy/issues/21044) |
| **State** | open |
| **Labels** | `diffgeom` |
| **Opened** | 2021-03-05 |
| **Updated** | 2021-04-23 |

## Body

The following code, extracted from the documentation of the module sympy.diffgeom

from sympy import symbols, pi, Lambda, Matrix, sqrt, atan2, cos, sin
from sympy.diffgeom import Manifold, Patch, CoordSystem
m = Manifold('M', 2)
p = Patch('P', m)
x, y = symbols('x y', real=True)
r, theta = symbols('r theta', nonnegative=True)
relation_dict = {
('Car2D', 'Pol'): Lambda((x, y), Matrix([sqrt(x**2 + y**2), atan2(y, x)])),
('Pol', 'Car2D'): Lambda((r, theta), Matrix([r*cos(theta), r*sin(theta)]))
}
Car2D = CoordSystem('Car2D', p, [x, y], relation_dict)
Pol = CoordSystem('Pol', p, [r, theta], relation_dict)

raises an error (in both sympylive and on my computer). For example in sympylive:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
TypeError: __new__() takes at most 4 arguments (5 given)
