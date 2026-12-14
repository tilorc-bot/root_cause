# 27779: Sympy cannot solve inequities with multiple symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27779](https://github.com/sympy/sympy/issues/27779) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-03-17 |
| **Updated** | 2025-03-17 |

## Body

```
solve((t * (t + y * 2 - 1)) / 2 + x > 1000, t)
```

gives

```
NotImplementedError: 
The inequality, _x + x**2/2 + x*(2*_y - 1)/2 - 1000 > 0, cannot be
solved using solve_univariate_inequality.
```
