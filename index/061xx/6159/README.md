# 6159: use of evalf() needs review

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6159](https://github.com/sympy/sympy/issues/6159) |
| **State** | open |
| **Labels** | `Bug`, `core.evalf`, `imported` |
| **Opened** | 2012-02-12 |
| **Updated** | 2021-11-19 |

## Body

In numbers, there are many cases where evalf() is being used  only to test if something reduces to a Number. It seems that these instances could be changed to evalf(1) to speed them up.

Also, evalf() is being used to compute a value that is used in an expression without testing to see what precision is needed. I don't recall at the moment whether this will truncate any existing high-precision Floats in the expression to 15-digits:

```
>>> pi + Float('.1',22)
0.1 + pi
>>> _.n()
3.24159265358979
```

Perhaps if the precision is None then the needed precision could be autodetected rather than defaulting to 15.

Original issue for #6159: http://code.google.com/p/sympy/issues/detail?id=3060
Original author: https://code.google.com/u/117933771799683895267/

