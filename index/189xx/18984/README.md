# 18984: Sympify loses precision for mpmath

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18984](https://github.com/sympy/sympy/issues/18984) |
| **State** | open |
| **Labels** | `core.sympify` |
| **Opened** | 2020-03-28 |
| **Updated** | 2020-03-30 |

## Body

```
import mpmath as mp
from sympy import *

with mp.workprec(100):
    a = mp.mpf(mp.pi)
print(a._mpf_)
a = sympify(a)
print(a._mpf_)
```

```
(0, 124451306656115542615260972311, -95, 97)
(0, 884279719003555, -48, 50)
```

I see sympify is based on the context of the float, but in this case, context has lower precision than the `mpf` object.
