# 17830: SymPy optics module CurvedRefraction radius of curvature sign convention

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17830](https://github.com/sympy/sympy/issues/17830) |
| **State** | open |
| **Labels** | `physics.optics` |
| **Opened** | 2019-10-31 |
| **Updated** | 2019-10-31 |

## Body

Inside optics module Ray Transfer Matrix (RTM) parameter R is said to be positive if surface is concave. It is not always true. 

In case of describing Thick Lens you build a lens using  CurvedRefraction * FreeSpace * CurvedRefraction. 

Thick lens surfacaces are said to be convex or concave regarding center axis of lens.
Surface radius of curvature sign is determined using Cartesian sign convention. It means that:
 if radius of concave ar convex surface is to the left, the sign is negative. 
 if radius of concave or convex surface is to the right, the sign is positive.   

Here is illustration of what I mean:
![diagram-20191031](https://user-images.githubusercontent.com/33029658/67936048-b5e70c00-fbd3-11e9-9f9f-5168b61409d7.png)

I checked this sign convention while making Thick Lens RTM. Used lens drawing according ISO10110 and noticed that if I assign +- depending on surface curvature I get wrong beam propagation through the optical system. Then I tried using Cartesian sign convention and it worked. :)

```
class CurvedRefraction(RayTransferMatrix):
    """
    Ray Transfer Matrix for refraction on curved interface.

    Parameters
    ==========

    R : radius of curvature (positive for concave)
    n1 : refractive index of one medium
    n2 : refractive index of other medium

    See Also
    ========

    RayTransferMatrix

    Examples
    ========

    >>> from sympy.physics.optics import CurvedRefraction
    >>> from sympy import symbols
    >>> R, n1, n2 = symbols('R n1 n2')
    >>> CurvedRefraction(R, n1, n2)
    Matrix([
    [               1,     0],
    [(n1 - n2)/(R*n2), n1/n2]])
    """
    def __new__(cls, R, n1, n2):
        R, n1, n2 = map(sympify, (R, n1, n2))
        return RayTransferMatrix.__new__(cls, 1, 0, (n1 - n2)/R/n2, n1/n2)
```
