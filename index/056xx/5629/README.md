# 5629: collect shouldn't consider a collection a success unless something was collected...right?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5629](https://github.com/sympy/sympy/issues/5629) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2011-06-29 |
| **Updated** | 2021-11-19 |

## Body

```
>>> collect(e+a*b, [aA**3/Re, b])
    D**3*a/Re + a*b + aA**3*b/Re

The docstring says that patterns are handled in the order given, but the aA**3/Re didn't collect anything so it shouldn't disallow b from returning

    D**3*a/Re + b*(a + aA**3/Re)
```

Original issue for #5629: http://code.google.com/p/sympy/issues/detail?id=2530
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

