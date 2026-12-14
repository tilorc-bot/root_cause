# 20489: Mutability of FracField.zero

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20489](https://github.com/sympy/sympy/issues/20489) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-11-25 |
| **Updated** | 2020-11-25 |

## Body

```python
from sympy import *
from sympy.polys.rings import ring
from sympy.polys.fields import field


R, x, y, z = ring('x y z', ZZ)
R.zero[(1, 2, 3)] = ZZ(1)
R.zero
# 0

R, x, y, z = field('x y z', ZZ)
R.zero.numer[(1, 2, 3)] = ZZ(1)
R.zero
# x*y**2*z**3
```

FracField.zero is mutable because it is created once and packed within the object.
I haven't found any rigorous way to edit edit the polynomials instead of key-value assignments. But maybe this issue should be fixed in any way.
