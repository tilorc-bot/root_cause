# 23382: Recursive velocity calculation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23382](https://github.com/sympy/sympy/issues/23382) |
| **State** | open |
| **Labels** | `physics.vector` |
| **Opened** | 2022-04-18 |
| **Updated** | 2022-04-24 |

## Body

As discussed in [PR 23362](https://github.com/sympy/sympy/pull/23362) it is better to compute the velocity in a different way than to just take the derivative of the position vector. For example:
```py
import sympy.physics.mechanics as me

q1, q2, u1, u2 = me.dynamicsymbols('q1, q2, u1, u2')
N = me.ReferenceFrame('N')
A = me.ReferenceFrame('A')
A.orient_axis(N, N.z, q2)
A.set_ang_vel(A, u2 * N.z)

O = me.Point('O')
O.set_vel(N, 0)
P1 = O.locatenew('P1', q1 * N.x)
P1.set_vel(N, u1 * N.x)
P1.set_vel(A, 0)
P2 = P1.locatenew('P2', - A.y)
P2.set_vel(A, 0)
print(P2.vel(N))
```
Currently returns `u1(t)*N.x + Derivative(q2(t), t)*A.x`, while a better answer would be `u1(t)*N.x + u2(t)*A.x`. Another example is:
```py
from sympy.physics.mechanics import PrismaticJoint, Body
wall = Body('W')
Part1 = Body('P1')
Part2 = Body('P2')
J1 = PrismaticJoint('J1', wall, Part1)
J2 = PrismaticJoint('J2', Part1, Part2)
print(Part2.masscenter.vel(wall.frame))
```
Returning `v_J1(t)*W_frame.x + Derivative(x_J2(t), t)*P1_frame.x` instead of `v_J1(t)*W_frame.x + v_J2(t)*P1_frame.x`
