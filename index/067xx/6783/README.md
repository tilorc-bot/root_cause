# 6783: Get rid of confusing assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6783](https://github.com/sympy/sympy/issues/6783) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2013-03-06 |
| **Updated** | 2021-11-19 |

## Body

```
The assumptions comparable, bounded, unbounded, and infinitesimal are confusing and of questionable use.  They generally don't mean what you might guess they mean. Comparable doesn't exist in the new assumptions.  Bounded and infinitesimal do.  I think we should either rename these or delete them.
```

Original issue for #6783: http://code.google.com/p/sympy/issues/detail?id=3684
Original author: https://code.google.com/u/asmeurer@gmail.com/

