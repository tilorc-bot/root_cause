# 5039: Improvements for physical units

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5039](https://github.com/sympy/sympy/issues/5039) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `physics.units` |
| **Opened** | 2010-05-16 |
| **Updated** | 2021-11-19 |

## Body

```
I improved the old Unit class in order to add some physical properties and
comfort, like dimension, prefixes…
It works fine with other sympy tools like solve or integrate, but there are
still some points to improve (see also http://groups.google.com/group/sympy/browse_frm/thread/b69c6a1b36c288c9 ).
Comments are welcome to improve the code and be sure the way to implement
is good.

There are three (four when code will be finished) base classes: Dimension,
Prefix, Unit (and Quantity).

At the end, physical constants and some units are not well defined.

I attach also some tests (I will write other tests after ending the code).
```

Original issue for #5039: http://code.google.com/p/sympy/issues/detail?id=1940
Original author: https://code.google.com/u/112206889184236435643/

