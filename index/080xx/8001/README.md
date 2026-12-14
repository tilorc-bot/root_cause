# 8001: sympy.diffgeom: Output / latex representation depends on the name of the coordinate system, of the function in question and on the method used.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8001](https://github.com/sympy/sympy/issues/8001) |
| **State** | open |
| **Labels** | `diffgeom` |
| **Opened** | 2014-09-09 |
| **Updated** | 2019-03-24 |

## Body

Compare the output of the following two sympy live sessions (links to the sessions are below):

``` python
from sympy.diffgeom import Manifold, Patch, CoordSystem

M = Manifold('M', 4)
patch = Patch('P', M)
helsinki = CoordSystem('helsinki', patch, ['t', 'r', 'θ', 'φ'])

t = helsinki.coord_function(0)
r = helsinki.coord_function(1)
theta = helsinki.coord_function(2)
phi = helsinki.coord_function(3)

Function('A')(t, r) # output: A(helsinki0, helsinki1)
Function('a')(t, r) # output: a(t, r)
Function('X')(t, r) # output: X(helsinki0, helsinki1)
Function('x')(t, r) # output: x(t, r)
Function('U')(t, r) # output: U(t, r)
Function('u')(t, r) # output: u(t, r)

t, r, theta, phi = helsinki.coord_functions()

Function('A')(t, r) # output: A(t, r)
Function('a')(t, r) # output: a(t, r)
Function('X')(t, r) # output: X(t, r)
Function('x')(t, r) # output: x(t, r)
Function('U')(t, r) # output: U(t, r)
Function('u')(t, r) # output: u(t, r)
```

and (it's the same code, except for a simple renaming of the coordinate system):

``` python
from sympy.diffgeom import Manifold, Patch, CoordSystem

M = Manifold('M', 4)
patch = Patch('P', M)
spherical = CoordSystem('spherical', patch, ['t', 'r', 'θ', 'φ'])

t = spherical.coord_function(0)
r = spherical.coord_function(1)
theta = spherical.coord_function(2)
phi = spherical.coord_function(3)

Function('A')(t, r) # output: A(t, r)
Function('a')(t, r) # output: a(t, r)
Function('X')(t, r) # output: X(t, r)
Function('x')(t, r) # output: x(t, r)
Function('U')(t, r) # output: U(t, r)
Function('u')(t, r) # output: u(t, r)

t, r, theta, phi = spherical.coord_functions()

Function('A')(t, r) # output: A(t, r)
Function('a')(t, r) # output: a(t, r)
Function('X')(t, r) # output: X(t, r)
Function('x')(t, r) # output: x(t, r)
Function('U')(t, r) # output: U(t, r)
Function('u')(t, r) # output: u(t, r)
```

It seems that the output / latex representation somehow differs depending on what name I give to the coordinate system and to the function in question and on which of the methods coord_function() or coord_functions() I use.

Unfortunately, I can't run the code on my own computer right now in order to investigate whether this issue is or is not restricted to the latex representation.

Here are the links to the live sessions:

http://live.sympy.org/?evaluate=from%20sympy.diffgeom%20import%20Manifold%2C%20Patch%2C%20CoordSystem%0A%23--%0AM%20%3D%20Manifold%28%27M%27%2C%204%29%0Apatch%20%3D%20Patch%28%27P%27%2C%20M%29%0Ahelsinki%20%3D%20CoordSystem%28%27helsinki%27%2C%20patch%2C%20[%27t%27%2C%20%27r%27%2C%20%27%CE%B8%27%2C%20%27%CF%86%27]%29%0A%23--%0At%20%3D%20helsinki.coord_function%280%29%0Ar%20%3D%20helsinki.coord_function%281%29%0Atheta%20%3D%20helsinki.coord_function%282%29%0Aphi%20%3D%20helsinki.coord_function%283%29%0A%23--%0AFunction%28%27A%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27a%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27X%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27x%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27U%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27u%27%29%28t%2C%20r%29%0A%23--%0At%2C%20r%2C%20theta%2C%20phi%20%3D%20helsinki.coord_functions%28%29%0A%23--%0AFunction%28%27A%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27a%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27X%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27x%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27U%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27u%27%29%28t%2C%20r%29%0A%23--%0A

http://live.sympy.org/?evaluate=from%20sympy.diffgeom%20import%20Manifold%2C%20Patch%2C%20CoordSystem%0A%23--%0AM%20%3D%20Manifold%28%27M%27%2C%204%29%0Apatch%20%3D%20Patch%28%27P%27%2C%20M%29%0Aspherical%20%3D%20CoordSystem%28%27spherical%27%2C%20patch%2C%20[%27t%27%2C%20%27r%27%2C%20%27%CE%B8%27%2C%20%27%CF%86%27]%29%0A%23--%0At%20%3D%20spherical.coord_function%280%29%0Ar%20%3D%20spherical.coord_function%281%29%0Atheta%20%3D%20spherical.coord_function%282%29%0Aphi%20%3D%20spherical.coord_function%283%29%0A%23--%0AFunction%28%27A%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27a%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27X%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27x%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27U%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27u%27%29%28t%2C%20r%29%0A%23--%0At%2C%20r%2C%20theta%2C%20phi%20%3D%20spherical.coord_functions%28%29%0A%23--%0AFunction%28%27A%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27a%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27X%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27x%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27U%27%29%28t%2C%20r%29%0A%23--%0AFunction%28%27u%27%29%28t%2C%20r%29%0A%23--%0A

