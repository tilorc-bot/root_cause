# 5514: Poly(x, x) * I != I * Poly(x, x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5514](https://github.com/sympy/sympy/issues/5514) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys` |
| **Opened** | 2011-05-23 |
| **Updated** | 2021-11-19 |

## Body

```
In [1]: Poly(x, x) * I
Out[1]: Poly(I*x, x, domain='EX')

In [2]: I * Poly(x, x) 
Out[2]: ⅈ⋅Poly(x, x, domain='ZZ')
```

Original issue for #5514: http://code.google.com/p/sympy/issues/detail?id=2415
Original author: https://code.google.com/u/101272611947379421629/
Original owner: https://code.google.com/u/101272611947379421629/

