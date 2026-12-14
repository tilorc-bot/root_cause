# 6613: solve() makes your system crash.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6613](https://github.com/sympy/sympy/issues/6613) |
| **State** | open |
| **Labels** | `polys`, `solvers.solve` |
| **Opened** | 2012-11-21 |
| **Updated** | 2020-03-07 |

## Body

```
(x and y are symbols)

When you enter (in sympy 0.7.2)

solve([302964416*x**2 - 35021264*x + 1248879657*y**2 - 9998987926, 895613949*x**2 - 273830224*x*y + 530506983*y**2 - 1000000 - exp(x)], y, x)

python starts to eat all your available RAM.
```

Original issue for #6613: http://code.google.com/p/sympy/issues/detail?id=3514
Original author: https://code.google.com/u/103368556974859032297/

