# 24936: RotationMatrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24936](https://github.com/sympy/sympy/issues/24936) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2023-03-18 |
| **Updated** | 2023-04-20 |

## Body

Wondering if Matrices should have the ability to create a RotationMatrix:
```python
def RotationMatrix(angle=None, axis=None, **xyz):
    """return 3D rotation matrix for rotations about 'x', 'y', and/or 'z' axis as given in dict or
    2D version if a scalar is given for the angle. In 3D, the order of axes defined in the
    dictionary determines the order in which rotations are applied.
    Positive angles correspond to ccw rotations about an axis (i.e. right-hand rule).

    EXAMPLES
    ========

    >>> RotationMatrix(pi)
    Matrix([[-1, 0], [0, -1]])
    >>> RotationMatrix(pi, (0,0,1))
    Matrix([[-1, 0, 0], [0, -1, 0], [0, 0, 1]])
    >>> Matrix(z=pi)
    Matrix([[-1, 0, 0], [0, -1, 0], [0, 0, 1]])

    The order of rotation is important: the axis listed first is the first rotation performed:

    >>> RotationMatrix(z=pi, x=pi/2) == RotationMatrix(x=pi/2, z=pi)
    False

    When specifying an axis, it need not be normalized:

    >>> RotationMatrix(pi, (1,2,3))
    Matrix([[-6/7, 2/7, 3/7], [2/7, -3/7, 6/7], [3/7, 6/7, 2/7]])
    >>> _.det()
    1
    """
    rv = eye(3)
    if axis is None:
      if not xyz:
        c = cos(angle)
        s = sin(angle)
        return Matrix([[c, -s], [s, c]])
      assert angle is None, 'angle, angle and axis, or xyz = {axis: angle}'
      for A in xyz:  # assumes dict keys are ordered
        a = xyz[A]
        c = cos(a)
        s = sin(a)
        i = A.lower()
        if i == 'x':
            rv = Matrix([[1, 0, 0],[0, c, -s],[0, s, c]])*rv
        elif i == 'y':
            rv = Matrix([[c, 0, s],[0, 1, 0],[-s, 0, c]])*rv
        elif i == 'z':
            rv = Matrix([[c, -s, 0],[s, c, 0],[0, 0, 1]])*rv
        else:
            assert None, 'unknown axis %s' % A
    else:
        assert not xyz, 'angle, angle and axis, or xyz = {axis: angle}'
        # from https://en.wikipedia.org/wiki/Rotation_matrix
        c = cos(angle)
        s = sin(angle)
        o = 1 - c
        x,y,z = Point(*axis).unit.args
        f = lambda x, y, z: x*y*o + z*s
        d = lambda x: c + x**2*o
        return Matrix([
            [d(x),      f(x,y,-z), f(x,z,y)],
            [f(x,y,z),  d(y),      f(y,z,-x)],
            [f(x,z,-y), f(z,y,x),  d(z)]])
    return rv
```

Reference:

[wiki about rotation matrix](https://en.wikipedia.org/wiki/Rotation_matrix)
[wiki about rotation representations](https://en.wikipedia.org/wiki/Conversion_between_quaternions_and_Euler_angles?scrlybrkr=d74b20d1)
