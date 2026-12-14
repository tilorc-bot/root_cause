# 7015: Issues with assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7015](https://github.com/sympy/sympy/issues/7015) |
| **State** | open |
| **Labels** | `assumptions`, `imported` |
| **Opened** | 2013-06-30 |
| **Updated** | 2022-09-21 |

## Body

```
Just some things I am noticing about assumptions as I go through it.

- The handlers are staticmethods. This is silly. They should be regular methods.

- You should be able to register multiple handlers. This does raise the question of what to do with the result, though, especially if they disagree.
```

Original issue for #7015: http://code.google.com/p/sympy/issues/detail?id=3916
Original author: https://code.google.com/u/asmeurer@gmail.com/

