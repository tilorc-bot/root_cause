# 6326: PolynomialRing should not derive from CharacteristicZero

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6326](https://github.com/sympy/sympy/issues/6326) |
| **State** | open |
| **Labels** | `Bug`, `imported` |
| **Opened** | 2012-04-14 |
| **Updated** | 2021-11-19 |

## Body

```
In the normal usage of the word, polynomial rings have characteristic zero iff the base ring has. However, the PolynomialRing class always derives from CharacteristicZero, and removing the base class causes coercion failures.

The documentation of CharacteristicZero says that it applies to rings with infinitely many elements, which is true for polynomial rings, but *not* the standard interpretation of characteristic zero. Maybe the base class should be renamed.
```

Original issue for #6326: http://code.google.com/p/sympy/issues/detail?id=3227
Original author: https://code.google.com/u/104531927090589914088/

