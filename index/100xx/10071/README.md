# 10071: solveset returns ConditionSet for solvable expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10071](https://github.com/sympy/sympy/issues/10071) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solveset` |
| **Opened** | 2015-10-29 |
| **Updated** | 2020-03-08 |

## Body

``` python
>>> eq = x**3 - 17*x**2 + 81*x - 118
>>> solveset(eq > 0, x, domain=S.Reals)
ConditionSet(x, x**3 - 17*x**2 + 81*x - 118 > 0, (-oo, oo))
```

The answer should be 

```
(RootOf(_x**3 - 17*_x**2 + 81*_x - 118, 0), RootOf(_x**3 - 17*_x**2 +
81*_x - 118, 1)) U (RootOf(_x**3 - 17*_x**2 + 81*_x - 118, 2), oo)
```

