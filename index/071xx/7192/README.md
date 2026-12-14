# 7192: log(x).evalf(subs={x: 0}) gives TypeError: 'NoneType' object is not iterable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7192](https://github.com/sympy/sympy/issues/7192) |
| **State** | open |
| **Labels** | `core.evalf`, `imported` |
| **Opened** | 2013-11-04 |
| **Updated** | 2019-04-15 |

## Body

```
In [14]: log(x).evalf(subs={x: 0})
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-14-cffc23219cc7> in <module>()
----> 1 log(x).evalf(subs={x: 0})

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/evalf.py in evalf(self, n, subs, maxn, chop, strict, quad, verbose)
   1280             options['quad'] = quad
   1281         try:
-> 1282             result = evalf(self, prec + 4, options)
   1283         except NotImplementedError:
   1284             # Fall back to the ordinary evalf

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/evalf.py in evalf(x, prec, options)
   1180     try:
   1181         rf = evalf_table[x.func]
-> 1182         r = rf(x, prec, options)
   1183     except KeyError:
   1184         try:

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/evalf.py in evalf_log(expr, prec, options)
    775         return re[0], im, re[2], prec
    776
--> 777     imaginary_term = (mpf_cmp(xre, fzero) < 0)
    778
    779     re = mpf_log(mpf_abs(xre), prec, rnd)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/mpmath/libmp/libmpf.py in mpf_cmp(s, t)
    553     # A full subtraction is relatively slow, however, so we first try to
    554     # look at the components.
--> 555     ssign, sman, sexp, sbc = s
    556     tsign, tman, texp, tbc = t
    557

TypeError: 'NoneType' object is not iterable
```

The reason is that log(0) is not defined, but it should probably raise a better error, like ValueError, or return nan or something (log(0) directly returns zoo, so maybe nan wouldn't be correct, I don't know).

Original issue for #7192: http://code.google.com/p/sympy/issues/detail?id=4093
Original author: https://code.google.com/u/asmeurer@gmail.com/

