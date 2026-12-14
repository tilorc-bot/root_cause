# 6890: AttributeError: 'Mul' object attribute 'is_commutative' is read-only, when a try to do sympy.integrate()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6890](https://github.com/sympy/sympy/issues/6890) |
| **State** | open |
| **Labels** | `Bug`, `Could Close`, `NonCommutative`, `core`, `imported` |
| **Opened** | 2013-04-30 |
| **Updated** | 2021-11-19 |

## Body

```
My version is 0.7.2-git:
I think there is a bug in:
sympy\core\operations.py, line 57,
where it is:
    obj.is_commutative = is_commutative
should be:
    obj.__class__.is_commutative = is_commutative

I searched everywhere in all the other .py files and this was the only spot I could find this attempt to change obj.is_commutative.

Please, let me know if you need files etc...
```

Original issue for #6890: http://code.google.com/p/sympy/issues/detail?id=3791
Original author: https://code.google.com/u/106169881325395454065/

