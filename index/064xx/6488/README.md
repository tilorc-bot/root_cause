# 6488: Move trace.py out of sympy/core

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6488](https://github.com/sympy/sympy/issues/6488) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2012-08-29 |
| **Updated** | 2021-11-19 |

## Body

```
Basically trace.py should not be in sympy/core. There was some discussion on the email list [1] about where this should go that wasn't really resolved, but I think any of the options is better than in core. This will save us having to do some sort of deprecation in the future.

[1] https://groups.google.com/forum/#!topic/sympy/9suvlKijbls
```

Original issue for #6488: http://code.google.com/p/sympy/issues/detail?id=3389
Original author: https://code.google.com/u/113046012287564521760/

