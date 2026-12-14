# 7121: powdenest won't denest a power

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7121](https://github.com/sympy/sympy/issues/7121) |
| **State** | open |
| **Labels** | `assumptions`, `simplify` |
| **Opened** | 2013-09-17 |
| **Updated** | 2019-04-16 |

## Body

```
In [5]: powdenest(S("-8*2**(2/3)/(3*nu**(1/3)*(y_i - 1)**(22/3)*((y_i - 1)**(-8/3))**(7/4))"), force=True)
Out[5]:
                   2/3
               -8⋅2
─────────────────────────────────────
                                  7/4
  3 ___         22/3 ⎛     1     ⎞
3⋅╲╱ ν ⋅(yᵢ - 1)    ⋅⎜───────────⎟
                     ⎜        8/3⎟
                     ⎝(yᵢ - 1)   ⎠

The ((y_i - 1)**(-8/3))**(7/4)) should have been denested.
```

Original issue for #7121: http://code.google.com/p/sympy/issues/detail?id=4022
Original author: https://code.google.com/u/asmeurer@gmail.com/

