# 8516: Cannot solve a systems of polynomial equations (Vieta's formula)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8516](https://github.com/sympy/sympy/issues/8516) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2014-11-25 |
| **Updated** | 2021-11-16 |

## Body

I have this equation, which is [Vieta's formula](https://brilliant.org/wiki/vietas-formula/) and is polynomial. 

SymPy didn't work and just hang there:

```
from sympy.abc import x, y, z, a, b, c
from sympy import solve

solve([x+y+z-a, x*y+y*z+x*z-b, x*y*z-c], [x, y, z])
```

And this could not work either (hang there too):

```
from sympy.abc import x, y, z, a, b, c
from sympy import solve, solve_poly_system

solve_poly_system([x+y+z-a, x*y+y*z+x*z-b, x*y*z-c], [x, y, z])
```

Mathematica worked fine so I post here as a reference:

```
Solve[{x + y + z == a, xy + yz + xz == b, xyz == c}, {x, y, z}]
```

Some discussion can be found [here](https://groups.google.com/forum/?fromgroups#!topic/sympy/oxw9slu7Bmo).
### update

---

This solves with `solve([x+y+z-a, x*y+y*z+x*z-b, x*y*z-c], [x, y, z], check=False,simplify=False,manual=True)` as [described here](https://github.com/sympy/sympy/issues/8516#issuecomment-64656357). The Groebner basis method is very slow for this equation set.

Discussion about adding better checking of symbolic solutions follows below, too.

