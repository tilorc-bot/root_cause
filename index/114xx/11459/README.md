# 11459: trigsimp should simplify complex exponentials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11459](https://github.com/sympy/sympy/issues/11459) |
| **State** | open |
| **Labels** | `Needs Decision`, `simplify` |
| **Opened** | 2016-08-01 |
| **Updated** | 2020-06-27 |

## Body

```
In [16]: cos(x).rewrite(exp)
Out[16]:
 ⅈ⋅x    -ⅈ⋅x
ℯ      ℯ
──── + ─────
 2       2

In [17]: trigsimp(cos(x).rewrite(exp))
Out[17]:
 ⅈ⋅x    -ⅈ⋅x
ℯ      ℯ
──── + ─────
 2       2
```

