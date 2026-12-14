# 10391: solve((2*x + 8)*exp(-6*x), x) can't find any solution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10391](https://github.com/sympy/sympy/issues/10391) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-01-14 |
| **Updated** | 2018-08-27 |

## Body

```
>>> solve((2*x + 8)*exp(-6*x), x)
[]
```

Obvious answer is -4.

(Tested in sympy live : Python console for SymPy 0.7.6 (Python 2.7.5))

