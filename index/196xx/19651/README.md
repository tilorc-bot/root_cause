# 19651: integrate((sin(t)**2 + 2*cos(t))*sqrt(3*sin(t)**2 + 1), (t, 0, 2*pi)) gets stuck

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19651](https://github.com/sympy/sympy/issues/19651) |
| **State** | open |
| **Labels** | `Performance`, `integrals` |
| **Opened** | 2020-06-26 |
| **Updated** | 2021-11-30 |

## Body

SymPy gets stuck when evaluating this integral:
```python
>>> from sympy.abc import t
>>> from sympy import sin, cos, sqrt, pi
>>> integrate((sin(t)**2 + 2*cos(t))*sqrt(3*sin(t)**2 + 1), (t, 0, 2*pi))
```
