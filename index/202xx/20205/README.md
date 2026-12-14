# 20205: solveset can't solve equations in the form of (x - 1)**x = 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20205](https://github.com/sympy/sympy/issues/20205) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2020-10-05 |
| **Updated** | 2020-11-05 |

## Body

Generally, equations of ![image](https://user-images.githubusercontent.com/34944973/95037099-e0571880-0704-11eb-9698-3d1e0c487c2c.png) have the solution ![image](https://user-images.githubusercontent.com/34944973/95037143-fc5aba00-0704-11eb-8645-02df24caea5e.png)

I see solve is able to handle this, but solveset is not able to solve this type of equation
```
>>> solve((x - 1) ** x, x)
[1]
>>> solveset((x - 1) ** x, x)
ConditionSet(x, Eq((x - 1)**x, 0), Complexes)
```
