# 4709: assumptions are ignored by subs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4709](https://github.com/sympy/sympy/issues/4709) |
| **State** | open |
| **Labels** | `Enhancement`, `Matching`, `assumptions`, `imported` |
| **Opened** | 2009-08-19 |
| **Updated** | 2021-11-19 |

## Body

```
If variables have assumptions on them, wouldn't it be a good idea to test
that those assumptions are not violated when doing a substitution?

>>> p=Symbol('p', positive=True)
>>> p.subs(p,-1)
-1

Or maybe there should be a check-assumptions option that is on by default.
It matters because if simplification has been done bases on assumptions,
then evaluating the final expression later will give unexpected results.

/c
```

Original issue for #4709: http://code.google.com/p/sympy/issues/detail?id=1610
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

