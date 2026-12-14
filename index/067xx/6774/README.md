# 6774: meijerg doesn't simplify to besselk

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6774](https://github.com/sympy/sympy/issues/6774) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals`, `simplify` |
| **Opened** | 2013-03-01 |
| **Updated** | 2021-11-19 |

## Body

```
In [53]: print integrate(besselk(2, z).diff(z), z)
meijerg(((), (1,)), ((1, 0, 0), ()), z**2/4)/4 + meijerg(((), (1,)), ((2, -1, 0), ()), z**2/4)/4

If this is the same as some other issue (like issue 6155 or issue 6156 ), please close as duplicate.
```

Original issue for #6774: http://code.google.com/p/sympy/issues/detail?id=3675
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #6155, #6156

