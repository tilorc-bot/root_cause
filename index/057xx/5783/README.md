# 5783: Deepcopy does not work on evaluate False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5783](https://github.com/sympy/sympy/issues/5783) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2011-09-13 |
| **Updated** | 2023-11-27 |

## Body

```
to reproduce:

a = Float(-11.1)
b = Integer(19)
mul = Mul(a, b, evaluate=False)

from copy import deepcopy
deepcopy(mul)

Raises: too many values to unpack in __setstate__ (sympy/core/numbers.py)
```

Original issue for #5783: http://code.google.com/p/sympy/issues/detail?id=2684
Original author: https://code.google.com/u/110721673289577970947/

