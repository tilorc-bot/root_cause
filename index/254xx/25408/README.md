# 25408: vector_integrate wrong result for volume integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25408](https://github.com/sympy/sympy/issues/25408) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-22 |
| **Updated** | 2023-07-24 |

## Body

I'm testing the capabilities of `vector_integrate` and I found a bug when computing a simple triple integral ([Example 2 from this webpage](https://tutorial.math.lamar.edu/classes/calciii/TripleIntegrals.aspx)):

```py
from sympy import *
from sympy.vector import *
C = CoordSys3D("C")
i, j, k = C.base_vectors()
x, y, z = C.base_scalars()

region = ParametricRegion(
    (x, y, z), (z, 0, 6 - 2*x - 3*y), (y, 0, -2*x/3 + 2), (x, 0, 3))
r1 = vector_integrate(2*x, region)
print(r1)
# out: -9
r2 = integrate(2*x, (z, 0, 6 - 2*x - 3*y), (y, 0, -2*x/3 + 2), (x, 0, 3))
print(r2)
# out: 9
```

According to the manual computation visible on that webpage, `integrate` gives the correct result. 

Looking at the tests of `sympy.vector.tests.test_integrals`, it is clear that this module has been tested over the examples of [Paul's Online Notes - Calculus III](https://tutorial.math.lamar.edu/classes/calciii/calciii.aspx). However, the following line of code is particularly troubling to me, because the above wrong result has been tested like it is a correct one:

https://github.com/sympy/sympy/blob/12d7761b5033628cc12dc2f3b3df9546c2378086/sympy/vector/tests/test_integrals.py#L69
