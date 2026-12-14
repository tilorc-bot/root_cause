# 6835: big numbers fail

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6835](https://github.com/sympy/sympy/issues/6835) |
| **State** | open |
| **Labels** | `Enhancement`, `assumptions`, `imported` |
| **Opened** | 2013-04-08 |
| **Updated** | 2026-11-23 |

## Body


I'm not sure if this is an issue for mpmath instead, but I'll post it here since I encountered it while using SymPy. The traceback I get from SymPy is different than the one I get from mpmath's trunk, anyway. Here is the error (from a regular python session, so the traceback is more compact than IPython):
```
>>> from sympy import exp, E
>>> sk = exp(exp(exp(exp(7.705))))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/tmp/sy/local/lib/python2.7/site-packages/sympy/core/cache.py", line 92, in wrapper
    func_cache_it_cache[k] = r = func(*args, **kw_args)
  File "/tmp/sy/local/lib/python2.7/site-packages/sympy/core/function.py", line 287, in __new__
    return result.evalf(mlib.libmpf.prec_to_dps(pr))
  File "/tmp/sy/local/lib/python2.7/site-packages/sympy/core/evalf.py", line 1280, in evalf
    result = evalf(self, prec + 4, options)
  File "/tmp/sy/local/lib/python2.7/site-packages/sympy/core/evalf.py", line 1180, in evalf
    r = rf(x, prec, options)
  File "/tmp/sy/local/lib/python2.7/site-packages/sympy/core/evalf.py", line 1150, in <lambda>
    evaluate=False), prec, options),
  File "/tmp/sy/local/lib/python2.7/site-packages/sympy/core/evalf.py", line 672, in evalf_pow
    return mpf_exp(yre, target_prec), None, target_prec, None
  File "/tmp/sy/local/lib/python2.7/site-packages/sympy/mpmath/libmp/libelefun.py", line 1187, in mpf_exp
    t = man << offset
OverflowError: long int too large to convert to int
```
Same error for `E**E**E**E**7.705`


WolframAlpha handles this fine, converting it to a base 10 representation.

This particular number is Skewes's Number, not just a large number pulled from thin air ( http://en.wikipedia.org/wiki/Skewes'_number ).

---

Original issue for #6835: http://code.google.com/p/sympy/issues/detail?id=3736
Original author: https://code.google.com/u/111461499536629158271/

