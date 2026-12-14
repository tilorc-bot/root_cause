# 2865: gruntz doesn't work properly for big-O with point!=0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2865](https://github.com/sympy/sympy/issues/2865) |
| **State** | open |
| **Labels** | `Wrong Result`, `series` |
| **Opened** | 2014-02-02 |
| **Updated** | 2021-11-19 |

## Body

```
In [4]: gruntz(O(1/x, (x, oo)), x, 0)
Out[4]: 0

In [5]: gruntz(O(x, (x, oo)), x, 0)
Out[5]: 0
```

`limit` is broken too:

```
In [3]: limit(O(1/x, (x, oo)), x, 0)
Out[3]: O(1; x → ∞)
```

We should fix `gruntz` and remove `if e.is_Order` heuristics from `limit`.

