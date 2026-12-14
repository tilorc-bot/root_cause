# 22259: solveset bug with sqrt

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22259](https://github.com/sympy/sympy/issues/22259) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2021-10-12 |
| **Updated** | 2021-12-12 |

## Body

```python
>>> x=Symbol('x')
>>> solveset(sqrt(x**2 - 2*x + 1)/Abs(x) - Abs(x - 1)/x, domain=S.Reals)
Union(Interval.open(-oo, 0), Interval.open(0, oo))
>>> (sqrt(x**2 - 2*x + 1)/Abs(x) - Abs(x - 1)/x).subs(x, -1)
4
```
