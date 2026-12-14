# 5490: Factor out old-style assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5490](https://github.com/sympy/sympy/issues/5490) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2011-05-19 |
| **Updated** | 2021-11-19 |

## Body

```
Putting all the code defining old-style assumptions in one place will sever the their tight coupling with the core and make it possible to create alternate implementations and define classes that don't have assumptions, cf. http://groups.google.com/group/sympy/msg/3f5bf77901f9b19c?hl=en_US%03f5bf77901f9b19c
```

Original issue for #5490: http://code.google.com/p/sympy/issues/detail?id=2391
Original author: https://code.google.com/u/101272611947379421629/
Original owner: https://code.google.com/u/101272611947379421629/

