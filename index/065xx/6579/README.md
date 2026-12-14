# 6579: LeviCivita should canonicalize

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6579](https://github.com/sympy/sympy/issues/6579) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `tensor` |
| **Opened** | 2012-11-01 |
| **Updated** | 2021-11-19 |

## Body

```
Currently,

>>> LeviCivita(i, j, k) == LeviCivita(k, i, j)
False

but this should be True. Basically, LeviCivita should either move the argument with the smallest sorting key to the first position, or sort its arguments and multiply by a factor of -1 if necessary (if the new ordering corresponds to an uncyclic permutation of the original ordering).
```

Original issue for #6579: http://code.google.com/p/sympy/issues/detail?id=3480
Original author: https://code.google.com/u/102137482174297837682/

