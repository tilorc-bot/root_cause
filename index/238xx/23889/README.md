# 23889: solve does not simplify solutions from poly solvers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23889](https://github.com/sympy/sympy/issues/23889) |
| **State** | open |
| **Labels** | `Performance`, `simplify`, `solvers`, `solvers.solve` |
| **Opened** | 2022-08-08 |
| **Updated** | 2022-08-22 |

## Body

`solve`, when using the poly solvers, is not simplifying the results:
```python
>>> var('x y a b c R')
(x, y, a, b, c, R)
>>> yes=list(ordered(set(flatten(solve([x**2 + y**2 - R**2, a*x + b*y - c], x, y)))))
>>> no = list(ordered(set(flatten(solve([x**2 + y**2 - R**2, a*x + b*y - c], x, y, simplify=False)))))
>>> assert yes == no
>>> count_ops(yes)
96
>>> count_ops([simplify(i) for i in yes])
72
```
