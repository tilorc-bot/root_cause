# 11605: nan after simplification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11605](https://github.com/sympy/sympy/issues/11605) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2016-09-13 |
| **Updated** | 2019-03-13 |

## Body

after simplification of symbolic expression i get `Nan`.

steps to reproduce:

``` python
from sympy import *
from sympy.matrices import *

init_printing(pretty_print = True, use_unicode = True, wrap_line = False,
              num_columns = 1000)
s, w, z = symbols('s w z', real = True)
A = zeros(4)
A[0, 2] = A[1, 3] = 1
A[2, 0] = 2 * (1 - s) * w**2 / (1 - 2*s)
A[2, 3] = I * w / (1 - 2*s)
A[3, 1] = (1 - 2*s) * w**2 / (2 * (1 - s))
A[3, 2] = I * w / (2 * (1 - s))
vects = A.eigenvects()
h = (A - vects[0][0] * eye(4)).LUsolve(vects[0][2][0])
```

Than do `h.simplify()` or `simplify(h[0])` and get `Nan`.

