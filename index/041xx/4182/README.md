# 4182: simplify GoldenRation expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4182](https://github.com/sympy/sympy/issues/4182) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2008-09-05 |
| **Updated** | 2021-11-19 |

## Body

bc.. Currently:

```
In [1]: simplify(GoldenRatio**20 + 1/GoldenRatio**20)
Out[1]:
               40
1 + GoldenRatio
─────────────────
             20
  GoldenRatio

In [2]: simplify(GoldenRatio**4 - GoldenRatio)
Out[2]:
                          4
-GoldenRatio + GoldenRatio
```

However, it should get simplified to the result here (Scope section): http://reference.wolfram.com/mathematica/ref/GoldenRatio.html

p. Original issue for "#4182":https://github.com/sympy/sympy/issues/4182: "http://code.google.com/p/sympy/issues/detail?id=1083":http://code.google.com/p/sympy/issues/detail?id=1083

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

