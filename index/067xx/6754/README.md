# 6754: nan in compute_innermost

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6754](https://github.com/sympy/sympy/issues/6754) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2013-02-19 |
| **Updated** | 2021-11-19 |

## Body

```
I ran this script


from sympy.stats import *
from sympy import Tuple, Eq, simplify, Symbol, pprint
X = Normal('x', 3, 4)
Y = Normal('y', 5, 6)
Z = Normal('z', 0, 1)

# X, Y, and Z given that Z+Y == X
XX, YY, ZZ = given(Tuple(X, Y, Z), Eq(Z+Y, X))

w = Symbol('w')

pprint(simplify(density(XX**2)(w)))


And received this error

    return bool(self.p*other.q < self.q*other.p)
AttributeError: 'NaN' object has no attribute 'q'


I was able to correct the result with this hack https://github.com/mrocklin/sympy/commit/b49e839c4ea9ceaa89952742966780bb1a730702 But presumably there is some deeper issue
```

Original issue for #6754: http://code.google.com/p/sympy/issues/detail?id=3655
Original author: https://code.google.com/u/109882876523836932473/

