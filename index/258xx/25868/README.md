# 25868: Slow expectation value calculation of `Max(X1, ..., Xn)` for uniform distribution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25868](https://github.com/sympy/sympy/issues/25868) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2023-11-04 |
| **Updated** | 2025-02-01 |

## Body

I'm trying to evaluate $E[X_1, \cdots, X_n]$ where each $X_i$ are iid uniform distribution of $[0, 1]$

```
from sympy import Max
from sympy.stats import Uniform, E

X1 = Uniform('X1', 0, 1)
X2 = Uniform('X2', 0, 1)
X3 = Uniform('X3', 0, 1)
X4 = Uniform('X4', 0, 1)
X5 = Uniform('X5', 0, 1)
%time display(E(Max(X1)))
%time display(E(Max(X1, X2)))
%time display(E(Max(X1, X2, X3)))
%time display(E(Max(X1, X2, X3, X4)))
%time display(E(Max(X1, X2, X3, X4, X5)))
```

and I can't get through the fifth iteration because of extreme slowdown

```
CPU times: user 89.6 ms, sys: 13 µs, total: 89.6 ms
Wall time: 89.7 ms
 
CPU times: user 113 ms, sys: 301 µs, total: 113 ms
Wall time: 113 ms
 
CPU times: user 767 ms, sys: 0 ns, total: 767 ms
Wall time: 768 ms
 
CPU times: user 5.81 s, sys: 9.92 ms, total: 5.82 s
Wall time: 5.82 s
```

I'd note that this has analytic solution $\frac{n}{n+1}$
