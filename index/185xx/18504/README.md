# 18504: diophantine returns permutations when permute=False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18504](https://github.com/sympy/sympy/issues/18504) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2020-01-28 |
| **Updated** | 2020-03-06 |

## Body

For `binary_quadratic` types, permutations of the solution are returned. This feature may apply to other types, too:
```python
>>> diophantine(x**2+y**2-15**2)
{(-12, -9), (9, -12), (0, 15), (-15, 0), (15, 0), (-9, -12), (0, -15), (-12, 9),
 (-9, 12), (12, -9), (12, 9), (9, 12)}
```
It seems like only the base solution should be returned in this case and the permutations when `permute=True`:
```
>>> set([tuple(sorted([abs(i) for i in i])) for i in _])
{(0, 15), (9, 12)}
```
