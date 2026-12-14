# 19699: Error pretty printing a tuple with a sympy.physics.vector basis vector

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19699](https://github.com/sympy/sympy/issues/19699) |
| **State** | open |
| **Labels** | `physics.vector`, `printing`, `printing.pretty` |
| **Opened** | 2020-07-03 |
| **Updated** | 2020-07-03 |

## Body

The `physics` code has exactly the same mistake as the one in #10044:
```python
In [19]: from sympy.physics.vector import *
    ...: N = ReferenceFrame('N')

In [20]: N.x | N.y
Out[20]: (N.x|N.y)

In [21]: d = N.x | N.y

In [22]: from sympy import pretty

In [23]: pretty(d)
Out[23]: 'n_x⊗n_y'

In [24]: pretty((d,))
AttributeError: 'Fake' object has no attribute 'height'
```
Fixing this should be very similar to the fix in #10084, ping @asmeurer who made that fix
