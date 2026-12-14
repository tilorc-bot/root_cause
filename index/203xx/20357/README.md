# 20357: Could AccumBounds use maximum/minimum?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20357](https://github.com/sympy/sympy/issues/20357) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2020-10-29 |
| **Updated** | 2020-11-01 |

## Body

We have

```py
>>> limit(sin(x) + cos(x), x, oo)
AccumBounds(-2, 2)
```

But it is actually limited by +/-sqrt(2). The `maximum` and `minimum` functions can compute this:

```py
>>> maximum(sin(x) + cos(x), x)
sqrt(2)
>>> minimum(sin(x) + cos(x), x)
-sqrt(2)
```

Can we use this in the general case?

Also, `sin(oo) + cos(oo)` has the same problem, but fixing that would be harder, because it's basically `AccumBounds(1, 1) + AccumBounds(1, 1)`. 
