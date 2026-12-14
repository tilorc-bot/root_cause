# 22843: Ordering of roots in solveset

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22843](https://github.com/sympy/sympy/issues/22843) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2022-01-12 |
| **Updated** | 2022-01-12 |

## Body

I am not sure is it bug or feature, but it is not convenient. While solving quadratic equation (for example) `solveset` gives root in some order, when I convert its output to the tuple (for extracting particular root) the order of roots is changed. 
```
s = solveset(x**2-2, x)
print(s)
print(tuple(s))
```
Output:
```
{-sqrt(2), sqrt(2)}
(sqrt(2), -sqrt(2))
```
