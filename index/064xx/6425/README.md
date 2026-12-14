# 6425: Do a better job of print results of factorint(visual=True)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6425](https://github.com/sympy/sympy/issues/6425) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2012-07-15 |
| **Updated** | 2021-11-19 |

## Body

```
In [52]: print factorint(2**64 - 1, visual=True)
17**1*257**1*3**1*5**1*641**1*65537**1*6700417**1

In [53]: print factorint(2**64 - 1, visual=True).args
(3**1, 5**1, 17**1, 257**1, 641**1, 65537**1, 6700417**1)

The args of the Mul are sorted, but they don't print that way.
```

Original issue for #6425: http://code.google.com/p/sympy/issues/detail?id=3326
Original author: https://code.google.com/u/asmeurer@gmail.com/

