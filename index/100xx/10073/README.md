# 10073: 1/(-ln(35) + 2*sqrt(3)) > 0.1 evaluates but 1/(-ln(35) + 2*sqrt(4)) > 0.1 does not

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10073](https://github.com/sympy/sympy/issues/10073) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2015-10-29 |
| **Updated** | 2019-05-17 |

## Body

As reported on the mailing list

```
In [5]: 1/(-ln(35) + 2*sqrt(4)) > 0.1
Out[5]:
     1
──────────── > 0.1
-log(35) + 4

In [6]: 1/(-ln(35) + 2*sqrt(3)) > 0.1
Out[6]: False
```

The former should be True.

I dig into it, and it's coming from `Expr._eval_is_positive` where it calls `_eval_evalf(2)` on the expression. We have

```
In [8]: (-0.1 + 1/(-log(35) + 4))._eval_evalf(2)
Out[8]: zoo

In [9]: (-0.1 + 1/(-log(35) + 2*sqrt(3)))._eval_evalf(2)
Out[9]: -0.e+0
```

The `zoo._prec` is then checked, which raises AttributeError, so the routine returns None.

I think the routine would do the right thing if it weren't for this (if I comment out that check, it works and gives the right answer). So, in my view, the problem is that `_eval_evalf()` is returning `zoo`, which isn't a Float. 

Not sure what the right fix is. Probably one of these:
1. Make `_eval_evalf()` only return floats (i.e., make some floating point zoo, or use `+inf` or `nan`).
2. Make `zoo` a `Float`.
3. Don't assume that the result of `_eval_evalf()` will have `_prec`, or at least don't assume that if it doesn't that the rest of the routine will fail in `Expr._eval_positive`.

