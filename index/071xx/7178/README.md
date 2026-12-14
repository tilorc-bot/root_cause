# 7178: fourier_transform(1, x, z) returns 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7178](https://github.com/sympy/sympy/issues/7178) |
| **State** | open |
| **Labels** | `imported`, `integrals`, `integrals.transforms` |
| **Opened** | 2013-10-29 |
| **Updated** | 2023-12-08 |

## Body

```
fourier_transform(1, x, z) 
returns 0, but it should return DiracDelta(z)
```

Original issue for #7178: http://code.google.com/p/sympy/issues/detail?id=4079
Original author: https://code.google.com/u/118279007905392951376/

