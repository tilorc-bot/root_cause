# 6766: getting consistent output from solve until a Solution class is available

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6766](https://github.com/sympy/sympy/issues/6766) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2013-02-25 |
| **Updated** | 2020-03-07 |

## Body

```
I don't see why the output in one case is a list and in the other is a dictionary

>>> v = symbols('V_1:9')
>>> solve(v[0]/s-x/s, v)
{V_1: x}
>>> solve(v[0]-x/s,v)
[{V_1: x/s}]
```

Original issue for #6766: http://code.google.com/p/sympy/issues/detail?id=3667
Original author: https://code.google.com/u/117933771799683895267/

