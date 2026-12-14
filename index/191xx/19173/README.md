# 19173: solve(2*x*y < z, x) unchanged

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19173](https://github.com/sympy/sympy/issues/19173) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2020-04-23 |
| **Updated** | 2020-04-23 |

## Body

Although `solve` (or the inequality handling parts) can resolve
```python
>>> solve(2*x<y,x)
x < y/2
```
if there is a more complex coefficient, it doesn't handle the factors with known sign which are not zero, It could divide by 2 in the following case:
```python
>>> solve(2*z*x<y,x)
2*x*z < y
```
