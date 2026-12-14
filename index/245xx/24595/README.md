# 24595: meijerint_inversion gives an incorrect result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24595](https://github.com/sympy/sympy/issues/24595) |
| **State** | open |
| **Labels** | `integrals.meijerg` |
| **Opened** | 2023-01-25 |
| **Updated** | 2023-01-25 |

## Body

`meijerint_inversion` should be the inverse single-sided Laplace transform (the Bromwich integral). It gives a wrong result when used on exponentials `exp(a*t)` with positive `a`:

```
import sympy
from sympy import *
from sympy.integrals.meijerint import meijerint_inversion
a = symbols('a', positive=True)
t, s = symbols('t, s')
f = exp(a*s)
F = meijerint_inversion(f, s, t)
print(F)
f2 = laplace_transform(F, t, s, noconds=True)
print(f2)
```

Output:

```
DiracDelta(a + t)
0
```

It should refuse to do anything as there is no possible `f(t)` that has `exp(a*s)` with positive `a` as its one-sided Laplace transform.
