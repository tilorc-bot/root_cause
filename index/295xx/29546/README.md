# 29546: Equality checking for physics.vector.dyadic.Dyadic and physics.vector.vector.Vector is inconsistent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29546](https://github.com/sympy/sympy/issues/29546) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-03-26 |
| **Updated** | 2026-03-27 |

## Body

As far as I can tell, most Sympy objects use `==` for structural equality checking and a `.equals()` method for symbolic equality. The `Vector` and `Dyadic` in the mechanics package break from this pattern. `Vector.__eq__()` checks for symbolic equality, while `Dyadic` only does structural equality; neither have a `.equals()` method. A code snippet to compare some examples:

```python
import sympy as sm
import sympy.physics.mechanics as me
from sympy.vector import CoordSys3D

c0, c1, c2 = sm.symbols("c0:3")
coeff1 = c0 * (c1 + c2)
coeff2 = c0 * c1 + c0 * c2

print(f"Expr compare: {coeff1 == coeff2}")  # False
print(f"Expr compare .equals(): {coeff1.equals(coeff2)}")  # True

mat1 = sm.Matrix([coeff1])
mat2 = sm.Matrix([coeff2])
print(f"Matrix compare: {mat1 == mat2}")  # False
print(f"Matrix compare .equals(): {mat1.equals(mat2)}")  # True

point1 = sm.Point(coeff1, coeff1)
point2 = sm.Point(coeff2, coeff2)
print(f"Point compare: {point1 == point2}")  # False
print(f"Point compare .equals(): {point1.equals(point2)}")  # True

A = me.ReferenceFrame("A")
mech_vec1 = A.x * coeff1
mech_vec2 = A.x * coeff2
print(f"Mechanics Vector compare: {mech_vec1 == mech_vec2}")  # True
# Mechanics Vector has no .equals() method

mech_dyad = A.x.outer(A.x)
mech_dyad1 = mech_dyad * coeff1
mech_dyad2 = mech_dyad * coeff2
print(f"Mechanics Dyadic compare: {mech_dyad1 == mech_dyad2}")  # False
# Mechanics Dyadic has no .equals() method

B = CoordSys3D("B")
math_vec1 = B.i * coeff1
math_vec2 = B.i * coeff2
print(f"Math Vector compare: {math_vec1 == math_vec2}")  # False
print(f"Math Vector compare .equals(): {math_vec1.equals(math_vec2)}")  # True

math_dyad = B.i.outer(B.i)
math_dyad1 = math_dyad * coeff1
math_dyad2 = math_dyad * coeff2
print(f"Math Dyadic compare: {math_dyad1 == math_dyad2}")  # False
print(
    f"Math Dyadic compare .equals(): {math_dyad1.equals(math_dyad2)}"
)  # False (??? this is a different issue)
```

At a minimum, this means that `Dyadic` doesn't have a convenient way to check for symbolic equality; this is also noted in the docstring:
```python
        """Tests for equality.

        Is currently weak; needs stronger comparison testing
        """
```

If I had to guess, the following changes would represent a strict improvement:
1. Implement a `.equals()` method in `Dyadic` to do symbolic equality checking
2. Implement a `.equals()` method in `Vector` which does the same thing as `Vector.__eq__()`



The first thing could be implemented something like this:
``` python
diff = self - other
frame = diff.args[0][1].args[0][1]
for v1 in frame:
    for v2 in frame:
        if not diff.dot(v1).dot(v2).equals(0):
            return False
return True
```
I can submit a pull request for these changes if you agree.

