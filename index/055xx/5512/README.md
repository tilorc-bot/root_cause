# 5512: Printing performance (_compare_pretty)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5512](https://github.com/sympy/sympy/issues/5512) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2011-05-23 |
| **Updated** | 2015-04-17 |

## Body

```
I had a performace problem when generating some code, profiled, and found that 60% of total run time was spent in basic.py:254 _compare_pretty(). Turning off this check sped up ccode() from 18 to 3.8 seconds in my test. Since I don't need to read the generated code, I would like a way to turn it off.

If you like, I can write a patch for this, but I'd like suggestions on how the configuration should be managed.
```

Original issue for #5512: http://code.google.com/p/sympy/issues/detail?id=2413
Original author: https://code.google.com/u/107978208786843979508/

