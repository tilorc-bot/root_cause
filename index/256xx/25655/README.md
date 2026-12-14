# 25655: don't add explicit (nan, True) to Piecewise after simplifying

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25655](https://github.com/sympy/sympy/issues/25655) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise` |
| **Opened** | 2023-09-08 |
| **Updated** | 2023-09-10 |

## Body

```python
>>> Piecewise((1, x< 1))
Piecewise((1, x < 1))
>>> _.simplify()
Piecewise((1, x < 1), (nan, True))
```
