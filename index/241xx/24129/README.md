# 24129: How to recover vector from dyadic equation?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24129](https://github.com/sympy/sympy/issues/24129) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2022-10-11 |
| **Updated** | 2022-10-20 |

## Body

**Problem Statement:**

I am trying to encode the [Navier-Stokes equations](https://en.wikipedia.org/wiki/Navier%E2%80%93Stokes_equations) in sympy which so far works out correctly:

```python
from sympy import *
from sympy.vector import CoordSys3D, Del, divergence, gradient

x,y,z,t,rho,nu,p = symbols('x y z t rho nu p')
#u,v,w = symbols('u v w')
C = CoordSys3D('C')
u = Function('u')(C.x, C.y, t)
v = Function('v')(C.x, C.y, t)


flow = u * C.i + v * C.j
pressure = p * C.i + p * C.j

variation = Derivative(flow,t)
convection = Del()(flow).dot(flow)
diffusion = divergence(gradient(flow, doit=False), doit=False)
nse = variation + convection - nu * diffusion

nse.doit()
```

![image](https://user-images.githubusercontent.com/3219263/195115578-0cbc8123-a9d1-43e9-84dc-964e46b3ea37.png)
(looks about right)

My problem is that `nse` now is an instance of `Add` and not `VectorAdd` even though it contains basis vectors (i_C and j_C).

```python
>>> type(nse)
sympy.core.add.Add
```

My goal here is to use `to_matrix` to separate the dyadic equation into single equations, but `Add` does not have this functionality.

**Questions:**

1. Is this expected behavior?
2. How do I convert `Add` back to `VectorAdd`? (or seperate the equation in another way)

