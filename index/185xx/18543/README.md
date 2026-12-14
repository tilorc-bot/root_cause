# 18543: limit_seq - AttributeError: 'NoneType' object has no attribute 'is_comparable'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18543](https://github.com/sympy/sympy/issues/18543) |
| **State** | open |
| **Labels** | `limits`, `series` |
| **Opened** | 2020-02-02 |
| **Updated** | 2020-05-09 |

## Body

I was testing the method `limit_seq`. I know the documentation says:

> Terms of alternating sign are also allowed, but more complex oscillatory behavior is not supported.

But I tried this example anyway:

```
import sympy as sp
n = sp.symbols("n")

expr = sp.cos(n * sp.pi / 2)
sp.limit_seq(expr)
```

Traceback:

```
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-20-ea81974d4d93> in <module>
----> 1 sp.limit_seq(expr)

/usr/local/lib/python3.7/dist-packages/sympy/series/limitseq.py in limit_seq(expr, n, trials)
    225             L2 = _limit_seq(expr.xreplace({n: n2}), n2, trials)
    226             if L1 != L2:
--> 227                 if L1.is_comparable and L2.is_comparable:
    228                     return AccumulationBounds(Min(L1, L2), Max(L1, L2))
    229                 else:

AttributeError: 'NoneType' object has no attribute 'is_comparable'
```

Shouldn't be there a check for `None`?
