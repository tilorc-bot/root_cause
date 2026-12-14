# 23173: Physics Vector.magnitude() should return positive simplfied magnitudes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23173](https://github.com/sympy/sympy/issues/23173) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2022-02-26 |
| **Updated** | 2023-03-21 |

## Body

The sympy physics Vector object can compute it's magnitude. The magnitude is defined as the Euclidean length of the vector. I think this result should always be a non-negative scalar. Here is an example that produces an unexpected answer:
```python
In [1]: import sympy.physics.mechanics as me

In [2]: theta = me.dynamicsymbols('theta')
   ...: 
   ...: A = me.ReferenceFrame('A')
   ...: B = me.ReferenceFrame('B')
   ...: B.orient_axis(A, theta, A.x + A.y)

In [3]: B.ang_vel_in(A).magnitude()
Out[3]: sqrt(Derivative(theta(t), t)**2)
```
The result should be `Abs(Derivative(theta(t), t))` (the expected angular velocity magnitude of a simple rotation). But the vector doesn't know it is an angular velocity vector and it has not assumptions declared on theta(t). theta(t) should be a real value, but that assumption wouldn't simplify this expression. I think we need some smarter behavior in `.magnitude()` but I'm not quite sure what that should be, or if I'm wrong that this magnitude shouldn't simplify.
