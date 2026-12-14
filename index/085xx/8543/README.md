# 8543: Use Modular Exponentiation with RootOf

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8543](https://github.com/sympy/sympy/issues/8543) |
| **State** | open |
| **Labels** | `Enhancement`, `polys` |
| **Opened** | 2014-12-01 |
| **Updated** | 2025-03-07 |

## Body

It would be nice for curbing expression swell if high powers `RootOf` objects were reduced according to their minimal polynomial, like below:

``` python
import sympy
from sympy.abc import y

f = 3*y**5 + 2*y - 1
root = sympy.RootOf(f,0)
print root**5
```

```
# output
-2*RootOf(3*y**5 + 2*y - 1, 0)/3 + 1/3
```

 as opposed to simply returning

```
# output
RootOf(3*y**5 + 2*y - 1, 0)**5
```

I have the beginnings of such an implementation using a fast modular exponentiation algorithm that I will link to momentarily.

