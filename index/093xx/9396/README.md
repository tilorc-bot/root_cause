# 9396: Cannot print expression with substituted Matrix - attribute as_coeff_Mul missing from ImmutableMatrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9396](https://github.com/sympy/sympy/issues/9396) |
| **State** | open |
| **Labels** | `Needs Decision`, `matrices` |
| **Opened** | 2015-05-12 |
| **Updated** | 2019-03-22 |

## Body

The following code snippet fails with `AttributeError: ImmutableMatrix has no attribute as_coeff_Mul.`:

``` python
from sympy import *
from sympy.abc import *

A = Matrix([d, e, f])
C = Matrix([g, h, i])

print (A + b*C)               # works fine
(a + b*c).subs({ a: A, c: C}) # fails
```

I tested this with the most up-to-date git version.

