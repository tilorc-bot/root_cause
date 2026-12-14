# 6914: Factors should not divide out zeros

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6914](https://github.com/sympy/sympy/issues/6914) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2013-05-11 |
| **Updated** | 2021-11-19 |

## Body

```
>>> Factors(0).div(Factors(0))
(Factors({}), Factors({}))

Like the following, perhaps the best thing to do is nothing

>>> Factors(0).div(Factors(oo))
(Factors({0: 1}), Factors({oo: 1}))

The error will be raised when the expression is rebuilt.
```

Original issue for #6914: http://code.google.com/p/sympy/issues/detail?id=3815
Original author: https://code.google.com/u/117933771799683895267/

