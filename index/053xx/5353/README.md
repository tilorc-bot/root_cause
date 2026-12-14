# 5353: Support for bitwise operations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5353](https://github.com/sympy/sympy/issues/5353) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `logic` |
| **Opened** | 2011-04-01 |
| **Updated** | 2024-12-21 |

## Body

```
sympy currently treats And and Or as logical operations (but a bit oddly, in that "x | 3" is parsed as "Or(x, 3)", however "x | 1" is parsed as "true").

Having a symbolic representation of bitwise operations that matches python's behaviour with |, &, ^ and ~ would be great! (I'm not sure how to do this without breaking backwards compatibility though with programs using those operators as boolean).
```

Original issue for #5353: http://code.google.com/p/sympy/issues/detail?id=2254
Original author: https://code.google.com/u/116979935720370605382/

