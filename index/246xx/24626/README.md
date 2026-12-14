# 24626: as_set doesn't look at assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24626](https://github.com/sympy/sympy/issues/24626) |
| **State** | open |
| **Labels** | `assumptions`, `core` |
| **Opened** | 2023-01-29 |
| **Updated** | 2023-04-20 |

## Body


``` py
x = sympy.var('x', integer=True, positive=True)
ineq_1 = (1<=3/x).as_set()
ineq_2 = (x<=3).as_set()
```
``` py
display(ineq_1)
```
$\left(0, 3\right]$
``` py
# I expect the same result as ineq_1, but ...
display(ineq_2)
```
$\left(-\infty, 3\right]$
``` py
display(ineq_1.is_proper_subset(ineq_2))
```
$True$
``` py
# I expect True, but ...
display(ineq_2.is_proper_subset(ineq_1))
```
$False$
