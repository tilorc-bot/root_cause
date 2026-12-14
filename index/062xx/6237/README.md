# 6237: polys expanded representation problem

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6237](https://github.com/sympy/sympy/issues/6237) |
| **State** | open |
| **Labels** | `Bug`, `Wrong Result`, `imported`, `polys` |
| **Opened** | 2012-03-11 |
| **Updated** | 2021-11-19 |

## Body

```
There is something a little strange about the expanded representation of the following after replacing `x` with `-y+2`:

    >>> Poly(x**2 + 2*x*y + y**2 - 4, x, y, domain='ZZ').subs(x, -y+2)
    Poly(-y + 2**2 + 2*-y + 2*y + y**2 - 4, -y + 2, y, domain='ZZ')

Notice all the unevaluated terms (`2**2` should be `4`, `2*-y` should be `-2*y` and cancel the `2*y`, ...)

The expanded form should be zero:

    >>> _.as_expr()
    y**2 + 2*y*(-y + 2) + (-y + 2)**2 - 4
    >>> _.expand()
    0
```

Original issue for #6237: http://code.google.com/p/sympy/issues/detail?id=3138
Original author: https://code.google.com/u/117933771799683895267/

