# 31457: ordinals: Bugs on OmegaPower comparison operators

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31457](https://github.com/sympy/sympy/issues/31457) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-01 |
| **Updated** | 2026-12-02 |

## Body

`>` and `<` and `==` are supported on `Omega`, but the other comparison operators are not.
```Python
>>> from sympy.sets.ordinals import *
>>> a = OmegaPower(1,1)
>>> b = OmegaPower(0,5)
>>> a >= b
Traceback (most recent call last):
  File "<python-input-7>", line 1, in <module>
    a >= b
TypeError: '>=' not supported between instances of 'OmegaPower' and 'OmegaPower'.
```

Related
```Python
In [1]: from sympy.sets.ordinals import *

In [2]: OmegaPower(0,1) < 0
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[2], line 1
----> 1 OmegaPower(0,1) < 0

TypeError: '<' not supported between instances of 'OmegaPower' and 'int'
```
