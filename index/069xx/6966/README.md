# 6966: diff shouldn't evaluate Sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6966](https://github.com/sympy/sympy/issues/6966) |
| **State** | open |
| **Labels** | `Bug`, `concrete`, `imported` |
| **Opened** | 2013-06-05 |
| **Updated** | 2021-11-19 |

## Body

```
From the mailing list:

In [2]: a_k = Sum(-q_i*z_i/k,(i,1,m))

In [3]: a_k.diff(z_i)
Out[3]:
-m⋅qᵢ
─────
  k

It would be better to return the Sum unevalauted.
```

Original issue for #6966: http://code.google.com/p/sympy/issues/detail?id=3867
Original author: https://code.google.com/u/asmeurer@gmail.com/

