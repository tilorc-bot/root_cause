# 20485: Rational powers for non-monomial PolyElement

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20485](https://github.com/sympy/sympy/issues/20485) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-11-25 |
| **Updated** | 2020-11-25 |

## Body

I see it rounds the rational exponent when the term is not monomial.
So `(x + y)**QQ(3, 2)` becomes `x + y`, but should not be allowed anyway because it isn't a valid Puiseux polynomial.
Is it a corner case that wasn't catched before?

```python3
from sympy import *
from sympy.polys.rings import ring

R, x, y = ring('x y', QQ)
f = x**QQ(3, 2)
# x**(3/2)
f = (x + y)**QQ(3, 2)
# x + y
```
