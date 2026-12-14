# 10191: Bug in rs_series

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10191](https://github.com/sympy/sympy/issues/10191) |
| **State** | open |
| **Labels** | `ringseries` |
| **Opened** | 2015-12-03 |
| **Updated** | 2025-02-25 |

## Body

`rs_series` misses a term for this input:

```
In [88]: rs_series(sin(a**QQ(3,7))*exp(a + b**QQ(6,7)), a,2)
Out[88]: -1/6*a**(9/7)*exp(b**(6/7)) + a**(3/7)*exp(b**(6/7))

In [89]: (sin(a**QQ(3,7))*exp(a + b**QQ(6,7))).series(a,0,2)
Out[89]: a**(3/7)*exp(b**(6/7)) - a**(9/7)*exp(b**(6/7))/6 + a**(10/7)*exp(b**(6/7)) + O(a**2)
```

