# 6345: Pretty printed roots don't use unicode symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6345](https://github.com/sympy/sympy/issues/6345) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2012-04-26 |
| **Updated** | 2021-11-19 |

## Body

```
This is similar to issue 5057 .  We get

In [478]: root(x, pi)
Out[478]: 
pi___
╲╱ x 

When we should get

π ___
╲╱ x
```

Original issue for #6345: http://code.google.com/p/sympy/issues/detail?id=3246
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5057

