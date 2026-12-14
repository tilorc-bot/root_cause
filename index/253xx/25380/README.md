# 25380: Shortcutting vector normalization in `sympy.physics.vector`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25380](https://github.com/sympy/sympy/issues/25380) |
| **State** | open |
| **Labels** | `physics.mechanics`, `physics.vector` |
| **Opened** | 2023-07-17 |
| **Updated** | 2023-07-20 |

## Body

Consider the following simple case:

```python
from sympy import Symbol
from sympy.physics.mechanics import ReferenceFrame
r = Symbol('r')
N = ReferenceFrame('N')
v = r * N.x
print(v.normalize())  # r/sqrt(r**2)*N.x
```

The scalar portion doesn't simply cancel (it would if I'd used assumptions: `r = Symbol('r', positive=True)`) even though the normalized vector should trivially be `N.x`. This becomes increasingly problematic with more complexity. Consider something like:

```python
from sympy import Symbol, cos, sin
from sympy.physics.mechanics import ReferenceFrame, dynamicsymbols
r = Symbol('r')
N = ReferenceFrame('N')
q = dynamicsymbols('q')
v = r * (cos(q) * N.x + sin(q) * N.y)
print(v.cross(r * (N.y - N.x)).normalize())  # (r**2*sin(q(t)) + r**2*cos(q(t)))/sqrt((r**2*sin(q(t)) + r**2*cos(q(t)))**2)*N.z
```

Again, this could trivially be normalized to just return `N.z`. 

Could we insert a check in `Vector.normalize` to see if we have the trivial case of only having magnitude in a single basis direction of a single frame? Or am I potentially missing something here?

Something like:

```python
def normalize(self):
    """Returns a Vector of magnitude 1, codirectional with self."""
    if len(self.args) == 1 and sum(int(a == 0) for a in self.args[0][0]) == 2:
        if self.args[0][0][0] != 0:
            return self.args[0][1].x
        elif self.args[0][0][1] != 0:
            return self.args[0][1].y
        return self.args[0][1].z
    return Vector(self.args + []) / self.magnitude()
```
