# 5570: assumptions for functions to be discontinuous, first derivative discontinuous, second etc.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5570](https://github.com/sympy/sympy/issues/5570) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2011-06-10 |
| **Updated** | 2021-11-19 |

## Body

```
Some simplifications can be carried over in expressions containing undefined functions if continuity of derivatives is assumed, but there should be an assumption to tell sympy that it does not hold.

This came up in issue 4534 .
```

Original issue for #5570: http://code.google.com/p/sympy/issues/detail?id=2471
Original author: https://code.google.com/u/115599828448622896355/
Referenced issues: #4534
Original owner: https://code.google.com/u/115599828448622896355/

