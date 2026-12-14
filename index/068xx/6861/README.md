# 6861: don't process powers with base of 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6861](https://github.com/sympy/sympy/issues/6861) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2013-04-16 |
| **Updated** | 2021-11-19 |

## Body

```
>>> powsimp(0**(x+1))
0**(x + 1)
>>> expand(_)
0 <============= not true if x=-1
>>> 0**x*0**y
0**x*0**y
>>> powsimp(_)
0**(x + y)  <== not true if x = -y

I'm not sure what would break, but it seems like nothing should be done to powers that have 0 and the base.
```

Original issue for #6861: http://code.google.com/p/sympy/issues/detail?id=3762
Original author: https://code.google.com/u/117933771799683895267/

