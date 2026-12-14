# 20484: Need more utility for polynomial substitution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20484](https://github.com/sympy/sympy/issues/20484) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-11-25 |
| **Updated** | 2020-11-26 |

## Body

How to substitute `x` into `y*z` for polynomials like `x*y*z`, `x**2*y*z`, ...

```python3
from sympy import *

x, y, z = symbols('x, y, z')
Poly(x*y*z, x, y, z).subs(x, y*z)
# Gives wrong result yz*y*z with generator yz, y, z

Poly(x*y*z, x, y, z).eval(x, y*z)
# Gives error, only works with substitution with ground domain

dom = ZZ[x, y, z]
dom(x*y*z).subs(dom(x), dom(y*z))
# Gives error, only works with integer
```

Trying to convert back to expr and substituting is one of the workaround, however, I sometimes see that it causes issues for domain `EX` or fraction fields.
