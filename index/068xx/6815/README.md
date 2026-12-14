# 6815: Integrals over non-interval sets

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6815](https://github.com/sympy/sympy/issues/6815) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `integrals`, `sets` |
| **Opened** | 2013-03-27 |
| **Updated** | 2021-11-19 |

## Body

```
integrate supports the following syntax

integrate(integrand, (symbol, set))
e.g.
integrate(x**2, (x, Interval(0, 1)))

But only when the set is of type Interval.  It produces errors on other types of sets.

It would be convenient if this syntax would also support sets of type Union and FiniteSet.  Currently this logic appears to live in sympy/integrals/integrals.py:_process_limits()
```

Original issue for #6815: http://code.google.com/p/sympy/issues/detail?id=3716
Original author: https://code.google.com/u/109882876523836932473/

