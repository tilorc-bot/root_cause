# 25711: solveset not excluding root that makes denominator 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25711](https://github.com/sympy/sympy/issues/25711) |
| **State** | open |
| **Labels** | `Wrong Result`, `solvers.solveset` |
| **Opened** | 2023-09-20 |
| **Updated** | 2023-09-22 |

## Body

from #25709 

```python
x = symobls('x', real=True)
e = - 2*x / (3*real_root(x**2 - 1, 3)**2) + (2 * real_root(x, 3)**2) / (3*x)
>>> 0 in sovleset(e, x, Reals)
True
>>> e.subs(x, 0) is S.NaN  # not a solution
True
```
