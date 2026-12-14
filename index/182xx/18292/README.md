# 18292: Division inconsistency: /0 -> zoo but /0.0 -> inf

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18292](https://github.com/sympy/sympy/issues/18292) |
| **State** | open |
| **Labels** | `floats` |
| **Opened** | 2020-01-11 |
| **Updated** | 2021-11-09 |

## Body

Is there a reason why these two evaluate differently?

```
>>> sympy.sympify('a/0')
zoo*a
>>> sympy.sympify('a/0.0')
inf*a
```
