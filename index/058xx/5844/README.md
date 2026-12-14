# 5844: should cancel expand exp?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5844](https://github.com/sympy/sympy/issues/5844) |
| **State** | open |
| **Labels** | `imported`, `polys` |
| **Opened** | 2011-10-18 |
| **Updated** | 2022-09-21 |

## Body

```
In the following I think I would prefer if cancel didn't expand the out exp:


    >>> eq
    exp((a*c + a*(b + 2) + c*(b + 2))/(a*c*(b + 2))) - 3
    >>> cancel(eq)
    exp(2/(a*(b + 2)))*exp(2/(c*(b + 2)))*exp(b/(a*(b + 2)))*exp(b/(c*(b + 2)))*exp(1/(b + 2)) - 3

Perhaps it could just have returned exp(...the cancelled arg...) - 3
```

Original issue for #5844: http://code.google.com/p/sympy/issues/detail?id=2745
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

