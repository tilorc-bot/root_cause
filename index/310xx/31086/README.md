# 31086: Should finite `Ordinal`s evaluate as equal to `int`s and `Integer`s?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31086](https://github.com/sympy/sympy/issues/31086) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2026-11-14 |
| **Updated** | 2026-12-02 |

## Body

This has come up a few times now, most recently in https://github.com/sympy/sympy/pull/29733#discussion_r3178471780.
```
>>> from sympy import *
>>> from sympy.sets.ordinals import *
>>> S.Zero == ord0
False
>>> 0 == ord0
True
>>> S.Zero == 0
True
>>> sin(ord0)
AttributeError: 'OrdinalZero' object has no attribute 'as_coefficient'
>>> sin(0)
0
>>> sin(S.Zero)
0
>>> 
```
In the sense of SymPy, it seems to me that finite ordinals and `int`s could be considered unequal, in that they don't support the same operations.
