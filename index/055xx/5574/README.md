# 5574: _new_rawargs (or similar) could sort args

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5574](https://github.com/sympy/sympy/issues/5574) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `imported` |
| **Opened** | 2011-06-11 |
| **Updated** | 2021-11-19 |

## Body

```
This assertion fails because _new_rawargs is being used in primitive.
    >>> assert (3*x + 6*y).primitive() == (3, x + 2*y)
    Traceback (most recent call last):
      File "<stdin>", line 1, in <module>
    AssertionError
    >>> (3*x + 6*y).primitive()
    (3, x + 2*y)
    >>> _[1].args
    (x, 2*y)
    >>> (x+2*y).args
    (2*y, x)

When the ordering of terms might change because of changes to terms/factors then _new_rawargs should not be used. It should only be used when recombining original terms in the same order that they appeared in the args of the expression.
```

Original issue for #5574: http://code.google.com/p/sympy/issues/detail?id=2475
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

