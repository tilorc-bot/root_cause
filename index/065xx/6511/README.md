# 6511: Targed expansion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6511](https://github.com/sympy/sympy/issues/6511) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2012-10-01 |
| **Updated** | 2021-11-19 |

## Body

[We](https://groups.google.com/forum/?fromgroups=#!topic/sympy/pCcmpkhpbL8) want a way to expand something like

```python
(x + a)*(b + c + x + y) in only a, b, and c, resulting in x*(x + y) + x*b + a*b + x*c + a*c + a*(x + y).
```
```
Original issue for #6511: http://code.google.com/p/sympy/issues/detail?id=3412
Original author: https://code.google.com/u/asmeurer@gmail.com/
```
