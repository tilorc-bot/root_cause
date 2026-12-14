# 6873: AttributeError: 'mpc' object has no attribute '_mpf_' with atan2.evalf()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6873](https://github.com/sympy/sympy/issues/6873) |
| **State** | open |
| **Labels** | `Bug`, `Could Close`, `core.evalf`, `imported` |
| **Opened** | 2013-04-23 |
| **Updated** | 2021-11-19 |

## Body

```
In [43]: atan2(I, -1).evalf()
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-43-2960eed9b6bb> in <module>()
----> 1 atan2 (I ,-Integer (1 )).evalf ()

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/evalf.pyc in evalf(self, n, subs, maxn, chop, strict, quad, verbose)
   1281         except NotImplementedError:
   1282             # Fall back to the ordinary evalf
-> 1283             v = self._eval_evalf(prec)
   1284             if v is None:
   1285                 return self

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.pyc in _eval_evalf(self, prec)
    394         try:
    395             mpmath.mp.prec = prec
--> 396             v = func(*args)
    397         finally:
    398             mpmath.mp.prec = orig

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/mpmath/ctx_mp.pyc in atan2(ctx, y, x)
    255         x = ctx.convert(x)
    256         y = ctx.convert(y)
--> 257         return ctx.make_mpf(libmp.mpf_atan2(y._mpf_, x._mpf_, *ctx._prec_rounding))
    258
    259     def psi(ctx, m, z):

AttributeError: 'mpc' object has no attribute '_mpf_'
```

Original issue for #6873: http://code.google.com/p/sympy/issues/detail?id=3774
Original author: https://code.google.com/u/asmeurer@gmail.com/

