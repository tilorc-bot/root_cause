# 6919: Let factorint() act as an iterator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6919](https://github.com/sympy/sympy/issues/6919) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `ntheory` |
| **Opened** | 2013-05-13 |
| **Updated** | 2022-11-04 |

## Body

```
factorint sometimes hangs forever, because the factors are very large. But it also finds small factors very quickly. If someone is only interested in checking factors for some property, and possibly exiting early if one is found, it would be useful to have factorint act as an iterator, which yields the factors as they are found. 

The same is true of factor(), if the algorithm works that way.
```

Original issue for #6919: http://code.google.com/p/sympy/issues/detail?id=3820
Original author: https://code.google.com/u/asmeurer@gmail.com/

