# 6491: Limit( Sum(c/(1+r)**i, (i, 1, n)), n, oo).doit() requiring sign?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6491](https://github.com/sympy/sympy/issues/6491) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `series` |
| **Opened** | 2012-09-02 |
| **Updated** | 2021-11-19 |

## Body

```
Setup:
from sympy import *
i, n, r = S("n r t")

Input:
Limit( Sum(c/(1+r)**t, (t, 1, n)), n, oo).doit()

Expected Output:
c/r for -1< 1/(1+r) < 1

Actual Output:
---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
<ipython-input-39-2cfa94527348> in <module>()
----> 1 Limit( Sum(c/(1+r)**i, (i, 1, n)), n, oo, dir="+").doit()

/Users/Dallas/Downloads/Python/sympy/py3k-sympy/sympy/series/limits.py in doit(self, **hints)
    327             z = z.doit(**hints)
    328             z0 = z0.doit(**hints)
--> 329         return limit(e, z, z0, str(dir))

/Users/Dallas/Downloads/Python/sympy/py3k-sympy/sympy/series/limits.py in limit(e, z, z0, dir)
    260 
    261     try:
--> 262         r = gruntz(e, z, z0, dir)
    263         if r is S.NaN:
    264             raise PoleError()

/Users/Dallas/Downloads/Python/sympy/py3k-sympy/sympy/series/gruntz.py in gruntz(e, z, z0, dir)
    677     r = None
    678     if z0 == oo:
--> 679         r = limitinf(e, z)
    680     elif z0 == -oo:
    681         r = limitinf(e.subs(z, -z), z)

/Users/Dallas/Downloads/Python/sympy/py3k-sympy/sympy/core/cache.py in wrapper(*args, **kw_args)
     86         except KeyError:
     87             pass
---> 88         func_cache_it_cache[k] = r = func(*args, **kw_args)
     89         return r
     90     return wrapper

/Users/Dallas/Downloads/Python/sympy/py3k-sympy/sympy/series/gruntz.py in limitinf(e, x)
    471         e = e.subs(x, p)
    472         x = p
--> 473     c0, e0 = mrv_leadterm(e, x)
    474     sig = sign(e0, x)
    475     if sig == 1:

/Users/Dallas/Downloads/Python/sympy/py3k-sympy/sympy/core/cache.py in wrapper(*args, **kw_args)
     86         except KeyError:
     87             pass
---> 88         func_cache_it_cache[k] = r = func(*args, **kw_args)
     89         return r
     90     return wrapper

/Users/Dallas/Downloads/Python/sympy/py3k-sympy/sympy/series/gruntz.py in mrv_leadterm(e, x)
    549     #
    550     w = Dummy("w", real=True, positive=True, bounded=True)
--> 551     f, logw = rewrite(exps, Omega, x, w)
    552     series = calculate_series(f, w, logx=logw)
    553     series = series.subs(log(w), logw) # this should not be necessary

/Users/Dallas/Downloads/Python/sympy/py3k-sympy/sympy/series/gruntz.py in rewrite(e, Omega, x, wsym)
    617         wsym = 1/wsym #if g goes to oo, substitute 1/w
    618     elif sig != -1:
--> 619         raise NotImplementedError('Result depends on the sign of %s' % sig)
    620     #O2 is a list, which results by rewriting each item in Omega using "w"
    621     O2 = []

NotImplementedError: Result depends on the sign of -sign(log(r + 1))
```

Original issue for #6491: http://code.google.com/p/sympy/issues/detail?id=3392
Original author: https://code.google.com/u/110953889407293050542/

