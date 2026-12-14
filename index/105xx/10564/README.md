# 10564: solveset(exp(x)*(1-x), x, S.Reals) does not give {0}

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10564](https://github.com/sympy/sympy/issues/10564) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2016-02-11 |
| **Updated** | 2019-03-20 |

## Body

Curious that a solution is obtained for one case but not the other:

``` python
>>> var('x')
x
>>> eq = exp(x)*(1 - x)
>>> solveset(eq - 1, x, S.Reals)
ConditionSet(x, Eq((-x + 1)*exp(x) - 1, 0), (-oo, oo))
>>> solveset(eq, x, S.Reals)
{1}
```

