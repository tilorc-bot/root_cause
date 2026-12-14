# 21571: powsimp(sqrt(x*y)/(x*y)) unchanged

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21571](https://github.com/sympy/sympy/issues/21571) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-06-04 |
| **Updated** | 2021-06-13 |

## Body

```python
>>> x,y = var('x y',real=True)
e = sqrt(x*y)/x/y
>>> powsimp(e)
sqrt(x*y)/(x*y)
>>> 1/powsimp(1/e)
1/sqrt(x*y)
```
That inversion trick works even if there is not an exact match of the base and the numerator
```python
>>> e *= 2
>>> 1/powsimp(1/e)
2/sqrt(x*y)
```
