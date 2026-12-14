# 5918: simplify(sqrt(x**2)) does not yield x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5918](https://github.com/sympy/sympy/issues/5918) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported`, `simplify` |
| **Opened** | 2011-11-02 |
| **Updated** | 2021-11-19 |

## Body

```
>>> global_assumptions.add(Q.positive(x))
>>> print simplify(sqrt(x**2))
(x**2)**(1/2)
```

Original issue for #5918: http://code.google.com/p/sympy/issues/detail?id=2819
Original author: https://code.google.com/u/103534813873957445758/

