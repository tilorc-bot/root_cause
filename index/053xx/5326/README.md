# 5326: Numerical integration of 2 and 3 dimensional integrals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5326](https://github.com/sympy/sympy/issues/5326) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2011-03-24 |
| **Updated** | 2021-11-19 |

## Body

```
Sympy only handles 1-D integrals numerically.  The underlying mpmath functions can also handle 2 and 3 dimensional integrals.
Is it merely a matter of enhancing do_integral in evalf.py to handle more dimensions, or are there more complex issues involved?  (A simple hack to handle 2-d integration seems to work)
```

Original issue for #5326: http://code.google.com/p/sympy/issues/detail?id=2227
Original author: https://code.google.com/u/103303979419088089892/

