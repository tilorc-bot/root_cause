# 10688: Not able to solve some  `const**(symbol)`  type equation. 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10688](https://github.com/sympy/sympy/issues/10688) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2016-02-25 |
| **Updated** | 2019-03-19 |

## Body

```
>>> print solveset(5**(x**2) - 5**(6-x),x, S.Reals)
ConditionSet(x, Eq(5**(x**2) - 5**(-x + 6), 0), (-oo, oo))

>>> print solveset(5**(x**2) - 5**(6-x),x)
ConditionSet(x, Eq(5**(x**2) - 5**(-x + 6), 0), Complexes((-oo, oo) x (-oo, oo), False))

```

Reals solution is `-3,2`
Complex solution is 
`-1/2 - 1/2*( sqrt(25+(8*i*n*π)/(log(5))))` and `1/2 *(-1+sqrt(25+(8*i*n*π)/(log(5))))` 

