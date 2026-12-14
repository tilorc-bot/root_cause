# 29107: Implement time-dependent base scalars in the vector module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29107](https://github.com/sympy/sympy/issues/29107) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2026-02-05 |
| **Updated** | 2026-02-06 |

## Body

Consider a Cartesian system, a spherical system, and a particle moving on the surface of a sphere of radius `r`. The velocity of the particle can be computed by taking the time derivative of the position vector:

<img width="338" height="164" alt="Image" src="https://github.com/user-attachments/assets/970546e9-15a6-4e43-8fd0-400cefbd1f39" />

SymPy is computing a wrong result:

```py
from sympy import *
from sympy.vector import CoordSys3D, express
t = symbols("t") # time
C = CoordSys3D("C")
S = C.create_new("S", transformation="spherical")
r, theta, phi = S.base_scalars()
e_r, e_theta, e_phi = S.base_vectors()
# position vector
p = r * e_r
# velocity vector
v = p.diff(t)
v
# out: 0 (vector zero)
```

We can see that the transformation from spherical to cartesian is correct:

```py
S.transformation_to_parent()
# (S.r*sin(S.theta)*cos(S.phi), S.r*sin(S.phi)*sin(S.theta), S.r*cos(S.theta))
```

Here, `S.r, S.theta, S.phi` are instances of  `BaseScalar`. Let's check that base unit vectors are expressed correctly in the cartesian system:

```py
print(express(e_r, C))
# (sin(S.theta)*cos(S.phi))*C.i + (sin(S.phi)*sin(S.theta))*C.j + (cos(S.theta))*C.k
print(express(e_theta, C))
# (cos(S.phi)*cos(S.theta))*C.i + (sin(S.phi)*cos(S.theta))*C.j + (-sin(S.theta))*C.k
print(express(e_phi, C))
# (-sin(S.phi))*C.i + (cos(S.phi))*C.j
```

They are good. Now, let's take their time derivative:

```py
print(express(e_r, C).diff(t))
# 0 (vector zero)
print(express(e_theta, C).diff(t))
# 0 (vector zero)
print(express(e_phi, C).diff(t))
# 0 (vector zero)
```

The problem is that `BaseScalar` acts like a symbol, so it is unaware of the time dependence. To implement the desired behavior, `BaseScalar` should act like an undefined function of time. Here are some notes:

<img width="731" height="458" alt="Image" src="https://github.com/user-attachments/assets/0abc6538-5411-4ead-8f13-6d2b68602c27" />
