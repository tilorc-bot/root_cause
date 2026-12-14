# 6260: solve doesn't return conditions where solution might apply (was: multiplication by I breaks solve)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6260](https://github.com/sympy/sympy/issues/6260) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2012-03-18 |
| **Updated** | 2020-03-07 |

## Body

```
In [37]: print w1
sqrt((z + 2)/(z - 2))

In [38]: solve(w1 - w, z)
Out[38]: 
⎡  ⎛ 2    ⎞⎤
⎢2⋅⎝w  + 1⎠⎥
⎢──────────⎥
⎢   2      ⎥
⎣  w  - 1  ⎦

In [39]: solve(w1*I - w, z)
Out[39]: []

If I absorb it in as sqrt(-1), it works:

In [35]: w2 = sqrt((z + 2)/(2 - z))

In [36]: solve(w2 - w, z)
Out[36]: 
⎡  ⎛ 2    ⎞⎤
⎢2⋅⎝w  - 1⎠⎥
⎢──────────⎥
⎢   2      ⎥
⎣  w  + 1  ⎦
```

Original issue for #6260: http://code.google.com/p/sympy/issues/detail?id=3161
Original author: https://code.google.com/u/asmeurer@gmail.com/

