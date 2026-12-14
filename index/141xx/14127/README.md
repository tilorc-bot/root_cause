# 14127: x**x cannot be numerically integrated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14127](https://github.com/sympy/sympy/issues/14127) |
| **State** | open |
| **Labels** | `core.evalf`, `integrals`, `integrals.risch` |
| **Opened** | 2018-02-09 |
| **Updated** | 2025-03-13 |

## Body

```
>>> integrate(x**x, (x, 1, 2)).evalf()
Integral(x**x, (x, 1, 2))
>>> integrate(x**x, (x, -4, 2)).evalf()
Integral(x**x, (x, -4, 2))
```


