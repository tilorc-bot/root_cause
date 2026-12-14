# 25765: Abs doesn't evaluate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25765](https://github.com/sympy/sympy/issues/25765) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2023-10-06 |
| **Updated** | 2025-11-19 |

## Body

Compare `sqrt` and `Abs`:
```python
>>> sqrt(x+pi).n()
1.77245385090552*(0.318309886183791*x + 1)**0.5

>>> Abs(-sqrt(2)*t - t + 2/(sqrt(2) + 2) + 2*sqrt(2)/(sqrt(2) + 2) + 1).n()
Abs(-sqrt(2)*t - t + 2/(sqrt(2) + 2) + 2*sqrt(2)/(sqrt(2) + 2) + 1)  <------ unchanged

>>> abs(_.args[0].n())
Abs(2.41421356237309*t - 2.4142135623731)  <------ expected
```
