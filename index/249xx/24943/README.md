# 24943: Quaternion norm and real_field not in args

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24943](https://github.com/sympy/sympy/issues/24943) |
| **State** | open |
| **Labels** | `algebras` |
| **Opened** | 2023-03-20 |
| **Updated** | 2024-08-22 |

## Body

In `Quaternion` an extra argument called `norm` to allow the definition of a quaternion with a pre-determined norm. This is useful to define symbolic unit quaternions that simplify a lot of symbolic computation. Defining:
```python
from sympy import Quaternion
from sympy.abc import a, b, c, d
```
`Quaternion(a, b, c, d).norm()` returns `sqrt(a**2 + b**2 + c**2 + d**2)`, while `Quaternion(a, b, c, d, norm=1).norm()` returns `1`.

However, `norm` isn't added in the `args`, so making that:
```python
q1 = Quaternion(a, b, c, d, norm=1)
q2 = q1.func(*q1.args).norm()
``` 
Gives  `sqrt(a**2 + b**2 + c**2 + d**2)` instead of `1`.

Is that something that should be fixed?

Moreover, the argument `real_field` has the same problem.
