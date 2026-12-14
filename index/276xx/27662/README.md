# 27662: satask(Q.finite(x*y), ~Q.finite(x) & Q.zero(y)) wrongly raiseses inconsistent assumptions exception

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27662](https://github.com/sympy/sympy/issues/27662) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions`, `assumptions.satask`, `assumptions.sathandlers` |
| **Opened** | 2025-02-25 |
| **Updated** | 2026-08-06 |

## Body

```python
from sympy import ask, Q, symbols
from sympy.assumptions.satask import satask

x,y = symbols('x y')
satask(Q.finite(x*y), ~Q.finite(x) & Q.zero(y)) # wrongly raises 'ValueError: Inconsistent assumptions'
```

`~Q.finite(x)` and  `Q.zero(y)` clearly aren't inconsistent as they're assumptions on completely different variables. 

```python
satask(~Q.finite(x) & Q.zero(y)) # gives None as expected 
satask(~Q.finite(x) & Q.zero(y) & Q.finite(x*y)) # wrongly gives false
satask(~Q.finite(x) & Q.zero(y) & ~Q.finite(x*y)) # also wrongly gives false
```

Note that `x*y` is undefined for x=0 and infinite y. Queries involving undefined quantities should return None.

---
Thank you @Jatinbhardwaj-093 for noticing this bug. 
