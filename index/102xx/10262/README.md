# 10262: adding order term takes ridiculous amount of time

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10262](https://github.com/sympy/sympy/issues/10262) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2015-12-15 |
| **Updated** | 2019-03-21 |

## Body

```
In [1]: l = list(x**i for i in range(1000))

In [2]: time _ = Add(*l)
CPU times: user 144 ms, sys: 44 ms, total: 188 ms
Wall time: 147 ms

In [3]: l.append(O(x**1001))

In [4]: time _ = Add(*l)
CPU times: user 28.9 s, sys: 28 ms, total: 28.9 s
Wall time: 28.9 s
```

